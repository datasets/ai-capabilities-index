import csv,hashlib,json,re,sys,urllib.request
from datetime import date,datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
UA={"User-Agent":"DataHub (+https://datahub.io)"}
def fetch(files):
    """Download each file unchanged into archive/, keep a record in archive/sources.json."""
    rec={}
    for name,url in files.items():
        body=urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60).read()
        assert len(body)>1000 and not body.lstrip().startswith(b"<"),f"{url}: not a CSV"
        (ROOT/"archive"/name).write_bytes(body)
        rec[name]={"url":url,"bytes":len(body),"sha256":hashlib.sha256(body).hexdigest()}
    (ROOT/"archive/sources.json").write_text(json.dumps({"retrieved":datetime.now(timezone.utc).date().isoformat(),"files":rec},indent=2)+"\n")
def read(name,need):
    with open(ROOT/"archive"/name,encoding="utf-8-sig",newline="") as f:
        r=csv.DictReader(f); missing=[c for c in need if c not in r.fieldnames]
        assert not missing,f"{name}: missing columns {missing}"
        return list(r)
def num(v,nd=None):
    v=v.strip()
    if not v: return ""
    x=float(v)
    if nd is not None: return f"{x:.{nd}f}"
    return str(int(x)) if x==int(x) and abs(x)<1e21 else repr(x)
def iso(v): return date.fromisoformat(v).isoformat()
def write(name,cols,rows):
    with open(ROOT/"data"/name,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,cols,lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print(name,len(rows),"rows")
