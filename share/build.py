"""Give every chart its own share link, so a chart posted to Reddit, X or Facebook shows that chart.

    python3 share/build.py                 # every story
    python3 share/build.py chiefs laus     # only these folders (do this for each new story)

It reads each story's <folder>/post-body.html and writes, for every chart in a story that has more than one:
    s/<name>.html      the share page: preview tags for the chart, then straight on to the story at that chart
    s/<name>-og.png    the 16:9 preview picture (Reddit crops previews to that shape)
    s/<name>.png       a picture of an interactive chart, for downloading and posting
    s/index.json       what more/more.js reads to know which charts have a share page
A chart's name comes from its file (chiefs/chiefs-gap.png is chiefs-gap) or its container (#nid-laus-map is laus-map).
Needs: playwright with chromium, pillow, beautifulsoup4, and the Liberation fonts. Nothing is fetched from the web."""
import glob, html, http.server, io, json, os, re, sys, threading, functools
from urllib.parse import urlparse
from bs4 import BeautifulSoup
from PIL import Image, ImageChops, ImageDraw, ImageFont
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
SITE, HOST = "https://www.thenewsindata.com/stories/", "https://stories.thenewsindata.com/"
# folders whose name differs from the key in more/more.js PICKS
KEY = {"hate": "hate26", "sinking": "sinking1126", "fly": "fly26", "luka": "luka40", "canada": "canada26", "coal": "coal1126", "jobs-oct26": "jobs1026", "outages": "nsaout", "retail1026": "retail"}
SLUG = {"amazon": "amazon-deforestation-has-fallen-to-its-lowest-level-in-a-decade", "overdose": "opioids-killed-44564-americans-in-2025-cannabis-alone-killed-almost-no-one"}
BRAND = {"chiefs": ("#e31837", "#1f1b1b")}  # stories drawn in a team's colors instead of the site's green
SKIP = re.compile(r"^fx-people$|(updated|status|notknown|compare|2020|reel|guess|-home\d*|-css)(-|$)")  # text, status lines, quizzes and photos, not charts
LIVE = {"storm"}  # drawn from live data, so a still picture would be out of date
WAIT = {"sats": 14000}  # animations that need longer to finish, in milliseconds

# a still picture can't be tapped, so hide its controls and drop the hints that say to tap
STILL = r"""ids => ids.forEach(id => { const box = document.getElementById(id); if (!box) return; const off = e => e.style.setProperty('display', 'none', 'important');
  const B = [...box.querySelectorAll('button')], tiles = B.length > 14; B.forEach(b => { if (!tiles || (b.parentElement.children.length <= 8 && !b.closest('[class*=grid],[class*=map],[class*=tile]'))) off(b); });
  box.querySelectorAll('select,input,label,.nie,.hint,[role=tablist]').forEach(off);
  const W = 'Tap|Hover|Click|Drag|Press|Pick|Choose|Select|Slide|Scroll|Move|Switch|Search|Find your', has = new RegExp('\\b(' + W + ')\\b'), cut = new RegExp('(^|[.!?]\\s+)(' + W + ')\\b[^.]*(\\.|$)', 'g');
  const w = document.createTreeWalker(box, NodeFilter.SHOW_TEXT), hit = []; while (w.nextNode()) if (has.test(w.currentNode.data) && !w.currentNode.parentElement.closest('h1,h2,h3,h4,.ti,svg,button')) hit.push(w.currentNode);
  hit.forEach(n => { const t = n.data.replace(cut, '$1').trim(); if (t === n.data.trim()) return; n.data = t;
    for (let e = n.parentElement; e && e !== box && !e.textContent.trim() && !e.querySelector('svg,img,canvas'); e = e.parentElement) off(e); }); })"""

picks = dict(re.findall(r"""\[\s*['"]([\w-]+)['"],\s*['"][^'"]*['"],\s*(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'),\s*['"]([\w-]+)['"]\]""", open("more/more.js").read()))
titles = {s["slug"]: s["title"] for s in json.load(open("more/stories.json"))["stories"]}


def chart_name(path):
    p = re.sub(r"\.\w+$", "", path).split("/"); last = p.pop()
    return last if last.startswith(p[0]) else "-".join(p + [last])


