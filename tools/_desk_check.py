#!/usr/bin/env python3
"""Desk-level check during a build: assemble a whole book from build/pages/pNN.html where present
(falling back to yesterday's template pages in build/tpl/), run validate.py, and print the errors and
warnings that concern the given pages, plus book-wide ones. Also writes build/_desk_<first>.html with
section ids so tools/_chars.py can meter it.  Usage: python3 tools/_desk_check.py 9 [10 …]"""
import sys, os, re, glob, subprocess
want = [int(a) for a in sys.argv[1:]]
head = open("build/tpl/_head.html", encoding="utf-8").read()
tail = open("build/tpl/_tail.html", encoding="utf-8").read()
tpl = {int(re.search(r"p(\d+)", os.path.basename(f)).group(1)): f for f in glob.glob("build/tpl/p[0-9][0-9]*.html")}
pages = []
for n in range(1, 31):
    f = f"build/pages/p{n:02d}.html"
    if not os.path.exists(f):
        f = tpl.get(n)
    if f:
        pages.append(open(f, encoding="utf-8").read().strip())
book = head + "\n".join(pages) + tail
out = f"build/_desk_{want[0] if want else 0}.html"
open(out, "w", encoding="utf-8").write(book)
r = subprocess.run([sys.executable, "tools/validate.py", out], capture_output=True, text=True)
lines = (r.stdout + r.stderr).splitlines()
pat = re.compile(r"\b(?:page|p\.?)\s*(\d+)\b", re.I)
for ln in lines:
    if not (ln.startswith("ERROR") or ln.startswith("WARN")):
        continue
    nums = [int(x) for x in pat.findall(ln)]
    if not nums or any(n in want for n in nums):
        print(ln[:400])
# char meter on the requested pages
ided = re.sub(r'<section class="page', lambda m, c=iter(range(1, 99)): f'<section id="p{next(c)}" class="page', book)
open(out, "w", encoding="utf-8").write(ided)
r = subprocess.run([sys.executable, "tools/_chars.py", out], capture_output=True, text=True)
for ln in r.stdout.splitlines():
    m = re.match(r"\s*p(\d+)\b", ln)
    if m and int(m.group(1)) in want or not m:
        print(ln)
