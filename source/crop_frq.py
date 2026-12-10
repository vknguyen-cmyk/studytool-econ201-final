import subprocess, re, json, os, html
from PIL import Image
SRC="/home/claude/econ/raw/Econ 201"; OUT="/home/claude/econ/site/frq"; TMP="/home/claude/econ/tmp/frq"
os.makedirs(TMP,exist_ok=True)
R=150; K=R/72
def parse(f):
    raw=subprocess.run(["pdftotext","-bbox-layout",f,"-"],capture_output=True,text=True).stdout
    pages=[]
    for pm in re.finditer(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>',raw,re.S):
        L=[]
        for x0,y0,x1,y1,body in re.findall(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>',pm.group(3),re.S):
            t=html.unescape(" ".join(re.findall(r'>([^<]*)</word>',body)))
            L.append((float(y0),float(y1),float(x0),t))
        L.sort()
        foot=[l for l in L if re.fullmatch(r"\d+",l[3].strip()) and l[0]>700]
        body=[l for l in L if l not in foot]
        pages.append(dict(h=float(pm.group(2)),lines=body))
    return pages
def anchors(pages,kind):
    A=[];stops=[];sec=""
    for pi,pg in enumerate(pages):
        for y0,y1,x0,t in pg["lines"]:
            if t.strip() in ("Microeconomics","Macroeconomics"):
                sec=t.strip()[:5]; stops.append((pi,y0)); continue
            if kind=="midterm":
                m=re.match(r"^1\. \(29",t)
                if m and x0<100: A.append(("Problem 1",pi,y0));continue
                m=re.match(r"^([abc])\) \(7 pts\)",t)
                if m: A.append((f"Problem 2({m.group(1)})",pi,y0));continue
                if re.match(r"^2\. \(21",t): stops.append((pi,y0));continue
            else:
                m=re.match(r"^(\d+)\.\s",t)
                if m and x0<100:
                    A.append(((sec+" " if sec else "Problem ")+m.group(1),pi,y0))
    return A,stops
def render(f,key):
    if not os.path.exists(f"{TMP}/{key}-1.png"):
        subprocess.run(["pdftoppm","-r",str(R),"-png",f,f"{TMP}/{key}"],stderr=subprocess.DEVNULL)
    fs=sorted(x for x in os.listdir(TMP) if x.startswith(key+"-"))
    return {int(x.rsplit("-",1)[1][:-4])-1:f"{TMP}/{x}" for x in fs}
def trim(im):
    g=im.convert("L").point(lambda v:255 if v>245 else 0)
    inv=Image.eval(g,lambda v:255-v); b=inv.getbbox()
    return im.crop((0,max(0,b[1]-6),im.width,min(im.height,b[3]+6))) if b else None
def crop(f,key,kind,prefix):
    pages=parse(f); imgs=render(f,key); A,stops=anchors(pages,kind)
    ends=sorted([(a[1],a[2]) for a in A]+stops)
    items=[]
    for label,pi,y in A:
        nxt=[e for e in ends if e>(pi,y)]
        end=nxt[0] if nxt else (len(pages)-1,10**6)
        segs=[]
        for p in range(pi,end[0]+1):
            ls=pages[p]["lines"]
            if not ls: continue
            top=y-4 if p==pi else 56
            bot=min(end[1]-4,730) if p==end[0] else 730
            if bot<=top: continue
            im=Image.open(imgs[p]); c=im.crop((int(60*K),int(top*K),int(556*K),int(bot*K)))
            c=trim(c)
            if c: segs.append((p+1,c))
        W=max(s.width for _,s in segs); H=sum(s.height for _,s in segs)+14*(len(segs)-1)
        out=Image.new("RGB",(W,H),"white");yy=0
        for _,s in segs: out.paste(s,(0,yy)); yy+=s.height+14
        iid=f"{prefix}_{re.sub(r'[^A-Za-z0-9]','',label)}"
        out.convert("P",palette=Image.ADAPTIVE,colors=48).save(f"{OUT}/{iid}.png",optimize=False)
        txt=" ".join(l[3] for p in range(pi,end[0]+1) for l in pages[p]["lines"] if (p>pi or l[0]>=y-1) and (p<end[0] or l[0]<end[1]-1))
        items.append(dict(id=iid,label=label,page=pi+1,w=W,h=H,text=txt))
    return items
SETS=[("Problem_set_1","PS1","std"),("Problem_set_3","PS3","std"),("Problem_set_4","PS4","std"),("Problem_set_5","PS5","std"),
      ("Problem_set_6","PS6","std"),("Problem_set_7","PS7","std"),("Problem_set_8","PS8","std"),("Problem_set_9","PS9","std"),
      ("Practice_problems_midterm","PM","std"),("Midterm_F26_proposed_solution","MT","midterm"),("Practice_problems_Final","PF","std")]
allit={}
for fn,key,kind in SETS:
    its=crop(f"{SRC}/{fn}.pdf",key,kind,key)
    allit[key]=its
    subprocess.run(["cp",f"{SRC}/{fn}.pdf",f"/home/claude/econ/site/pdf/{key}.pdf"])
    print(key,[ (i["label"],i["page"],i["h"]) for i in its])
json.dump(allit,open("/home/claude/econ/build/frq_crops.json","w"),ensure_ascii=False)