def items(body):
    """Charts in reading order: ('img', path, alt, container, picture to post, picture for the link preview, title for the link preview) or ('box', container id).
    On an <img>, put data-share="https://stories.thenewsindata.com/..." when a different file is better for posting, such as a 4:5 version,
    data-og="https://stories.thenewsindata.com/..." when there is a 16:9 version for the link preview, and data-headline="..." when the preview should carry the chart's own title."""
    d = BeautifulSoup(open(body).read(), "html.parser"); out = []; seen = set()
    for x in d.find_all(True):
        if x.find_parent(class_=re.compile(r"nid-(rel|more|use)")): continue
        box = x if str(x.get("id", "")).startswith("nid-") else x.find_parent(id=re.compile("^nid-"))
        if x.name == "img":
            src = x.get("data-src") or x.get("src") or ""; fig = x.find_parent("figure")
            if not src.startswith(HOST) or (fig and re.search("Photo:|Wikimedia", fig.get_text())): continue
            path = urlparse(src).path.lstrip("/")
            if os.path.exists(path) and path not in seen: seen.add(path); out.append(("img", path, x.get("alt", ""), box.get("id") if box else "", urlparse(x.get("data-share", "")).path.lstrip("/") or path, urlparse(x.get("data-og", "")).path.lstrip("/") or path, x.get("data-headline")))
        elif x is box and x.name not in ("style", "script") and not SKIP.search(x["id"][4:]) and not x.find("img") and not x.parent.find_parent(id=re.compile("^nid-")) and x["id"] not in seen:
            seen.add(x["id"]); out.append(("box", x["id"]))
    return out


def font(size, bold=True):
    """Real Times New Roman when TIMES points at its files (conda-forge package mscorefonts), otherwise the look-alike."""
    t = os.path.join(os.environ.get("TIMES", "fonts"), "timesbd.ttf" if bold else "times.ttf")
    return ImageFont.truetype(t if os.path.isfile(t) else f"/usr/share/fonts/truetype/liberation/LiberationSerif-{'Bold' if bold else 'Regular'}.ttf", size)


