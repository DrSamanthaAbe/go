#!/usr/bin/env python3
"""Build the Google Ads landing pages for go.actuallysleeping.com.

Each page is the current, proven actuallysleeping.com landing page (base.html)
with the top of the page rewritten to match what the visitor searched for.
Run:  python3 build.py   (writes <slug>/index.html next to this file's ../)
"""
import re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
BASE = (HERE / "base.html").read_text()
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent

SURVEY = "https://27uox5zmhva.typeform.com/to/tNALmTdl"

PAGES = {
    "sleep-consultant": dict(
        source="g-consultant",
        title="Baby Sleep Consultant With a Guarantee | Actually Sleeping",
        desc="Work one-on-one with Dr. Samantha Abrahamson, PharmD, and her team. Your baby sleeps 8-12 hours through the night within 14 days, or you don't pay.",
        eyebrow="Baby Sleep Consultant",
        h1="The Sleep Consultant Who Guarantees <em>8&#8288;&ndash;&#8288;12&nbsp;Hours Through the Night</em> in 14&nbsp;Days.",
        lede="You're done reading advice. You want someone to fix it. Dr. Samantha Abrahamson, PharmD, and her team work with your family one-on-one until your baby sleeps through the night. <strong>700+ babies. 130 video reviews. And the only guarantee of its kind anywhere.</strong>",
        vs_kicker="Before You Hire a Sleep Consultant",
        vs_title="Most sleep consultants hand you a plan. We stay until it works.",
        vs_copy="A consultation and a PDF leave you alone at 3 AM. Here is what you get when a whole team is on your baby, every day, until the job is done.",
        vs_them="A typical sleep consultant",
        rows=[
            ("The plan", "A template, adjusted for your baby's age", "Built from a full diagnostic of your baby, your home and your schedule"),
            ("At 3 AM when it isn't working", "You wait for your next check-in", "You message the team and get told exactly what to do"),
            ("How long they stay", "A set number of check-ins", "Daily one-on-one coaching until your baby is sleeping through"),
            ("If it doesn't work", "You've paid either way", "Sleeping through the night in 14 days, or you don't pay"),
        ],
        why_title="Not a course. Not a PDF. A world-class team on your baby.",
    ),
    "sleep-training": dict(
        source="g-trainer",
        title="Baby Sleep Trainer: Sleep Training Done With You | Actually Sleeping",
        desc="Sleep training done with you by Dr. Samantha Abrahamson, PharmD, and her team. 8-12 hours through the night within 14 days, or you don't pay.",
        eyebrow="Baby Sleep Trainer",
        h1="Sleep Training, Done With You. <em>8&#8288;&ndash;&#8288;12&nbsp;Hours Through the Night</em> Within 14 Days. Guaranteed.",
        lede="You don't need another method to try on your own. You need a baby sleep trainer in your corner every night. Dr. Samantha Abrahamson, PharmD, and her team coach you one-on-one until it's done. <strong>700+ babies. 130 video reviews. And the only guarantee of its kind anywhere.</strong>",
        vs_kicker="Why Sleep Training Fails At Home",
        vs_title="Sleep training on your own is guessing. This is coached, night by night.",
        vs_copy="The method is rarely the problem. Doing it alone, tired, at 3 AM is. Here is the difference a team makes.",
        vs_them="Sleep training on your own",
        rows=[
            ("The plan", "A book, a course or a method from the internet", "Built from a full diagnostic of your baby, your home and your schedule"),
            ("At 3 AM when it isn't working", "You guess, give in, or start over tomorrow", "You message the team and get told exactly what to do"),
            ("When the plan needs to change", "You find out weeks later", "Adjusted in real time, every day"),
            ("If it doesn't work", "You're back where you started", "Sleeping through the night in 14 days, or you don't pay"),
        ],
        why_title="Not a course. Not an app. A world-class team on your baby.",
    ),
    "night-nurse": dict(
        source="g-nightnurse",
        title="Night Nurse Alternative: Get Your Baby Sleeping Through | Actually Sleeping",
        desc="A night nurse handles the wake-ups. Dr. Samantha Abrahamson, PharmD, and her team end them: 8-12 hours through the night within 14 days, or you don't pay.",
        eyebrow="Before You Hire a Night Nurse",
        h1="A Night Nurse Covers Tonight. We Get Your Baby <em>Sleeping Through Every Night.</em>",
        lede="A night nurse gets up so you don't have to. Your baby still wakes. Dr. Samantha Abrahamson, PharmD, and her team coach your family one-on-one until your baby sleeps 8&ndash;12 hours through the night, within 14 days. <strong>700+ babies. 130 video reviews. Guaranteed.</strong>",
        vs_kicker="Night Nurse vs. Actually Sleeping",
        vs_title="A night nurse handles the wake-ups. We end them.",
        vs_copy="Overnight help gets you through a hard stretch. It doesn't change how your baby sleeps. Here is the difference.",
        vs_them="A night nurse",
        rows=[
            ("Who is up at 2 AM", "She is, every night she's booked", "Nobody. Your baby is asleep"),
            ("What your baby learns", "To be settled by someone else", "To fall asleep and stay asleep on their own"),
            ("How long you need it", "For as long as the wake-ups last", "Most babies sleep through within 24&ndash;48 hours"),
            ("If your baby still isn't sleeping", "You keep booking nights", "Sleeping through the night in 14 days, or you don't pay"),
        ],
        why_title="Not a night shift. A world-class team that fixes the sleep itself.",
    ),
}

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#14110d">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="data:,">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<style>html,body{{margin:0;padding:0;background:#14110d}}</style>

