"""Epoch Capabilities Index: fetch Epoch AI's CSV and write data/scores.csv and data/record-holders.csv.
python3 scripts/build.py          rebuild from archive/
python3 scripts/build.py --fetch  download first"""
import sys
from common import *
URLS={"eci_scores.csv":"https://epoch.ai/data/eci_scores.csv"}
if "--fetch" in sys.argv: fetch(URLS)
src=read("eci_scores.csv",["Model","Display name","eci","eci_ci_low","eci_ci_high","date","Organization","Country (of organization)","Model accessibility"])
assert len(src)>=280 and len({r["Model"] for r in src})==len(src)
rows=[{"model":r["Model"],"release_date":iso(r["date"]),"score":num(r["eci"],2),"score_low":num(r["eci_ci_low"],2),"score_high":num(r["eci_ci_high"],2),
       "organization":r["Organization"],"country":r["Country (of organization)"],"accessibility":"" if r["Model accessibility"]=="Unknown" else r["Model accessibility"]} for r in src]
for r in rows:
    if r["score_low"]: assert float(r["score_low"])<=float(r["score"])<=float(r["score_high"]),r
by={r["model"]:float(r["score"]) for r in rows}
assert by["Claude 3.5 Sonnet"]==130 and by["GPT-5"]==150,"the two anchor scores moved: the scale has changed"
rows.sort(key=lambda r:(r["release_date"],float(r["score"]),r["model"]))
write("scores.csv",list(rows[0]),rows)
best=None; rec=[]
for d in sorted({r["release_date"] for r in rows}):
    top=max((r for r in rows if r["release_date"]==d),key=lambda r:float(r["score"]))
    if best is None or float(top["score"])>float(best["score"]):
        rec.append({"release_date":d,"model":top["model"],"organization":top["organization"],"score":top["score"],"gain":"" if best is None else f'{float(top["score"])-float(best["score"]):.2f}'}); best=top
write("record-holders.csv",list(rec[0]),rec)