def card(chart, headline, brand="#007a55", ink="#13241b"):
    """1200x675 on white. Wide charts fill it; tall ones sit beside the headline."""
    c = Image.new("RGB", (1200, 675), "white"); im = chart.convert("RGB"); d = ImageDraw.Draw(c); r = im.width / im.height
    if r >= 1.42:
        k = min(1130 / im.width, 615 / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); c.paste(im, ((1200 - im.width) // 2, (675 - im.height) // 2)); return c
    k = min(700 / im.width, 625 / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); c.paste(im, (1200 - 45 - im.width, (675 - im.height) // 2)); w = 1200 - 45 - im.width - 50 - 60
    for size in range(60, 27, -2):
        f = font(size); lines = [""]
        for word in headline.split():
            t = (lines[-1] + " " + word).strip()
            if d.textlength(t, f) <= w: lines[-1] = t
            else: lines.append(word)
        if max(d.textlength(t, f) for t in lines) <= w and len(lines) * size * 1.14 <= 430: break
    lh = round(size * 1.14); y = (675 - len(lines) * lh - 74) // 2; b = font(25)
    d.rounded_rectangle([60, y, 60 + d.textlength("The News in Data", b) + 34, y + 44], 9, fill=brand); d.text((77, y + 22), "The News in Data", font=b, fill="white", anchor="lm"); y += 74
    for t in lines: d.text((60, y), t, font=f, fill=ink); y += lh
    return c


def save(im, path, colors=200):
    im = im.convert("RGB"); q = im.quantize(colors, dither=Image.Dither.NONE); q.save(path, optimize=False)
    off = ImageChops.difference(im, q.convert("RGB")).convert("L").point(lambda v: 255 if v > 26 else 0).histogram()[255]
    if off > 60: im.save(path, optimize=True)  # a small accent color got lost in the palette, so keep every color
    if os.path.getsize(path) > 330_000: im.convert("RGB").quantize(96, dither=Image.Dither.NONE).save(path)


def page(name, slug, headline, desc, size):
    e = lambda t: html.escape(t, quote=True); url = SITE + slug; pic = f"{HOST}s/{name}-og.png"
    open(f"s/{name}.html", "w").write(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(headline)} — The News in Data</title>
<meta name="description" content="{e(desc)}"><meta name="robots" content="noindex"><link rel="canonical" href="{url}">
<meta property="og:site_name" content="The News in Data"><meta property="og:type" content="article"><meta property="og:url" content="{HOST}s/{name}">
<meta property="og:title" content="{e(headline)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{pic}"><meta property="og:image:width" content="{size[0]}"><meta property="og:image:height" content="{size[1]}"><meta property="og:image:alt" content="{e(desc)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(headline)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{pic}">
<script>if(!/bot|crawl|spider|facebookexternalhit|preview|embed/i.test(navigator.userAgent))location.replace("{url}"+location.search+"#chart-{name}")</script>
</head><body style="margin:0;padding:24px;font:18px/1.5 'Times New Roman',Times,serif;color:#13241b;text-align:center">
<p><a href="{url}#chart-{name}" style="color:#007a55">{e(headline)}</a></p><a href="{url}#chart-{name}"><img src="{name}-og.png" alt="{e(desc)}" style="max-width:100%;height:auto"></a>
</body></html>
""")


def main(only):
    os.makedirs("s", exist_ok=True); idx = json.load(open("s/index.json")) if os.path.exists("s/index.json") else {}; jobs = []
    for b in sorted(glob.glob("*/post-body*.html")):
        folder = b.split("/")[0]; n = re.search(r"body(\d*)", b).group(1); slug = SLUG.get(folder) or picks.get(KEY.get(folder, folder + n))
        if folder in LIVE or (only and folder not in only): continue
        it = items(b)
        if not slug: print("NO SLUG", b); continue
        if len(it) < 2: print(f"{b}: {len(it)} chart, uses the story link"); continue
        jobs.append((b, slug, titles.get(slug, slug), it))
    serve = http.server.ThreadingHTTPServer(("127.0.0.1", 8791), functools.partial(type("Q", (http.server.SimpleHTTPRequestHandler,), {"log_message": lambda *a: None}), directory=ROOT)); threading.Thread(target=serve.serve_forever, daemon=True).start()

    def route(r):
        u = r.request.url
        if u.startswith(HOST):
            p = urlparse(u).path.lstrip("/")
            return r.fulfill(path=p, headers={"Access-Control-Allow-Origin": "*"}) if os.path.isfile(p) else r.fulfill(status=404, body="")
        lib = "share/vendor/" + ("topojson.min.js" if "topojson" in u else u.split("/")[-1])
        if ("cdnjs" in u or "jsdelivr" in u) and os.path.isfile(lib): return r.fulfill(path=lib, headers={"Access-Control-Allow-Origin": "*"})
        return r.continue_() if u.startswith(("http://127.0.0.1", "data:", "blob:")) else r.abort()

    for name in [n for n, v in idx.items() if v["s"] in {j[1] for j in jobs} or (not only and v["s"] not in {j[1] for j in jobs})]:
        idx.pop(name); [os.remove(f"s/{name}{x}") for x in (".html", "-og.png", ".png") if os.path.exists(f"s/{name}{x}")]

    with sync_playwright() as p:
        br = p.chromium.launch()
        for b, slug, headline, it in jobs:
            boxes = [i[1] for i in it if i[0] == "box"]; shots = {}; notes = {}
            if boxes:
                cx = br.new_context(viewport={"width": 1000, "height": 1100}, device_scale_factor=2, reduced_motion="reduce"); g = cx.new_page(); cx.route("**/*", route)
                open("_share.html", "w").write('<!doctype html><meta charset="utf-8"><style>body{margin:0 auto;width:680px;font:19px/1.6 "Liberation Serif",serif;color:#13241b;background:#fff}a{color:#007a55!important}</style>' + open(b).read())
                g.goto("http://127.0.0.1:8791/_share.html"); g.wait_for_timeout(700)
                for y in range(0, g.evaluate("document.body.scrollHeight"), 700): g.evaluate(f"scrollTo(0,{y})"); g.wait_for_timeout(110)
                g.wait_for_timeout(900); g.wait_for_timeout(WAIT.get(b.split("/")[0], 0)); g.evaluate(STILL, boxes); g.wait_for_timeout(150)
                for i in boxes:
                    el = g.query_selector("#" + i); bx = el and el.bounding_box()
                    if not bx or bx["height"] < 200: print("  skipped", b, i, bx and round(bx["height"])); continue
                    shots[i] = Image.open(io.BytesIO(el.screenshot())).convert("RGB"); notes[i] = g.evaluate("i=>{const e=document.getElementById(i),t=e.querySelector('.ti,h3,h4,.t'),s=e.querySelector('svg[aria-label],[role=img][aria-label]');return [(t?t.textContent:'').trim(),(s?s.getAttribute('aria-label'):'').trim()]}", i)
                cx.close()
            for i in it:
                if i[0] == "box":
                    if i[1] not in shots: continue
                    name = i[1][4:]; full = shots[i[1]]; w = Image.new("RGB", (full.width + 64, full.height + 64), "white"); w.paste(full, (32, 32)); full = w; save(full, f"s/{name}.png"); path = f"s/{name}.png"; t, a = notes[i[1]]; desc = a or t or headline
                else: name = chart_name(i[1]); full = Image.open(i[5]); full = Image.alpha_composite(Image.new("RGBA", full.size, "white"), full.convert("RGBA")); path = i[1]; desc = i[2] or headline
                if idx.get(name, {}).get("s", slug) != slug: raise SystemExit(f"two charts are both named {name}")
                c = card(full, headline, *BRAND.get(b.split("/")[0], ())); save(c, f"s/{name}-og.png"); page(name, slug, (i[0] == "img" and i[6]) or headline, desc[:300], c.size); idx[name] = {"s": slug, "f": path} if i[0] == "box" else {"s": slug, "f": i[4], **({"b": i[3]} if i[3] else {})}
            print(f"{b}: {sum(1 for v in idx.values() if v['s'] == slug)} charts")
        br.close()
    serve.shutdown(); os.path.exists("_share.html") and os.remove("_share.html")
    json.dump(idx, open("s/index.json", "w"), separators=(",", ":"), sort_keys=True); print(len(idx), "charts with share pages")


if __name__ == "__main__": main(sys.argv[1:])
