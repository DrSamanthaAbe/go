#!/usr/bin/env python3
"""Make every survey button on the go.actuallysleeping.com pages open the embedded survey
(/survey/?page_source=X) instead of typeform.com. Idempotent. Run after any rebuild:
    python3 embed_patch.py /path/to/go
Buttons, tags, the watched-the-training pop-up and the click-conversion code are left as they are;
this only swaps the destination at the moment of a real navigation."""
import sys, pathlib
ROOT = pathlib.Path(sys.argv[1])
MARK = "<!-- as-embed-survey -->"
SNIP = MARK + """
<script>
document.addEventListener('click',function(e){
  if(e.defaultPrevented) return;
  var a=e.target.closest?e.target.closest('a[href*="typeform.com/to/tNALmTdl"]'):null;
  if(!a) return;
  var m=(a.getAttribute('href')||'').match(/page_source=([^&#]*)/);
  a.href='https://go.actuallysleeping.com/survey/?page_source='+(m&&m[1]?m[1]:'go-page');
},false);
</script>
"""
n = 0
for f in sorted(ROOT.rglob("index.html")):
    rel = f.relative_to(ROOT).as_posix()
    if rel.startswith(("survey/", "survey-test/", "welcome", ".git")): continue
    s = f.read_text()
    if "typeform.com/to/tNALmTdl" not in s or MARK in s: continue
    i = s.rfind("</body>")
    assert i > 0, rel
    f.write_text(s[:i] + SNIP + s[i:]); n += 1; print("patched", rel)
print(n, "pages patched")
