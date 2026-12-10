import base64, subprocess, json, os, sys
B = "/home/claude/econ/build"; SITE = "/home/claude/econ/site"; NPM = "/home/claude/econ/npm/package"
tpl = open(f"{B}/template.html").read()
data = open(f"{SITE}/data.json").read()
chars = set(tpl) | set(data) | set("0123456789★›‹…–—“”‘’·×−≈≤≥→⇒ΣαβπΔ½⅓²")
chars = "".join(sorted(c for c in chars if ord(c) >= 32))
open(f"{B}/chars.txt", "w").write(chars)
os.makedirs(f"{B}/fonts", exist_ok=True)
fonts = {}
for name, src in [("r", "cmu-serif-500-roman"), ("i", "cmu-serif-500-italic"), ("b", "cmu-serif-700-roman")]:
    out = f"{B}/fonts/{src}.sub.woff2"
    subprocess.run(["pyftsubset", f"{NPM}/fonts/{src}.ttf", f"--text-file={B}/chars.txt", "--flavor=woff2", f"--output-file={out}", "--layout-features=kern,liga"], check=True)
    fonts[name] = base64.b64encode(open(out, "rb").read()).decode()
css = (f'@font-face{{font-family:"CMU Serif";font-style:normal;font-weight:400;font-display:swap;src:url(data:font/woff2;base64,{fonts["r"]}) format("woff2")}}'
       f'@font-face{{font-family:"CMU Serif";font-style:italic;font-weight:400;font-display:swap;src:url(data:font/woff2;base64,{fonts["i"]}) format("woff2")}}'
       f'@font-face{{font-family:"CMU Serif";font-style:normal;font-weight:700;font-display:swap;src:url(data:font/woff2;base64,{fonts["b"]}) format("woff2")}}')
DARK = "--bg:#17151b;--card:#201d25;--ink:#ebe8ef;--muted:#a59fad;--line:#35303d;--accent:#bba5e6;--accent-soft:#2d2640;--good:#7fcf9c;--good-soft:#1c3427;--bad:#ef7a6c;--bad-soft:#3a2326;--m0:#5c5763;--m1:#ef7a6c;--m3:#e8b84a;--m5:#7fcf9c;color-scheme:dark"
# GitHub version: follows the system theme, no toggle (same as the Math 112 repo)
gh = tpl.replace("/*FONTS*/", css).replace("/*DARK*/", f'@media (prefers-color-scheme:dark){{:root{{{DARK}}}}}').replace("/*THEMEBTN*/", "").replace("/*THEMEJS*/", "")
open(f"{SITE}/index.html", "w").write(gh)
# Claude artifact version: dark by default, with a toggle to light mode
btn = '<button class="theme" id="themeBtn" type="button"></button>'
js = ('(function(){const r=document.documentElement,b=document.getElementById("themeBtn");let t="dark";try{t=localStorage.getItem("e201theme")||"dark";}catch(e){}'
      'const set=v=>{r.dataset.theme=v;b.textContent=v==="dark"?"☀ Light mode":"☾ Dark mode";b.setAttribute("aria-label","Switch to "+(v==="dark"?"light":"dark")+" mode");};set(t);'
      'b.onclick=()=>{t=t==="dark"?"light":"dark";set(t);try{localStorage.setItem("e201theme",t);}catch(e){}};})();')
art = tpl.replace("/*FONTS*/", css).replace("/*DARK*/", f':root[data-theme="dark"]{{{DARK}}}').replace("/*THEMEBTN*/", btn).replace("/*THEMEJS*/", js)
art = art.replace('<html lang="en">', '<html lang="en" data-theme="dark">')
open(f"{B}/artifact_index.html", "w").write(art)
print("index", os.path.getsize(f"{SITE}/index.html") // 1024, "KB; artifact", os.path.getsize(f"{B}/artifact_index.html") // 1024, "KB; chars", len(chars))
