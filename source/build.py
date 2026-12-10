import json, re, sys, os
sys.path.insert(0, "/home/claude/econ/build")
from topics import T
from mcq import Q
from frq_map import M, SRC
S = json.load(open("/home/claude/econ/build/slides.json"))
sizes = json.load(open("/home/claude/econ/build/slide_sizes.json"))
crops = json.load(open("/home/claude/econ/build/frq_crops.json"))
MON = {"09":"Sep","10":"Oct","11":"Nov","12":"Dec"}
def deckname(d): return f"{MON[d[:2]]} {int(d[2:])}"
def sid(d,p): return f"{d}_{p:02d}"

# slide records
slides = {}; decks = {}
for deck, pages in S.items():
    d = deck[4:]; order = []
    for pg in pages:
        if pg["dup"]: continue
        k = sid(d, pg["p"])
        if k not in sizes: continue
        lines = pg["lines"]
        # title: second line for older decks (first is the running header), first line for newer
        HEAD = ("Econ 201:", "3. Consumer", "4. Producer", "5. Perfect", "Perfect Competition", "Labor markets", "Capital Markets", "Externalities and Public",
                "General Equilibrium", "International Trade", "Introduction to Macroeconomic", "Unemployment", "Money and Inflation", "Aggregate Demand - Aggregate")
        title = lines[1] if len(lines) > 1 and lines[0].startswith(HEAD) else (lines[0] if lines else "")
        title = title.replace("e↵","eff").replace("↵","ff")
        title = re.sub(r"\s{2,}.*$", "", title).strip()[:80]
        text = re.sub(r"\s+", " ", " ".join(lines)).replace("↵","ff")
        slides[k] = dict(deck=d, p=pg["p"], t=title, x=text[:700], rep=bool(pg.get("repeat")))
        order.append(k)
    decks[d] = dict(name=deckname(d), file=f"S01_{d}.pdf", pages=order)

skip = re.compile(r"^(Next class|Next Class|Preview of today|Today’s Class|Econ 201: Introduction to Economic Analysis$)")
topics = []; used_slides = set()
for tid, part, title, ranges, defs in T:
    ss = []
    for r in ranges:
        d, ab = r.split(":"); a, b = map(int, ab.split("-"))
        for p in range(a, b + 1):
            k = sid(d, p)
            if k not in slides or slides[k]["rep"]: continue
            if skip.match(slides[k]["t"]) or slides[k]["x"].startswith(("Econ 201: Introduction to Economic Analysis Preview",)): continue
            ss.append(k)
    for _, _, s in defs: assert s in slides, (tid, s)
    topics.append(dict(id=tid, part=part, title=title, slides=ss, defs=[dict(term=a, text=b, s=c) for a, b, c in defs]))
    used_slides.update(ss)

# FRQs
frqs = []
for key, items in crops.items():
    for it in items:
        tops, rev, note = M[it["id"]]
        for s in rev: assert s in slides, (it["id"], s)
        frqs.append(dict(id=it["id"], src=key, srcname=SRC[key], label=it["label"], page=it["page"], img=f"frq/{it['id']}.png",
                         w=it["w"], h=it["h"], topics=tops, review=rev, note=note, text=it["text"][:900]))
mcqs = []
for n, (tid, q, ch, a, ex, s) in enumerate(Q):
    assert s in slides, (tid, s); assert 0 <= a < len(ch)
    mcqs.append(dict(id=f"M{n+1}", topic=tid, q=q, choices=ch, a=a, explain=ex, s=s))
tids = {t["id"] for t in topics}
for f in frqs: assert all(t in tids for t in f["topics"])
on_pf = {t for f in frqs if f["src"] == "PF" for t in f["topics"]}
for t in topics: t["final"] = t["id"] in on_pf
SP=json.load(open("/home/claude/econ/build/spritemap.json"))
for k,v in slides.items(): v["sp"]=SP[k]
out = dict(docs=json.load(open("/home/claude/econ/build/pagecounts.json")), decks=decks, slides=slides, topics=topics, frqs=frqs, mcqs=mcqs,
           srcs=[[k, SRC[k]] for k in ["PF","MT","PM","PS1","PS3","PS4","PS5","PS6","PS7","PS8","PS9"]])
json.dump(out, open("/home/claude/econ/site/data.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(topics), "topics", len(used_slides), "topic slides", len(slides), "slides", len(frqs), "FRQs", len(mcqs), "MCQs",
      os.path.getsize("/home/claude/econ/site/data.json")//1024, "KB")
from collections import Counter
c = Counter(m["topic"] for m in mcqs); print("MCQ per topic min", min(c.values()), [t for t in tids if t not in c])
