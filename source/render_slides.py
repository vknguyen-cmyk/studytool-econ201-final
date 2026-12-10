import subprocess, os, glob, json
from PIL import Image
SRC="/home/claude/econ/raw/Econ 201"; OUT="/home/claude/econ/site/slides"; TMP="/home/claude/econ/tmp"
os.makedirs(TMP,exist_ok=True)
S=json.load(open("/home/claude/econ/build/slides.json"))
meta={}
for deck,pages in S.items():
    keep=[p["p"] for p in pages if not p["dup"]]
    subprocess.run(["pdftoppm","-scale-to-x","1100","-scale-to-y","-1","-png",f"{SRC}/{deck}.pdf",f"{TMP}/{deck}"],stderr=subprocess.DEVNULL)
    files=sorted(glob.glob(f"{TMP}/{deck}-*.png"))
    for fn in files:
        p=int(fn.rsplit("-",1)[1][:-4])
        if p in keep:
            im=Image.open(fn).convert("RGB")
            im.save(f"{OUT}/{deck[4:]}_{p:02d}.webp","WEBP",quality=72,method=4)
            meta[f"{deck[4:]}_{p:02d}"]=im.size
        os.remove(fn)
    print(deck,len(keep),flush=True)
json.dump(meta,open("/home/claude/econ/build/slide_sizes.json","w"))
