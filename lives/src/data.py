"""Gene therapies for inherited diseases: every FDA approval, and the candidates with a public timeline for 2027 or 2028.
Approvals: genes/src/data.py (therapies that add a working gene) plus Casgevy, which edits one. Checked against the FDA list current as of Dec. 22, 2026.
Candidates: company statements read on Dec. 27, 2026."""
import sys, os; from datetime import date
import importlib.util as iu
_s = iu.spec_from_file_location("genes_data", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../genes/src/data.py")); G = iu.module_from_spec(_s); _s.loader.exec_module(G)
A = sorted([(d, t, dis, "adds") for t, g, dis, v, d in G.T] + [(date(2023, 12, 8), "Casgevy", "Sickle cell disease", "edits")], key=lambda r: (r[0], r[1]))
YEARS = range(2017, 2027); N = {y: sum(r[0].year == y for r in A) for y in YEARS}
assert len(A) == 20 and N[2017] + N[2018] + N[2019] + N[2020] + N[2021] == 2 and [N[y] for y in range(2022, 2027)] == [3, 5, 3, 3, 4]
# therapy, disease, what it does, company, status, group, source
C = [("lonvo-z", "Hereditary angioedema", "edits", "Intellia Therapeutics", "FDA decision due by March 10, 2027", "2027", "https://ir.intelliatx.com/press-releases"),
     ("AMT-130", "Huntington’s disease", "silences", "uniQure", "FDA decision due by May 1, 2027", "2027", "https://uniqure.gcs-web.com/news-releases/news-release-details/uniqure-announces-fda-acceptance-and-priority-review-biologics"),
     ("Mogenry", "Retinitis pigmentosa", "adds", "Nanoscope Therapeutics", "FDA decision expected in the first half of 2027", "2027", "https://nanostherapeutics.com/2026/12/17/nanoscope-therapeutics-to-present-at-the-45th-annual-j-p-morgan-healthcare-conference/"),
     ("ST-920", "Fabry disease", "adds", "PTC Therapeutics", "Filing due by the end of 2026, approval possible in 2027", "2027", "https://ir.ptcbio.com/news-releases/news-release-details/ptc-therapeutics-provides-corporate-update-and-reports-third-4"),
     ("RGX-202", "Duchenne muscular dystrophy", "adds", "Regenxbio", "Filing planned for early 2027, approval possible in the second half of 2027", "2027", "https://regenxbio.gcs-web.com/news-releases/news-release-details/regenxbio-reports-third-quarter-2026-financial-results-and"),
     ("OCU400", "Retinitis pigmentosa", "adds", "Ocugen", "Trial results due in early 2027, approval possible late in 2027", "2027", "https://www.investing.com/news/transcripts/ocugen-at-piper-sandler-conference-gene-therapy-push-nears-key-data-93CH-5062576"),
     ("risto-cel", "Sickle cell disease", "edits", "Beam Therapeutics", "Filing planned as early as the end of 2026", "2027 or 2028", "https://investors.beamtx.com/news-releases/news-release-details/beam-therapeutics-announces-positive-topline-pivotal-data-beacon"),
     ("laru-zova", "X-linked retinitis pigmentosa", "adds", "Beacon Therapeutics", "Filing planned to begin by the end of 2026", "2027 or 2028", "https://www.beacontx.com/news-and-events/beacon-therapeutics-presents-data-from-pivotal-vista-trial-of-laru-zova-at-aao-2026/"),
     ("bota-vec", "X-linked retinitis pigmentosa", "adds", "MeiraGTx", "Filing planned for early 2027", "2027 or 2028", "https://investors.meiragtx.com/news-releases/news-release-details/meiragtx-reports-third-quarter-2026-financial-and-operational"),
     ("TSHA-102", "Rett syndrome", "adds", "Taysha Gene Therapies", "Trial results and FDA advice due in the first half of 2027", "2027 or 2028", "https://www.globenewswire.com/news-release/2026/11/12/3401459/0/en/taysha-gene-therapies-reports-third-quarter-2026-financial-results-and-provides-corporate-update.html"),
     ("DTX301", "OTC enzyme deficiency", "adds", "Ultragenyx", "Final trial results due in the first half of 2027", "2027 or 2028", "https://www.globenewswire.com/news-release/2026/11/03/3394751/20739/en/ultragenyx-reports-third-quarter-2026-financial-results-announces-substantial-expense-reductions-and-reaffirms-profitability-in-2027.html"),
     ("OCU410ST", "Stargardt disease", "adds", "Ocugen", "Trial results due in the second quarter of 2027, then filing", "2027 or 2028", "https://www.sec.gov/Archives/edgar/data/1372299/000110465926023288/tm267731d1_ex99-1.htm")]
assert len(C) == 12 and [sum(c[5] == g for c in C) for g in ("2027", "2027 or 2028")] == [6, 6]