<!-- Google tag (Google Ads account 134-139-8046) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18599035563"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'AW-18599035563');
// Survey click conversion (fires once, on the first click of a survey button)
(function(){{
  var sent = false;
  document.addEventListener('click', function(e){{
    var a = e.target.closest ? e.target.closest('a[href*="typeform.com"]') : null;
    if(!a || sent) return;
    sent = true;
    gtag('event','conversion',{{'send_to':'AW-18599035563/c46WCMCGsMEdEKuF26RF'}});
  }}, true);
}})();
</script>

<!-- Hyros universal script -->
<script>
var hyrosHead = document.head;
var hyrosScript = document.createElement('script');
hyrosScript.type = 'text/javascript';
hyrosScript.src = "https://224699.t.hyros.com/v1/lst/universal-script?ph=52b0ccf9192fd07c6af0069c3e3cf7ee1ea2d9d7bde7fc9c8e3d5153bfc8aedf&tag=!clicked&ref_url=" + encodeURIComponent(document.URL);
hyrosHead.appendChild(hyrosScript);
</script>
</head>
<body>
"""

# Styles for the one new section, written in the page's own design system
# (same tokens, same type, same radius), plus small craft fixes.
EXTRA_CSS = """
/* ===== GOOGLE LANDING PAGES: comparison section + craft fixes ===== */
#as-home h1,#as-home h2,#as-home .sec-title{text-wrap:balance}
#as-home .lede,#as-home .sec-copy{text-wrap:pretty}
#as-home .counter-num,#as-home .vs-table{font-variant-numeric:tabular-nums}
#as-home a,#as-home button{touch-action:manipulation}
#as-home .btn-cta:active{transform:scale(.97);box-shadow:0 6px 16px rgba(201,162,75,.35)}
#as-home .btn-cta:focus-visible,#as-home .tab:focus-visible,#as-home a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
#as-home .vs{background:var(--cream);padding:40px 0 34px}
#as-home .vs .sec-kicker,#as-home .vs .sec-title,#as-home .vs .sec-copy{text-align:center;margin-left:auto;margin-right:auto}
#as-home .vs-table{position:relative;display:grid;grid-template-columns:1fr;max-width:860px;margin:22px auto 0;border-radius:var(--radius);background:var(--paper);border:1px solid rgba(20,17,13,.08);box-shadow:var(--shadow);overflow:hidden}
#as-home .vs-row{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid rgba(20,17,13,.07)}
#as-home .vs-row:first-child{border-top:0}
#as-home .vs-q{grid-column:1 / -1;padding:14px 18px 0;font-size:11px;font-weight:900;letter-spacing:.2em;text-transform:uppercase;color:var(--gold-deep)}
#as-home .vs-a,#as-home .vs-b{padding:8px 18px 16px;font-size:15px;line-height:1.5}
#as-home .vs-a{color:var(--muted)}
#as-home .vs-b{color:var(--ink);font-weight:700;background:rgba(201,162,75,.10);border-left:1px solid rgba(201,162,75,.35)}
#as-home .vs-head .vs-a,#as-home .vs-head .vs-b{padding:14px 18px;font-family:'Playfair Display',serif;font-size:17px;font-weight:700;line-height:1.2}
#as-home .vs-head .vs-a{color:var(--soft)}
#as-home .vs-head .vs-b{background:var(--ink);color:var(--cream);border-left-color:var(--ink)}
#as-home .vs-head .vs-b{gap:.28em}
#as-home .vs-head .vs-b em{font-style:italic;color:var(--gold)}
#as-home .vs-row:not(.vs-head) .vs-a{grid-column:1;grid-row:2}
#as-home .vs-row:not(.vs-head) .vs-b{grid-column:2;grid-row:2;border-top:1px solid rgba(201,162,75,.25);margin-top:10px;padding-top:12px}
#as-home .vs-row:not(.vs-head) .vs-a{margin-top:10px;padding-top:12px;border-top:1px solid rgba(20,17,13,.06)}
#as-home .vs-q{padding-bottom:0}
@media(min-width:760px){
  #as-home .vs-row{grid-template-columns:.8fr 1fr 1.15fr}
  #as-home .vs-q{grid-column:1;grid-row:1;padding:18px 20px;font-size:12px;letter-spacing:.14em;display:flex;align-items:center}
  #as-home .vs-a,#as-home .vs-b{padding:18px 20px;display:flex;align-items:center}
  #as-home .vs-row:not(.vs-head) .vs-a{grid-column:2;grid-row:1;margin-top:0;padding-top:18px;border-top:0}
  #as-home .vs-row:not(.vs-head) .vs-b{grid-column:3;grid-row:1;margin-top:0;padding-top:18px;border-top:0}
  #as-home .vs-head .vs-a{grid-column:2}
  #as-home .vs-head .vs-b{grid-column:3}
}
@media(prefers-reduced-motion:reduce){
  #as-home *,#asVslFrame *,#asVslBlock *{animation:none!important;transition:none!important}
}
"""

FOOT_SCRIPT = """
<script>
(function(){
  // Carry the ad source through to the survey. URL value wins; otherwise this page's default.
  var def = %(source)r, src = '';
  try { src = (new URLSearchParams(location.search).get('page_source') || '').replace(/[^a-zA-Z0-9_-]/g,'').slice(0,40); } catch(e){}
  var tag = src || def;
  document.querySelectorAll('a[href*="typeform.com"]').forEach(function(a){
    a.href = a.href.split('#')[0] + '#page_source=' + tag;
  });
})();
</script>
</body>
</html>
"""


def sub_once(text, old, new, label):
    if text.count(old) != 1:
        raise SystemExit(f"[{label}] expected exactly 1 match, found {text.count(old)}")
    return text.replace(old, new)


def vs_section(p):
    rows = "".join(
        f'\n        <div class="vs-row"><div class="vs-q">{q}</div><div class="vs-a">{a}</div><div class="vs-b">{b}</div></div>'
        for q, a, b in p["rows"]
    )
    return f"""  <!-- ===== COMPARISON (matched to the search) ===== -->
  <section class="vs">
    <div class="wrap">
      <div class="sec-kicker">{p['vs_kicker']}</div>
      <h2 class="sec-title narrow">{p['vs_title']}</h2>
      <p class="sec-copy">{p['vs_copy']}</p>
      <div class="vs-table">
        <div class="vs-row vs-head"><div class="vs-a">{p['vs_them']}</div><div class="vs-b">Actually <em>Sleeping</em></div></div>{rows}
      </div>
    </div>
  </section>
