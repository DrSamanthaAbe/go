#!/usr/bin/env python3
"""Copy the six finished product pages from the actuallysleepingllc.com repo
to go.actuallysleeping.com, switched to the current Google Ads tag and hidden from search.
Run: python3 migrate.py <learn-checkout> <go-checkout>"""
import re, sys, pathlib
SRC, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SLUGS = ["snoo", "pacifier", "baby-swing", "sleep-courses", "floor-bed", "co-sleeping"]
OLD_TAG, NEW_TAG = "AW-18591697962", "AW-18599035563"
OLD_CONV, NEW_CONV = "AW-18591697962/cVfvCIWbhL4dEKqYm6FF", "AW-18599035563/c46WCMCGsMEdEKuF26RF"
for slug in SLUGS:
    h = (SRC / slug / "index.html").read_text()
    assert OLD_CONV in h, slug
    h = h.replace(OLD_CONV, NEW_CONV).replace(OLD_TAG, NEW_TAG)
    h, n = re.subn(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', h, count=1); assert n == 1, slug
    h, n = re.subn(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)
    h, n = re.subn(r'data-ps="[^"]*"', f'data-ps="g-{slug}"', h, count=1); assert n == 1, (slug, 'data-ps')
    assert OLD_TAG not in h
    d = OUT / slug; d.mkdir(exist_ok=True, parents=True)
    (d / "index.html").write_text(h)
    print(slug, len(h), 'hyros224699' if '224699.t.hyros.com' in h else 'HYROS?', re.findall(r'data-ps="[^"]*"', h))
