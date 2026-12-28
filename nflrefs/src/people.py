"""The source spells some officials' names more than one way, which would split one person's games in two. This gives each person one spelling in each seat.
Two spellings are the same person when they share a jersey number and a last name (or nearly), their first names fit, and they never both worked that seat in the same week. The only names in this file are common short forms of first names."""
import re, itertools, difflib, pandas as pd
SHORT = [set(x.split()) for x in ('greg gregory', 'tony anthony', 'bob robert rob', 'bill william billy will', 'mike michael', 'matt matthew', 'tom thomas tommy', 'nate nathan nathaniel', 'ed edward eddie eddy', 'gerry gerald jerry', 'al alberto albert alan allen', 'chuck charles charlie',
         'carl carlton', 'brad bradley', 'dave david', 'don donald', 'jim james jimmy', 'ron ronald', 'jeff jeffrey', 'dan daniel danny', 'steve steven stephen', 'pete peter', 'ken kenneth', 'rich richard rick dick', 'joe joseph', 'tim timothy', 'sam samuel', 'andy andrew drew', 'chris christopher', 'larry lawrence', 'fred frederick', 'pat patrick', 'ray raymond', 'phil phillip philip', 'terry terrence terrance', 'alex alexander', 'jon jonathan john', 'gene eugene', 'walt walter', 'jerod jarod jared', 'art arthur', 'jay jason')]
like = lambda a, b: difflib.SequenceMatcher(None, a, b).ratio()
def parts(name):
    w = [x for x in re.sub(r'\([^)]*\)|[^a-z ]', ' ', name.lower()).split() if x not in ('jr', 'sr', 'ii', 'iii', 'iv')]; return (w[0], w[-1]) if w else ('', '')
def fits(a, b, few):
    (f, l), (g, m) = parts(a), parts(b); return (l == m or like(l, m) >= .75) and (f == g or like(f, g) >= .75 or any(f in s and g in s for s in SHORT) or (few and l == m) or f[:1] == g[:1] and (len(f) == 1 or len(g) == 1))
def one_name_each(o):
    """o: one row per game, seat and official, with season, week and jersey_number. Returns it with official_name made consistent inside each seat."""
    o = o.copy(); merged = 0
    for seat, d in o.groupby('position'):
        n = d.official_name.value_counts(); num = {k: x.dropna().astype(int).value_counts() for k, x in d.groupby('official_name').jersey_number}; weeks = {k: set(zip(x.season, x.week)) for k, x in d.groupby('official_name')}; to = {k: k for k in n.index}
        for a, b in itertools.combinations(n.index, 2):   # a has at least as many games as b
            a = to[a]
            if to[b] != b or a == b: continue
            shared = len(num[b]) > 0 and num[b].index[0] in num[a].index[:3] or len(num[b]) == 0 and like(a.lower(), b.lower()) >= .8
            if shared and fits(a, b, n[b] <= 2) and not weeks[a] & weeks[b]: to[b] = a; weeks[a] |= weeks[b]; merged += 1
        o.loc[d.index, 'official_name'] = d.official_name.map(to)
    return o, merged