"""


def build(slug, p):
    h = BASE
    # 1. Drop structured data meant for the indexed homepage.
    h, n = re.subn(r'<script type="application/ld\+json">.*?</script>\s*', "", h, flags=re.S)
    # 2. Remove nav links that leave the page.
    h, n = re.subn(r'\s*<nav class="navlinks">.*?</nav>', "", h, count=1, flags=re.S)
    assert n == 1, "navlinks"
    # 3. Hero copy matched to the search.
    h = sub_once(h, '<div class="eyebrow">For Parents Who Can\'t Afford Bad Sleep</div>',
                 f'<div class="eyebrow">{p["eyebrow"]}</div>', "eyebrow")
    h, n = re.subn(r"<h1>.*?</h1>", lambda m: f"<h1>{p['h1']}</h1>", h, count=1, flags=re.S)
    assert n == 1, "h1"
    h, n = re.subn(r'<p class="lede">.*?</p>', lambda m: f'<p class="lede">\n        {p["lede"]}\n      </p>', h, count=1, flags=re.S)
    assert n == 1, "lede"
    # 4. Comparison section right after the hero.
    h = sub_once(h, "  <!-- ===== WHO IT'S FOR ===== -->", vs_section(p) + "  <!-- ===== WHO IT'S FOR ===== -->", "vs")
    # 5. 'Why it works' headline.
    h = sub_once(h, '<h2 class="sec-title">Not a course. Not an app. A world-class team on your baby.</h2>',
                 f'<h2 class="sec-title">{p["why_title"]}</h2>', "why")
    # 6. Survey links carry this page's source.
    h = h.replace(SURVEY + "#page_source=homepage", SURVEY + "#page_source=" + p["source"])
    assert "page_source=homepage" not in h
    # 7. Extra CSS at the end of the page's stylesheet.
    h = sub_once(h, "</style>", EXTRA_CSS + "</style>", "css")
    page = HEAD.format(title=p["title"], desc=p["desc"]) + h + FOOT_SCRIPT % {"source": p["source"]}
    d = OUT / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page)
    print(f"built {slug}/index.html  {len(page):,} bytes")


if __name__ == "__main__":
    for slug, p in PAGES.items():
        build(slug, p)
