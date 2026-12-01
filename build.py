"""Builds TechVestVentures Market Economy Graphs from /workspace/risk-watcher/focus/market-economy (charts.py -> index.json + PNGs). Numbers come only from the linked primary data."""
import os,sys,json,shutil
sys.path.insert(0,'/workspace/risk-watcher/graphs-site');os.chdir(os.path.dirname(os.path.abspath(__file__)))
import common
from common import *
T="TechVestVentures Market Economy Graphs";F="/workspace/risk-watcher/focus/market-economy"
C=json.load(open(F+"/index.json"))
TABS=[("Q1","USA Markets","USA"),("Q2","China Credit","China"),("Q3","Europe Bonds","Europe"),("Q4","Russia Ruble","Russia"),("Q5","Japan Rates","Japan"),("Q6","International","International"),("Q7","Recessions","Recessions"),("Q8","Depressions","Depressions"),("Q9","Boom Peaks","Booms"),("Q10","Bubble Watch","Bubbles"),("Q11","Debt Burdens","Debt"),("Q12","Cycle Counts","Cycles")]
VIEW='<div class="view"><b>Michael Hentschel\'s view:</b> Pattern repetition is easy to show. But unless a cycle, such as a Kondratieff wave, has repeated more than 3 times in the record, short-term pattern analysis is a stab in the dark. Where a chart implies a repeat, its caption says how many past cycles support it. These charts illustrate risk; they do not call stocks or bonds.</div>'
common.CSS+="""
figure.g{display:block;margin:0 0 40px}
figure.g img{width:100%;height:auto;max-width:none}
figure.g figcaption{font-size:18px;line-height:1.5;margin:10px 0 0}figure.g figcaption p{margin:0 0 12px}
figure.g figcaption .t{font-weight:700;display:block;margin-bottom:8px}
.view{border-left:4px solid #8B0000;background:#faf3f3;padding:10px 14px;margin:0 0 24px;font-size:17px;line-height:1.5}
figure.g.link{display:block;border:1px solid #ddd;padding:14px 18px;max-width:900px}
figure.g ul.b{margin:0 0 12px;padding-left:20px}figure.g .lab{font-weight:700;color:#14213D;margin:0 0 8px}
figure.g .doubt{border-left:4px solid #FCA311;background:#fff8ea;padding:8px 12px}
@media(max-width:1100px){figure.g{grid-template-columns:1fr}}"""
shutil.rmtree("issues",ignore_errors=True);os.makedirs("issues/img")
tabs=[];counts={}
def w(k,lab,body): open(f"issues/{k}.html","w").write(page(T,k,body));tabs.append((k,lab))
for c in C:
    if c.get("file"): save_img(F+"/"+c["file"],"issues/img/"+c["file"].replace(".png",".webp"))
def fig(c):
    s=" ".join(f'<a href="{E(u)}">{E(l)}</a>' for l,u in c["sources"])
    ex=""
    if c.get("label"): ex+=f'<p class="lab">{E(c["label"])}</p>'
    if c.get("bullets"): ex+="<ul class=\"b\">"+"".join(f"<li>{E(b)}</li>" for b in c["bullets"])+"</ul>"
    if c.get("doubt"): ex+=f'<p class="doubt">{E(c["doubt"])}</p>'
    if c.get("rebuttal"): ex+=f'<p>Rebuttal: <a href="{E(c["rebuttal"][1])}">{E(c["rebuttal"][0])}</a></p>'
    if c.get("links"): ex+="<p>"+" ".join(f'<a href="{E(u)}">{E(l)}</a>' for l,u in c["links"])+"</p>"
    LEAD='<a href="https://techvestventures.com">TechVestVentures.com Reports: </a>' if c.get("lead") else ""
    cap=f'<span class="t">{"Chart" if c.get("file") else "Note"} M{c["n"]:02d}. {E(c["title"])}</span><p>{LEAD}{E(c["caption"])}</p>{ex}<p>Sources: {s}</p>'
    if not c.get("file"): return f'<figure class="g link" id="M{c["n"]:02d}"><figcaption>{cap}</figcaption></figure>'
    return f'<figure class="g" id="M{c["n"]:02d}"><img src="img/{c["file"].replace(".png",".webp")}" alt="{E(c["title"])}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
