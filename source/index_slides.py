import subprocess, re, json, glob, os, sys
SRC="/home/claude/econ/raw/Econ 201"
out={}
for f in sorted(glob.glob(f"{SRC}/S01_*.pdf")):
    deck=os.path.basename(f)[:-4]
    n=int(re.search(r"Pages:\s+(\d+)",subprocess.run(["pdfinfo",f],capture_output=True,text=True).stdout).group(1))
    pages=[]
    for p in range(1,n+1):
        t=subprocess.run(["pdftotext","-f",str(p),"-l",str(p),"-layout",f,"-"],capture_output=True,text=True).stdout
        lines=[l.strip() for l in t.split("\n") if l.strip()]
        m=re.search(r"(\d+)\s*/\s*(\d+)\s*$",t.strip())
        fr=int(m.group(1)) if m else None
        body=[l for l in lines if not re.search(r"Felipe Carrera|Econ 201 – Intro|^\d+\s*/\s*\d+$",l)]
        pages.append(dict(p=p,frame=fr,lines=body))
    # overlay detection
    for i,pg in enumerate(pages):
        nx=pages[i+1] if i+1<len(pages) else None
        w=set(" ".join(pg["lines"]).split())
        pg["dup"]=bool(nx and nx["frame"]==pg["frame"] and pg["frame"] is not None and w<=set(" ".join(nx["lines"]).split()))
    out[deck]=pages
json.dump(out,open("/home/claude/econ/build/slides.json","w"),ensure_ascii=False)
tot=sum(len(v) for v in out.values()); d=sum(p["dup"] for v in out.values() for p in v)
print(tot,"pages",d,"overlay dups")
