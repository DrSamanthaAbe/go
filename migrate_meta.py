#!/usr/bin/env python3
"""Meta-ads copies of the six product pages from the actuallysleepingllc.com repo,
served at go.actuallysleeping.com/m/<slug>/ so the Hyros click and the thank-you page
are on the same site. Meta pixel + Hyros kept, Google Ads tag removed, source tag fb-<slug>.
Run: python3 migrate_meta.py <learn-checkout> <go-checkout>"""
import re, sys, pathlib
SRC, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SLUGS = ["snoo", "pacifier", "baby-swing", "sleep-courses", "floor-bed", "co-sleeping"]
CLICK = ("<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*=\"typeform.com\"]');"
         "if(a&&window.fbq&&!window.__asSurveySent){window.__asSurveySent=1;fbq('trackCustom','SurveyClick');}},true);</script>")
for slug in SLUGS:
    h = (SRC / slug / "index.html").read_text()
    h, n = re.subn(r'<!-- Google tag \(gtag\.js\) -->.*?<!-- End Google tag -->', CLICK, h, count=1, flags=re.S); assert n == 1, (slug, 'gtag block')
    h, n = re.subn(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex, nofollow">', h, count=1); assert n == 1, slug
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)
    h = re.sub(r'<link rel="canonical" href="[^"]*">', '', h)
    h, n = re.subn(r'data-ps="[^"]*"', f'data-ps="fb-{slug}"', h, count=1); assert n == 1, (slug, 'data-ps')
    assert 'googletagmanager' not in h and 'AW-1859' not in h, slug
    assert "fbq('init','922216413839617')" in h and '224699.t.hyros.com' in h, slug
    d = OUT / "m" / slug; d.mkdir(exist_ok=True, parents=True)
    (d / "index.html").write_text(h)
    print(slug, len(h), re.findall(r'data-ps="[^"]*"', h))