for q,lab,tag in TABS:
    cs=[c for c in C if tag in c["tabs"]];counts[f"{q} {lab}"]=len(cs)
    w(q,f"{q} {lab}",f'<h2 class="desk">{q}. {E(lab)}</h2>'+VIEW+"\n".join(fig(c) for c in cs))
src={}
for c in C:
    for l,u in c["sources"]: src.setdefault(u,l)
w("sources","Sources",f'<h2 class="desk">Sources ({len(src)} links)</h2><p>All charts were drawn by TechVestVentures from primary data downloaded on Oct 23, 2026 (M01-M25) Oct 25, 2026 (M26-M28) Oct 28, 2026 (M29-M38; M32 and M36-M38 are link notes without a chart) Nov 1, 2026 (M39-M40) Nov 5, 2026 (M41-M44 Arouet rebuilds with verified Eurostat/INSEE, Henley, survey, Fed Z.1 sources), Nov 8, 2026 (M45-M46 weekly Focus graphs from Yahoo/FRED closes through Nov 6) Nov 10, 2026 (M47-M49 Rand rebuilds from Yahoo closes, Wikipedia S&P members, and Stanford Canaries/ADP), Nov 11, 2026 (M50-M53 Arouet and Rand rebuilds from Eurostat/Trésor/IMF, SPY holdings/S&P DJI, Yahoo/SEC, and OECD IDD) Nov 13, 2026 (M54-M58 Arouet and Rand rebuilds from OECD Pensions, Eurostat industrial production, Imperva/Cloudflare, World Bank gas prices, and Yahoo/FactSet/NVIDIA 8-K) and Nov 15, 2026 (M59-M60 weekly Focus graphs from FRED Moody’s Baa, DGS10, BAA10Y and USREC, and Yahoo S&P 500 closes through Nov 13) and Nov 18, 2026 (M61-M66 Arouet and Rand rebuilds from ransomware.live/Breachsense/Check Point/Epoch AI, ONS and Eurostat, company releases and SEC EDGAR, Yahoo Nasdaq 100 closes, and Census ACS) and Nov 19-20, 2026 (M67-M75 Arouet and Rand rebuilds from UN Comtrade, IMF WEO, Yahoo/FRED gold and TIPS data, Coin Metrics and BitcoinData, Epoch AI and the Stanford AI Index, FactSet and Yahoo, World Bank/FRED youth unemployment, and Eurostat/Our World in Data) and Nov 22, 2026 (M76-M77 weekly Focus graphs from FRED new-home months of supply, corporate profits, GDP and USREC) and Nov 23, 2026 (M78-M82 Rand and Arouet rebuilds from Ramp AI Index, Statistics Canada, Bundesregierung and Bundesagentur für Arbeit data, BLS Current Employment Statistics, and Yahoo Nasdaq 100 and S&P 500 closes) and Nov 24, 2026 (M83-M87 Arouet and Rand rebuilds from SAFE gold reserves, COMEX gold, Yahoo/Nvidia 8-Ks, and Yahoo/SEC IPO data) and Nov 25, 2026 (M88-M92 Arouet and Rand rebuilds from OECD and Eurostat, Meta SEC filings, Yahoo/SEC IPO prices, and CoinMetrics bitcoin) and Nov 26, 2026 (M93-M97 Arouet and Rand rebuilds from McKinsey and BLS productivity, Henley & Partners estimates, operator and agency incident statements and CISA KEV, US Treasury Debt to the Penny, and Census trade data) and Nov 29, 2026 (M98-M99 weekly Focus graphs from FRED VIX, OECD 10-year yields and USREC, and Yahoo S&P 500 closes through Nov 27) and Dec 1, 2026 (M100-M102 Arouet rebuilds from OECD unit labour costs, national out-of-work benefit caseloads, and Danish and US 2026 tax schedules), mostly via FRED (Federal Reserve Bank of St. Louis), which redistributes Fed, BEA, BLS, OECD, BIS and IMF series. No numbers were copied from third-party chart images.</p><ul class="src">'+"".join(f'<li>{E(l)}: <a href="{E(u)}">{E(u)}</a></li>' for u,l in src.items())+"</ul>")
index(T,tabs,"Sections",cur="market");print(json.dumps(counts),len(src))
