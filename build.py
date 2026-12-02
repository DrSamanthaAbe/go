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
        plain=True, autoplay=True, scrollplay=True,  # Dec 1: Kale: use the normal homepage for these searches
        source="g-consultant",
        pain="ask",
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
        plain=True, autoplay=True, scrollplay=True,
        source="g-trainer",
        pain="wake",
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
    "smart-bassinet": dict(
        source="g-bassinet",
        pain="bassinet",
        hook="oe5gbfx3bn",
        title="Before You Buy a Smart Bassinet | Actually Sleeping",
        desc="A smart bassinet rocks your baby back to sleep and your baby learns to need it. Dr. Samantha Abrahamson, PharmD, and her team start with newborns and expecting parents: sleeping through the night by 8 to 10 weeks, guaranteed.",
        eyebrow="Before You Buy a Smart Bassinet",
        h1="A Smart Bassinet Won't Get Your Baby Sleeping Through the Night. <em>Starting Young Will.</em>",
        lede="A $2,000 bassinet rocks your baby back to sleep, and your baby learns to need it. Dr. Samantha Abrahamson, PharmD, and her team start with newborns and expecting parents: sleeping through the night by 8 to 10 weeks, with no cry-it-out battles. <strong>700+ babies. 130 video reviews. Guaranteed.</strong>",
        vs_kicker="Smart Bassinet vs. Actually Sleeping",
        vs_title="A bassinet rocks your baby. We teach your baby to sleep.",
        vs_copy="One builds a habit you'll have to break. The other builds the skill from the start.",
        vs_them="A smart bassinet",
        rows=[
            ("What it does", "Rocks and shushes your baby back to sleep", "Teaches your baby to fall asleep on their own"),
            ("Night wake-ups", "They keep coming, and you still get up", "Sleeping through the night by 8 to 10 weeks"),
            ("The habit it builds", "A baby who needs motion to fall asleep", "A baby who falls asleep on their own, anywhere"),
            ("Travel, daycare, grandma's", "No bassinet, no sleep", "The skill goes where your baby goes"),
            ("When your baby outgrows it", "An older, stronger baby and a habit to break", "Nothing to break. The habits were right from the start"),
            ("If it doesn't work", "You own a $2,000 bassinet", "Guaranteed, or you don't pay"),
        ],
        why_title="Not a gadget. A world-class team on your baby.",
    ),
    "night-nurse": dict(
        source="g-nightnurse",
        pain="nurse",
        title="Night Nurse Alternative: Get Your Baby Sleeping Through | Actually Sleeping",
        desc="A night nurse handles the wake-ups. Dr. Samantha Abrahamson, PharmD, and her team end them: 8-12 hours through the night within 14 days, or you don't pay.",
        eyebrow="Before You Hire a Night Nurse",
        h1="A Night Nurse Covers Tonight. We Get Your Baby <em>Sleeping Through Every Night.</em>",
        lede="A night nurse means a stranger in your house and a bill every night, and your baby still wakes up. Dr. Samantha Abrahamson, PharmD, and her team fix the sleep itself: 8&ndash;12 hours through the night, within 14 days. <strong>700+ babies. 130 video reviews. Guaranteed.</strong>",
        vs_kicker="Night Nurse vs. Actually Sleeping",
        vs_title="A night nurse handles the wake-ups. We end them.",
        vs_copy="Overnight help gets you through a hard stretch. It doesn't change how your baby sleeps.",
        vs_them="A night nurse",
        rows=[
            ("Who is in your house at night", "A stranger, living in your home", "Just your family"),
            ("Who is up at 2 AM", "She is. And your baby still wakes", "Nobody. Your baby is asleep"),
            ("What you pay", "A bill every single night, for months", "One program, with a guarantee"),
            ("What your baby learns", "To be settled by someone else", "To fall asleep and stay asleep on their own"),
            ("When it ends", "The wake-ups are still there", "Sleeping through in 14 days, or you don't pay"),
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

{tags}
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
#as-home .vs{background:var(--cream);padding:44px 0 38px}
#as-home .vs .sec-kicker,#as-home .vs .sec-title,#as-home .vs .sec-copy{text-align:center;margin-left:auto;margin-right:auto}
#as-home .vs .sec-copy{font-size:16px}
#as-home .vs2{max-width:900px;margin:26px auto 0}
#as-home .vs2-head{display:none}
#as-home .vs2-row{padding:18px 0;border-top:1px solid rgba(20,17,13,.1)}
#as-home .vs2-row:first-of-type{border-top:0}
#as-home .vs2-row h3{font-family:'Playfair Display',serif;font-size:20px;font-weight:700;line-height:1.2;color:var(--ink);margin-bottom:10px}
#as-home .vs2-row p{position:relative;font-size:16px;line-height:1.45;padding-left:34px}
#as-home .vs2-row p i{position:absolute;left:0;top:0;width:24px;height:24px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-size:13px;font-weight:900;line-height:1}
#as-home .vs2 .them{color:var(--soft)}
#as-home .vs2 .them i{background:rgba(20,17,13,.08);color:var(--muted)}
#as-home .vs2 .them b{display:block;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:2px}
#as-home .vs2 .us{margin-top:10px;background:var(--ink);color:var(--cream);font-weight:700;font-size:17px;border-radius:14px;padding:14px 16px 14px 50px}
#as-home .vs2 .us i{left:16px;top:14px;background:var(--gold);color:var(--ink)}
#as-home .vs2 .us b{display:block;font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);margin-bottom:2px}
#as-home .vs2 .us i{transform:scale(0);opacity:0}
#as-home .vs2.in .us i{animation:asCheck .34s cubic-bezier(.2,.8,.2,1) both}
#as-home .vs2.in .vs2-row:nth-of-type(2) .us i{animation-delay:.12s}
#as-home .vs2.in .vs2-row:nth-of-type(3) .us i{animation-delay:.24s}
#as-home .vs2.in .vs2-row:nth-of-type(4) .us i{animation-delay:.36s}
#as-home .vs2.in .vs2-row:nth-of-type(5) .us i{animation-delay:.48s}
@keyframes asCheck{from{transform:scale(0);opacity:0}to{transform:scale(1);opacity:1}}
@media(min-width:760px){
  #as-home .vs2{display:grid;grid-template-columns:.78fr 1fr 1.12fr;column-gap:0;position:relative}
  #as-home .vs2-head,#as-home .vs2-row{display:contents}
  #as-home .vs2-head span{padding:0 22px 14px;font-family:'Playfair Display',serif;font-size:19px;font-weight:700;color:var(--soft);align-self:end}
  #as-home .vs2-head span:first-child{grid-column:2}
  #as-home .vs2-head span:last-child{grid-column:3;color:var(--cream);background:var(--ink);border-radius:20px 20px 0 0;padding:22px 26px 14px}
  #as-home .vs2-head em{font-style:italic;color:var(--gold)}
  #as-home .vs2-row h3{grid-column:1;margin:0;padding:22px 22px 22px 0;font-size:21px;border-top:1px solid rgba(20,17,13,.1);display:flex;align-items:center}
  #as-home .vs2-row .them{grid-column:2;padding:22px 22px 22px 56px;border-top:1px solid rgba(20,17,13,.1);font-size:16.5px;display:flex;align-items:center}
  #as-home .vs2-row .them i{left:22px;top:50%;margin-top:-12px}
  #as-home .vs2-row .us{grid-column:3;margin:0;border-radius:0;padding:22px 26px 22px 62px;font-size:18px;border-top:1px solid rgba(250,247,241,.12);display:flex;align-items:center}
  #as-home .vs2-row .us i{left:26px;top:50%;margin-top:-12px}
  #as-home .vs2-row:last-child .us{border-radius:0 0 20px 20px;padding-bottom:26px}
  #as-home .vs2 .them b,#as-home .vs2 .us b{display:none}
}
/* ===== ASK-THEM LIST (sleep consultant page) ===== */
#as-home .ask{list-style:none;max-width:760px;margin:26px auto 0;text-align:left;counter-reset:ask}
#as-home .ask li{padding:20px 0;border-top:1px solid rgba(250,247,241,.16)}
#as-home .ask li:first-child{border-top:0;padding-top:4px}
#as-home .ask-q{font-family:'Playfair Display',serif;font-size:clamp(20px,3vw,25px);font-weight:600;line-height:1.25;color:var(--cream)}
#as-home .ask-a{position:relative;margin-top:12px;padding:14px 16px 14px 52px;border-radius:14px;background:var(--gold);color:var(--ink);font-size:16.5px;font-weight:700;line-height:1.45}
#as-home .ask-a i{position:absolute;left:16px;top:14px;width:24px;height:24px;border-radius:50%;background:var(--ink);color:var(--gold);display:flex;align-items:center;justify-content:center;font-style:normal;font-size:13px;font-weight:900}
#as-home .ask-a b{display:block;font-size:11px;font-weight:900;letter-spacing:.12em;text-transform:uppercase;margin-bottom:2px;opacity:.75}
#as-home .ask.anim .ask-a{opacity:0;transform:translateY(8px)}
#as-home .ask.anim.in .ask-a{animation:asAsk .42s cubic-bezier(.2,.8,.2,1) both}
#as-home .ask.anim.in li:nth-child(2) .ask-a{animation-delay:.35s}
#as-home .ask.anim.in li:nth-child(3) .ask-a{animation-delay:.7s}
#as-home .ask.anim.in li:nth-child(4) .ask-a{animation-delay:1.05s}
#as-home .ask.anim.in li:nth-child(5) .ask-a{animation-delay:1.4s}
@keyframes asAsk{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
#as-home .stage-big{font-family:'Playfair Display',serif;font-weight:700;font-size:clamp(30px,6vw,52px);line-height:1.08;letter-spacing:-.02em;color:var(--gold);margin-top:6px;text-wrap:balance}
#as-home .stage-copy{font-size:16.5px;line-height:1.6;color:rgba(250,247,241,.9);max-width:560px;margin:12px auto 0;text-wrap:pretty}
#as-home .stage-box{margin-top:30px}
#as-home .stage-lead{font-family:'Playfair Display',serif;font-size:clamp(20px,3vw,26px);line-height:1.2;color:var(--cream);margin-bottom:16px;text-wrap:balance}
#as-home .sy{margin:38px auto 0;max-width:760px}
#as-home .sy-title{font-family:'Playfair Display',serif;font-size:clamp(24px,3.4vw,32px);color:var(--gold);line-height:1.15}
#as-home .sy-sub{font-size:16px;color:rgba(250,247,241,.85);margin:8px auto 20px;max-width:520px}
#as-home .sy-item{display:grid;grid-template-columns:230px 1fr;gap:28px;align-items:center;text-align:left;margin-top:26px;padding-top:26px;border-top:1px solid rgba(250,247,241,.14)}
#as-home .sy-vid{border-radius:14px;overflow:hidden;border:1px solid rgba(201,162,75,.4);background:#000;aspect-ratio:9/16}
#as-home .sy-vid wistia-player{display:block}
#as-home .sy-text h3{font-family:'Playfair Display',serif;font-weight:700;font-size:clamp(21px,2.6vw,27px);line-height:1.2;color:var(--cream);margin:0 0 14px;text-wrap:balance}
#as-home .sy-text ul{list-style:none;margin:0;padding:0}
#as-home .sy-text li{position:relative;padding:0 0 12px 26px;font-size:16px;line-height:1.5;color:rgba(250,247,241,.88)}
#as-home .sy-text li:before{content:'';position:absolute;left:2px;top:.55em;width:10px;height:10px;border-radius:50%;background:var(--gold)}
@media(max-width:640px){#as-home .sy-item{grid-template-columns:1fr;gap:18px}#as-home .sy-vid{width:min(260px,74vw);margin:0 auto}}
#as-home .hook-vid{width:min(300px,74vw);margin:18px auto 20px;border-radius:18px;overflow:hidden;border:1px solid rgba(201,162,75,.45);background:#000;aspect-ratio:9/16;box-shadow:0 18px 50px rgba(0,0,0,.45)}
#as-home .hook-vid wistia-player{display:block}
#as-home .vsl-late .vsl-zone{max-width:860px;margin:0 auto}
#as-home .hook-proof{font-size:13.5px;font-weight:800;letter-spacing:.02em;color:var(--cream);margin:0 auto 16px}
#as-home .hook-proof .hp-stars{color:#ffc400;font-size:16px;letter-spacing:1px;margin-right:4px}
#as-home .hook-proof i{font-style:normal;opacity:.5;margin:0 5px}
#as-home .feefo-top{max-width:760px;margin:16px auto 0;background:#fff;border:1px solid rgba(201,162,75,.35);border-radius:18px;padding:8px;overflow:hidden}
#as-home .feefo-top feefo-service-carousel{display:block}
#as-home .hook-vid{position:relative}
#as-home .hook-sound{position:absolute;top:12px;right:12px;z-index:5;border:0;border-radius:999px;background:var(--gold);color:var(--ink);font:800 13.5px 'Outfit',sans-serif;letter-spacing:.02em;padding:10px 15px;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.45)}
#as-home .hook-sound:active{transform:scale(.97)}
#as-home .hook-sound:focus-visible{outline:2px solid #fff;outline-offset:2px}
#as-home .hook-sound[hidden]{display:none}
/* ===== NIGHT NURSE COST METER ===== */
#as-home .meter{background:var(--ink2);color:var(--cream);padding:44px 0 46px;border-top:1px solid rgba(201,162,75,.25);text-align:center}
#as-home .meter .sec-kicker{color:var(--gold)}
#as-home .meter h2{font-family:'Playfair Display',serif;font-weight:600;font-size:clamp(26px,4vw,38px);line-height:1.12;letter-spacing:-.02em;max-width:760px;margin:0 auto 10px;color:var(--cream)}
#as-home .meter h2 em{font-style:italic;color:var(--gold)}
#as-home .meter .meter-copy{font-size:16px;line-height:1.6;color:rgba(250,247,241,.8);max-width:640px;margin:0 auto}
#as-home .meter-box{max-width:720px;margin:26px auto 0;border:1px solid rgba(201,162,75,.45);border-radius:20px;padding:24px 18px 22px;background:rgba(201,162,75,.06)}
#as-home .meter-q{font-size:13px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--gold-soft);margin-bottom:8px}
#as-home .meter-opts{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-bottom:18px}
#as-home .meter-opt{appearance:none;font:inherit;font-size:15px;font-weight:700;min-height:44px;padding:10px 18px;border-radius:999px;border:1px solid rgba(250,247,241,.3);background:transparent;color:var(--cream);cursor:pointer;transition:background-color .15s ease,color .15s ease,border-color .15s ease,transform .12s ease}
#as-home .meter-opt:active{transform:scale(.97)}
#as-home .meter-opt[aria-pressed="true"]{background:var(--gold);border-color:var(--gold);color:var(--ink)}
#as-home .meter-opt:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
#as-home .meter-total{font-family:'Playfair Display',serif;font-weight:700;font-size:clamp(52px,12vw,104px);line-height:1;letter-spacing:-.03em;color:var(--gold);font-variant-numeric:tabular-nums;margin-top:4px}
#as-home .meter-sub{font-size:16px;font-weight:700;color:var(--cream);margin-top:8px}
#as-home .meter-sub span{color:var(--gold)}
#as-home .meter-note{font-size:12.5px;line-height:1.5;color:rgba(250,247,241,.55);margin-top:12px}
#as-home .meter-pains{list-style:none;display:grid;grid-template-columns:1fr;gap:0;max-width:720px;margin:26px auto 0;text-align:left}
#as-home .meter-pains li{padding:16px 0;border-top:1px solid rgba(250,247,241,.14)}
#as-home .meter-pains li strong{display:block;font-family:'Playfair Display',serif;font-size:20px;font-weight:700;color:var(--cream);margin-bottom:4px}
#as-home .meter-pains li span{font-size:15.5px;line-height:1.55;color:rgba(250,247,241,.78)}
#as-home .meter-end{font-family:'Playfair Display',serif;font-style:italic;font-size:clamp(19px,2.8vw,24px);line-height:1.35;color:var(--gold);max-width:640px;margin:22px auto 0}
@media(min-width:760px){#as-home .meter-pains{grid-template-columns:1fr 1fr 1fr;gap:26px}#as-home .meter-pains li{border-top:2px solid var(--gold);padding:16px 0 0}}
@media(min-width:760px){#as-home .meter-pains.meter-pains-5{grid-template-columns:1fr;gap:0;max-width:640px}#as-home .meter-pains.meter-pains-5 li{border-top:1px solid rgba(250,247,241,.14);padding:16px 0;display:grid;grid-template-columns:230px 1fr;gap:20px;align-items:baseline}#as-home .meter-pains.meter-pains-5 li strong{margin:0}}
@media(prefers-reduced-motion:reduce){
  #as-home *,#asVslFrame *,#asVslBlock *{animation:none!important;transition:none!important}
}
"""

NURSE_SY = """      <div class="sy">
        <div class="sy-title">One more video, from Dr. Sam's husband</div>
        <p class="sy-sub">Here's what it covers, so you know what you'll get from watching.</p>
        <div class="sy-item">
          <div class="sy-vid"><wistia-player media-id="vi57xs8ea5" aspect="0.5625" player-color="c9a24b"></wistia-player></div>
          <div class="sy-text">
            <h3>Stop looking for a night nurse and watch this first</h3>
            <ul>
              <li>Why paying someone to cover your nights doesn't change how your baby sleeps</li>
              <li>How a typical sleep consultant works, and why it drags on for weeks</li>
              <li>How Dr. Sam and her team work instead: hands-on support from day one, with everything tracked for you</li>
              <li>The guarantee, in plain terms</li>
            </ul>
          </div>
        </div>
      </div>
"""

GOOGLE_TAGS = '<!-- Google tag (Google Ads account 134-139-8046) -->\n<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18599035563"></script>\n<script>\nwindow.dataLayer = window.dataLayer || [];\nfunction gtag(){dataLayer.push(arguments);}\ngtag(\'js\', new Date());\ngtag(\'config\', \'AW-18599035563\');\n// Survey click conversion (fires once, on the first click of a survey button)\n(function(){\n  var sent = false;\n  document.addEventListener(\'click\', function(e){\n    var a = e.target.closest ? e.target.closest(\'a[href*="typeform.com"]\') : null;\n    if(!a || sent) return;\n    sent = true;\n    gtag(\'event\',\'conversion\',{\'send_to\':\'AW-18599035563/c46WCMCGsMEdEKuF26RF\'});\n  }, true);\n})();\n</script>\n\n'
META_TAGS = '<!-- Meta Pixel (Meta ads version of this page: no Google Ads tag here) -->\n<script>\n!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version=\'2.0\';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,\'script\',\'https://connect.facebook.net/en_US/fbevents.js\');\nfbq(\'init\',\'922216413839617\');\nfbq(\'track\',\'PageView\');\n// Survey click (fires once, on the first click of a survey button)\n(function(){\n  var sent = false;\n  document.addEventListener(\'click\', function(e){\n    var a = e.target.closest ? e.target.closest(\'a[href*="typeform.com"]\') : null;\n    if(!a || sent) return;\n    sent = true;\n    fbq(\'trackCustom\',\'SurveyClick\');\n  }, true);\n})();\n</script>\n<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=922216413839617&ev=PageView&noscript=1"></noscript>\n'

FOOT_SCRIPT = """
<script>
(function(){
  // Carry the ad source through to the survey. URL value wins; otherwise this page's default.
  var def = %(source)r, src = '';
  try { src = (new URLSearchParams(location.search).get('page_source') || '').replace(/[^a-zA-Z0-9_-]/g,'').slice(0,40); } catch(e){}
  var tag = src || def; window.__asTag = tag;
  document.querySelectorAll('a[href*="typeform.com"]').forEach(function(a){
    a.href = a.href.split('#')[0] + '#page_source=' + tag;
  });
})();
(function(){
  // Comparison: the checks pop in once, when the section scrolls into view.
  var vs = document.getElementById('asVs');
  if(vs){
    if('IntersectionObserver' in window){
      var io = new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){vs.classList.add('in');io.disconnect();}});},{threshold:.25});
      io.observe(vs);
    } else { vs.classList.add('in'); }
  }
  // "Ask them" answers appear one after another when the list scrolls into view.
  var ask = document.getElementById('asAsk');
  var still = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(ask && !still && 'IntersectionObserver' in window){
    ask.classList.add('anim');
    var io3 = new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){ask.classList.add('in');io3.disconnect();}});},{threshold:.15});
    io3.observe(ask);
  }
  // Smart bassinet: show newborn reviews first.
  if(document.getElementById('asStage')){ setTimeout(function(){ var t=document.querySelector('#reviewTabs [data-filter="newborn"]'); if(t) t.click(); }, 400); }
  // Smart bassinet: stage selector swaps the message and tags the survey link with the stage.
  var st = document.getElementById('asStage');
  if(st){
    st.addEventListener('click', function(ev){
      var b = ev.target.closest ? ev.target.closest('.meter-opt[data-stage]') : null; if(!b) return;
      var stage = b.getAttribute('data-stage');
      st.querySelectorAll('.meter-opt').forEach(function(o){o.setAttribute('aria-pressed', o === b ? 'true' : 'false');});
      st.querySelectorAll('.stage-panel').forEach(function(p){p.hidden = p.getAttribute('data-for') !== stage;});
      var base = (window.__asTag || def).replace(/-(expecting|newborn|older)$/, '');
      document.querySelectorAll('a[href*="typeform.com"]').forEach(function(a){
        a.href = a.href.split('#')[0] + '#page_source=' + base + '-' + stage;
      });
    });
  }
  // Meters. Night nurse: $40 an hour x 10 hours x nights. Sleep training: wake-ups a night x 30 nights a month.
  var m = document.getElementById('asMeter'); if(!m) return;
  var kind = m.getAttribute('data-meter');
  var v = kind === 'nurse' ? {nights:7, weeks:52} : {months:6, wakes:3};
  var shown = 0, raf = 0;
  var total = document.getElementById('asMeterTotal'), nEl = document.getElementById('asMeterNights');
  function calc(){
    return kind === 'nurse'
      ? {big: 40 * 10 * v.nights * v.weeks, small: v.nights * v.weeks, money: true}
      : {big: v.months * 30 * v.wakes, small: 30 * v.wakes, money: false};
  }
  function fmt(n, money){return (money ? '$' : '') + Math.round(n).toLocaleString('en-US');}
  function run(){
    var c = calc(), target = c.big;
    nEl.textContent = c.small.toLocaleString('en-US');
    cancelAnimationFrame(raf);
    if(still){ shown = target; total.textContent = fmt(target, c.money); return; }
    var from = shown, t0 = null, dur = 900;
    function step(ts){
      if(!t0) t0 = ts;
      var p = Math.min((ts - t0) / dur, 1), e = 1 - Math.pow(1 - p, 3);
      shown = from + (target - from) * e;
      total.textContent = fmt(shown, c.money);
      if(p < 1) raf = requestAnimationFrame(step);
    }
    raf = requestAnimationFrame(step);
  }
  m.addEventListener('click', function(ev){
    var b = ev.target.closest ? ev.target.closest('.meter-opt') : null; if(!b) return;
    var group = b.parentNode.querySelectorAll('.meter-opt');
    for(var i=0;i<group.length;i++) group[i].setAttribute('aria-pressed','false');
    b.setAttribute('aria-pressed','true');
    ['nights','weeks','months','wakes'].forEach(function(k){
      if(b.hasAttribute('data-'+k)) v[k] = +b.getAttribute('data-'+k);
    });
    run();
  });
  if('IntersectionObserver' in window && !still){
    total.textContent = calc().money ? '$0' : '0';
    var io2 = new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){run();io2.disconnect();}});},{threshold:.4});
    io2.observe(total);
  }
})();
</script>
</body>
</html>
"""


NOTE_NURSE = dict(kicker="Looking for a night nurse?",
                  title="A night nurse covers tonight. <em>We fix the sleep for good.</em>",
                  copy="A night nurse gets you through the night, and you need her again tomorrow. Dr. Sam and her team teach your baby to sleep 8&ndash;12 hours through the night on their own, so your nights are yours again.",
                  vid="eiexdabosj")
NOTE_BASSINET = dict(kicker="Shopping for a Snoo or a smart bassinet?",
                     title="A bassinet rocks your baby back to sleep. <em>We teach your baby to sleep.</em>",
                     copy="A smart bassinet helps until your baby outgrows it. Dr. Sam and her team get your baby sleeping 8&ndash;12 hours through the night in their own crib, with or without one.",
                     vid="oe5gbfx3bn")

SCROLLPLAY = """<!-- ===== Videos play (muted) when scrolled into view; tap still opens them with sound ===== -->
<script>
(function(){
  try{
    if(!('IntersectionObserver' in window))return;
    if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
    if(navigator.connection&&navigator.connection.saveData)return;
    var tiles=[].slice.call(document.querySelectorAll('#as-home .rvid-video[data-src], #as-home .faqvid-video[data-src]'));
    var ratio=new Map(),cur=null,timer=null;
    function stop(){if(cur){var f=cur.querySelector('iframe.as-inview');if(f)f.parentNode.removeChild(f);cur=null;}}
    function start(t){
      if(cur===t)return;stop();
      var lb=document.getElementById('asVideoLightbox');if(lb&&lb.classList.contains('open'))return;
      var f=document.createElement('iframe');f.className='as-inview';
      f.src=t.getAttribute('data-src')+'&muted=true&silentAutoPlay=true&playbar=false&playButton=false&smallPlayButton=false&volumeControl=false&fullscreenButton=false&settingsControl=false&controlsVisibleOnLoad=false&endVideoBehavior=loop';
      f.setAttribute('allow','autoplay');f.setAttribute('frameborder','0');f.setAttribute('scrolling','no');f.setAttribute('tabindex','-1');f.setAttribute('aria-hidden','true');
      f.style.cssText='position:absolute;top:0;left:0;width:100%;height:100%;border:0;z-index:2;pointer-events:none';
      t.appendChild(f);cur=t;
    }
    function pick(){
      var best=null,bd=1e9,mid=window.innerHeight/2,midx=window.innerWidth/2;
      tiles.forEach(function(t){
        if((ratio.get(t)||0)<0.8)return;
        var r=t.getBoundingClientRect();var d=Math.abs((r.top+r.bottom)/2-mid)+Math.abs((r.left+r.right)/2-midx);
        if(d<bd){bd=d;best=t;}
      });
      if(best)start(best);else stop();
    }
    var io=new IntersectionObserver(function(es){
      es.forEach(function(e){ratio.set(e.target,e.intersectionRatio);});
      clearTimeout(timer);timer=setTimeout(pick,350);
    },{threshold:[0,0.5,0.8,1]});
    tiles.forEach(function(t){io.observe(t);t.addEventListener('click',stop,true);});
    // Sam's short video in the note section: same behaviour.
    var wp=document.querySelector('#as-home section.meter .hook-vid wistia-player');
    if(wp){
      var touched=false;wp.addEventListener('click',function(){touched=true;},true);
      new IntersectionObserver(function(es){
        es.forEach(function(e){
          if(touched)return;
          try{
            if(e.intersectionRatio>=0.8){wp.muted=true;var r=wp.play&&wp.play();if(r&&r.catch)r.catch(function(){});}
            else if(wp.pause){wp.pause();}
          }catch(_){}
        });
      },{threshold:[0,0.8]}).observe(wp);
    }
  }catch(e){}
})();
</script>
"""

def sub_once(text, old, new, label):
    if text.count(old) != 1:
        raise SystemExit(f"[{label}] expected exactly 1 match, found {text.count(old)}")
    return text.replace(old, new)


def vs_section(p):
    them = p["vs_them"]
    rows = "".join(
        f"""
        <div class="vs2-row">
          <h3>{q}</h3>
          <p class="them"><i aria-hidden="true">&#10005;</i><b>{them}</b>{a}</p>
          <p class="us"><i aria-hidden="true">&#10003;</i><b>Actually Sleeping</b>{b}</p>
        </div>"""
        for q, a, b in p["rows"]
    )
    return f"""{meter_section(p)}  <!-- ===== COMPARISON (matched to the search) ===== -->
  <section class="vs">
    <div class="wrap">
      <div class="sec-kicker">{p['vs_kicker']}</div>
      <h2 class="sec-title narrow">{p['vs_title']}</h2>
      <p class="sec-copy">{p['vs_copy']}</p>
      <div class="vs2" id="asVs">
        <div class="vs2-head" aria-hidden="true"><span>{them}</span><span>Actually <em>Sleeping</em></span></div>{rows}
      </div>
    </div>
  </section>
"""


def meter_section(p):
    kind = p.get("pain")
    if kind == "nurse":
        return NURSE_METER
    if kind == "ask":
        return ASK_SECTION
    if kind == "wake":
        return WAKE_METER
    if kind == "bassinet":
        return BASSINET_SECTION
    return ""


ASK_SECTION = """  <!-- ===== FIVE QUESTIONS (sleep consultant) ===== -->
  <section class="meter" id="asAskSec">
    <div class="wrap">
      <div class="sec-kicker">Before You Pay Any Sleep Consultant</div>
      <h2>Ask every sleep consultant these <em>five questions.</em> Here are our answers.</h2>
      <p class="meter-copy">If the answer to any of them is no, you're paying for advice, not for a baby who sleeps.</p>
      <ol class="ask" id="asAsk">
        <li><p class="ask-q">&ldquo;Do you guarantee my baby will sleep through the night?&rdquo;</p>
            <p class="ask-a"><i aria-hidden="true">&#10003;</i><b>Actually Sleeping</b>Yes. Sleeping through the night in 14 days, or you don't pay.</p></li>
        <li><p class="ask-q">&ldquo;Who do I talk to at 3 AM when it isn't working?&rdquo;</p>
            <p class="ask-a"><i aria-hidden="true">&#10003;</i><b>Actually Sleeping</b>Dr. Sam's team. Daily one-on-one coaching, with adjustments in real time.</p></li>
        <li><p class="ask-q">&ldquo;Is the plan built for my baby, or is it a template?&rdquo;</p>
            <p class="ask-a"><i aria-hidden="true">&#10003;</i><b>Actually Sleeping</b>Built for your baby from a full diagnostic: schedule, feeds, temperament and environment.</p></li>
        <li><p class="ask-q">&ldquo;How many babies have you actually gotten sleeping through?&rdquo;</p>
            <p class="ask-a"><i aria-hidden="true">&#10003;</i><b>Actually Sleeping</b>700+. And we only count a baby after 14+ nights straight, naps and all.</p></li>
        <li><p class="ask-q">&ldquo;Can I see proof from real families?&rdquo;</p>
            <p class="ask-a"><i aria-hidden="true">&#10003;</i><b>Actually Sleeping</b>130 video reviews on this page, plus reviews independently verified by Feefo.</p></li>
      </ol>
      <p class="meter-end">Five for five. That's why we can guarantee it.</p>
    </div>
  </section>
"""

BASSINET_SECTION = """  <!-- ===== SMART BASSINET: THE REAL PROBLEM + START YOUNG ===== -->
  <section class="meter" id="asStage">
    <div class="wrap">
      <div class="sec-kicker">The Truth About Smart Bassinets</div>
      <h2>About $2,000 for a bassinet that <em>can't teach your baby to sleep.</em></h2>
      <p class="meter-copy">SNOO, Cradlewise and every other smart bassinet do the same thing: rock and shush your baby back to sleep. That treats the symptom. Here's what parents find out after they buy one.</p>
      <ul class="meter-pains meter-pains-5">
        <li><strong>It might not even work</strong><span>Plenty of babies fight it, or sleep no better in it. It can rock. It can't make a baby sleep through the night.</span></li>
        <li><strong>You're still getting up</strong><span>It doesn't fix an overtired baby or a day schedule that's off. So the wake-ups keep coming, and so do you.</span></li>
        <li><strong>Your baby gets hooked on it</strong><span>Every time it rocks your baby back to sleep, your baby learns one thing: I need rocking to fall asleep.</span></li>
        <li><strong>It doesn't travel</strong><span>A hotel, daycare, a night at grandma's. No motion, no sleep.</span></li>
        <li><strong>The habit ends in tears</strong><span>By the time your baby outgrows it, they're older, stronger and used to being rocked. Now they can fight you on it.</span></li>
      </ul>
      <div class="meter-box stage-box">
        <div class="stage-lead">The fix is to start now, before there's a habit to break.</div>
        <div class="meter-q" id="asStageLabel">My baby</div>
        <div class="meter-opts" role="group" aria-labelledby="asStageLabel">
          <button type="button" class="meter-opt" data-stage="expecting" aria-pressed="true">Isn't born yet</button>
          <button type="button" class="meter-opt" data-stage="newborn" aria-pressed="false">Was just born</button>
          <button type="button" class="meter-opt" data-stage="older" aria-pressed="false">Is a few months old</button>
        </div>
        <div class="stage-panel" data-for="expecting">
          <div class="stage-big">Sleeping through the night by 8 to 10 weeks. Guaranteed.</div>
          <p class="stage-copy">Talk to Dr. Sam and her team before you spend $2,000 on a bassinet. You bring your baby home already knowing what to do, and you lay the right habits from day one. No cry-it-out battles. You don't pull night feeds. Your baby drops them on their own.</p>
        </div>
        <div class="stage-panel" data-for="newborn" hidden>
          <div class="stage-big">Sleeping through the night by 8 to 10 weeks. Guaranteed.</div>
          <p class="stage-copy">We start right away. You lay the right habits in the first weeks, so there's never a bad one to break. No cry-it-out battles. You don't pull night feeds. Your baby drops them on their own and starts sleeping through.</p>
        </div>
        <div class="stage-panel" data-for="older" hidden>
          <div class="stage-big">A few nights. Not another six months of waiting.</div>
          <p class="stage-copy">With or without a smart bassinet, your baby already has a habit, and every week you wait makes it harder to break. Dr. Sam and her team break it fast, with the least tears possible. 8&ndash;12 hours through the night within 14 days, or you don't pay.</p>
        </div>
      </div>
      <div class="sy">
        <div class="sy-title">Two more videos from Dr. Sam</div>
        <p class="sy-sub">Here's what each one covers, so you know what you'll get from watching.</p>
        <div class="sy-item">
          <div class="sy-vid"><wistia-player media-id="8gwdjiesur" aspect="0.5625" player-color="c9a24b"></wistia-player></div>
          <div class="sy-text">
            <h3>Why smart bassinets backfire, and what to buy instead</h3>
            <ul>
              <li>Why a bassinet that rocks your baby keeps them from ever learning to fall asleep on their own</li>
              <li>What really happens the night your baby moves to a crib</li>
              <li>The plain, inexpensive kind of bassinet Dr. Sam is getting for her own twins</li>
              <li>How babies who learn this skill drop their night feeds on their own</li>
            </ul>
          </div>
        </div>
        <div class="sy-item">
          <div class="sy-vid"><wistia-player media-id="uosxtvrhby" aspect="0.5625" player-color="c9a24b"></wistia-player></div>
          <div class="sy-text">
            <h3>Why starting at weeks old changes everything</h3>
            <ul>
              <li>Why sleep training is far less intense at four weeks than at five months</li>
              <li>What to get right during the day before your baby ever goes in the crib awake</li>
              <li>Why you don't have to pull night feeds when there's no habit yet</li>
              <li>What to do if your baby is already months old</li>
            </ul>
          </div>
        </div>
      </div>
      <p class="meter-end">Skip the gadget. Teach the skill from day one.</p>
      <p class="meter-note" style="margin-top:18px">List prices on the makers' sites, November 2026: SNOO Smart Sleeper $1,695, Cradlewise $1,999. SNOO&reg; is a registered trademark of Happiest Baby, Inc. Cradlewise&reg; is a trademark of Cradlewise, Inc. Actually Sleeping LLC is not affiliated with, sponsored by or endorsed by either company.</p>
    </div>
  </section>
"""

WAKE_METER = """  <!-- ===== WAKE-UP METER (sleep training) ===== -->
  <section class="meter" id="asMeter" data-meter="wake">
    <div class="wrap">
      <div class="sec-kicker">What Doing It Alone Is Costing You</div>
      <h2>Every night you try to fix this alone is <em>another night of this.</em></h2>
      <p class="meter-copy">Run your own numbers. How long has your baby been waking, and how many times a night?</p>
      <div class="meter-box">
        <div class="meter-q" id="asMeterMonthsLabel">Waking at night for</div>
        <div class="meter-opts" role="group" aria-labelledby="asMeterMonthsLabel">
          <button type="button" class="meter-opt" data-months="1" aria-pressed="false">1 month</button>
          <button type="button" class="meter-opt" data-months="3" aria-pressed="false">3 months</button>
          <button type="button" class="meter-opt" data-months="6" aria-pressed="true">6 months</button>
          <button type="button" class="meter-opt" data-months="12" aria-pressed="false">A year</button>
        </div>
        <div class="meter-q" id="asMeterWakesLabel">Wake-ups a night</div>
        <div class="meter-opts" role="group" aria-labelledby="asMeterWakesLabel">
          <button type="button" class="meter-opt" data-wakes="2" aria-pressed="false">2</button>
          <button type="button" class="meter-opt" data-wakes="3" aria-pressed="true">3</button>
          <button type="button" class="meter-opt" data-wakes="5" aria-pressed="false">5 or more</button>
        </div>
        <div class="meter-total" id="asMeterTotal" aria-live="polite">540</div>
        <div class="meter-sub">times you've gotten out of bed so far. <span id="asMeterNights">90</span> more this month if nothing changes.</div>
        <p class="meter-note">Simple math: wake-ups a night &times; 30 nights a month.</p>
      </div>
      <ul class="meter-pains">
        <li><strong>The method isn't the problem</strong><span>Books, courses and the internet all say something different. Doing it alone, exhausted, at 3 AM is where it falls apart.</span></li>
        <li><strong>One hard night and you start over</strong><span>With nobody to tell you what to do in the moment, you give in. Then the next attempt is harder.</span></li>
        <li><strong>Nobody adjusts the plan</strong><span>A book can't see what happened in your house last night. A team can, and changes the plan the next morning.</span></li>
      </ul>
      <p class="meter-end">Or have a team run it with you. Sleeping through the night in 14 days, or you don't pay.</p>
    </div>
  </section>
"""

NURSE_METER = """  <!-- ===== NIGHT NURSE COST METER ===== -->
  <section class="meter" id="asMeter" data-meter="nurse">
    <div class="wrap">
      <div class="sec-kicker">The Real Cost of a Night Nurse</div>
      <h2>A night nurse is a bill <em>every single night.</em> And your baby still wakes up.</h2>
      <p class="meter-copy">Run your own numbers. Pick how many nights a week you'd need her, and for how long.</p>
      <div class="meter-box">
        <div class="meter-q" id="asMeterNightsLabel">Nights a week</div>
        <div class="meter-opts" role="group" aria-labelledby="asMeterNightsLabel">
          <button type="button" class="meter-opt" data-nights="3" aria-pressed="false">3 nights</button>
          <button type="button" class="meter-opt" data-nights="5" aria-pressed="false">5 nights</button>
          <button type="button" class="meter-opt" data-nights="7" aria-pressed="true">Every night</button>
        </div>
        <div class="meter-q" id="asMeterWeeksLabel">For how long</div>
        <div class="meter-opts" role="group" aria-labelledby="asMeterWeeksLabel">
          <button type="button" class="meter-opt" data-weeks="13" aria-pressed="false">3 months</button>
          <button type="button" class="meter-opt" data-weeks="26" aria-pressed="false">6 months</button>
          <button type="button" class="meter-opt" data-weeks="52" aria-pressed="true">1 year</button>
        </div>
        <div class="meter-total" id="asMeterTotal" aria-live="polite">$145,600</div>
        <div class="meter-sub"><span id="asMeterNights">364</span> nights with someone else awake in your house</div>
        <p class="meter-note">Based on $40 an hour for a 10-hour night, the median hourly night nurse rate listed on Bornbir (July 2026). Rates in major cities run higher.</p>
      </div>
      <ul class="meter-pains">
        <li><strong>A stranger in your home</strong><span>Every night she's booked, someone else is in your house, in your routine and in your space.</span></li>
        <li><strong>Your marriage on hold</strong><span>No privacy and no evenings that are just the two of you, for as long as she's there.</span></li>
        <li><strong>Nothing actually changes</strong><span>She handles the wake-ups. She doesn't end them. The day she leaves, you're back where you started.</span></li>
      </ul>
      <p class="meter-end">Or fix the sleep itself, once. Sleeping through the night in 14 days, or you don't pay.</p>
    </div>
  </section>
"""


def build(slug, p):
    h = BASE
    plain = p.get("plain")
    hook = p.get("hook") and not plain  # plain pages keep the homepage layout: no hook video up top
    # 1. Drop structured data meant for the indexed homepage.
    h, n = re.subn(r'<script type="application/ld\+json">.*?</script>\s*', "", h, flags=re.S)
    # 2. Remove nav links that leave the page.
    h, n = re.subn(r'\s*<nav class="navlinks">.*?</nav>', "", h, count=1, flags=re.S)
    assert n == 1, "navlinks"
    # 3. Hero copy matched to the search.
    if not p.get("plain"):
        h = sub_once(h, '<div class="eyebrow">For Parents Who Can\'t Afford Bad Sleep</div>',
                     f'<div class="eyebrow">{p["eyebrow"]}</div>', "eyebrow")
        h, n = re.subn(r"<h1>.*?</h1>", lambda m: f"<h1>{p['h1']}</h1>", h, count=1, flags=re.S)
        assert n == 1, "h1"
        h, n = re.subn(r'<p class="lede">.*?</p>', lambda m: f'<p class="lede">\n        {p["lede"]}\n      </p>', h, count=1, flags=re.S)
        assert n == 1, "lede"
    # 3b. Hook video autoplays at the top; the full training moves further down the page.
    if hook:
        m = re.search(r'      <!-- ===== VSL ===== -->\n(      <div class="vsl-zone" id="asVslBlock">.*?\n      </div>\n)(?=      <div class="cta-row">)', h, flags=re.S)
        assert m, "vsl block"
        vsl = m.group(1)
        h = h[:m.start()] + h[m.end():]
        hook = ('<div class="hook-vid"><wistia-player id="asHookPlayer" media-id="%s" aspect="0.5625" player-color="c9a24b" autoplay muted></wistia-player>'
                '<button type="button" class="hook-sound" id="asHookSound">&#128266; Tap for sound</button></div>\n'
                '      <script src="https://fast.wistia.com/player.js" async></script>\n'
                '      <script>(function(){var b=document.getElementById("asHookSound"),p=document.getElementById("asHookPlayer");if(!b||!p)return;'
                'b.addEventListener("click",function(){try{p.muted=false;p.currentTime=0;var r=p.play&&p.play();if(r&&r.catch)r.catch(function(){});}catch(e){}b.hidden=true;});})();</script>\n      ') % p["hook"]
        h = sub_once(h, '<p class="lede">', hook + '<p class="lede">', "hook")
        late = ('  <!-- ===== FULL TRAINING (moved down) ===== -->\n  <section class="meter vsl-late">\n    <div class="wrap">\n'
                '      <h2>Now watch the full training</h2>\n'
                '      <p class="meter-copy">Dr. Sam walks through exactly how we get babies sleeping through the night.</p>\n'
                + vsl.replace('Step 1 &mdash; Watch Sam\'s Training', 'Sam\'s Free Training') + '    </div>\n  </section>\n')
    # 4. Comparison section right after the hero.
    if not p.get("plain"):
        h = sub_once(h, "  <!-- ===== WHO IT'S FOR ===== -->", vs_section(p) + "  <!-- ===== WHO IT'S FOR ===== -->", "vs")
    if hook:
        h = sub_once(h, "  <!-- ===== WHO IT'S FOR ===== -->", late + "  <!-- ===== WHO IT'S FOR ===== -->", "late vsl")
    if hook:
        # Social proof up top: counter + Feefo badge + Feefo carousel right under the hero, reviews right after the pain section.
        def cut(h, start, end):
            a = h.index(start); z = h.index(end)
            return h[:a] + h[z:], h[a:z]
        h, counter = cut(h, "  <!-- ===== COUNTER + FEEFO BADGE ===== -->", "  <!-- ===== WHY IT WORKS ===== -->")
        h, reviews = cut(h, "  <!-- ===== REVIEWS ===== -->", "  <!-- ===== WORRIES ===== -->")
        counter = sub_once(counter, '      </div>\n    </div>\n  </div>\n',
                           '      </div>\n      <div class="feefo-top"><feefo-service-carousel></feefo-service-carousel></div>\n    </div>\n  </div>\n', "feefo carousel")
        mk = p.get("hook_marker", "  <!-- ===== SMART BASSINET")
        h = sub_once(h, mk, counter + mk, "counter up")
        h = sub_once(h, "  <!-- ===== COMPARISON", reviews + "  <!-- ===== COMPARISON", "reviews up")
        h = sub_once(h, '<p class="lede">', '<div class="hook-proof"><span class="hp-stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span> 5/5 on Feefo <i>&middot;</i> 130 video reviews <i>&middot;</i> 700+ babies sleeping</div>\n      <p class="lede">', "hook proof")
    if hook:
        # The training video is no longer at the top: the watch-first gate must scroll to it.
        old = "window.scrollTo({top:0,behavior:'smooth'});"
        assert h.count(old) == 2, "gate scroll"
        h = h.replace(old, "(function(){var b=document.getElementById('asVslBlock');if(b){var y=b.getBoundingClientRect().top+window.pageYOffset-70;window.scrollTo({top:y,behavior:'smooth'});}})();")
    if p.get("sy") and not plain:
        h = sub_once(h, '      <p class="meter-end">', p["sy"] + '      <p class="meter-end">', "sy block")
    if p.get("nogate"):
        h = sub_once(h, "  if(!overlay)return;\n  function openModal(url){", "  if(!overlay||true)return; /* gate off on this page (test) */\n  function openModal(url){", "nogate")
    # 5. 'Why it works' headline.
    if not p.get("plain"):
        h = sub_once(h, '<h2 class="sec-title">Not a course. Not an app. A world-class team on your baby.</h2>',
                     f'<h2 class="sec-title">{p["why_title"]}</h2>', "why")
    if plain and p.get("note"):
        # One short section tied to what they searched, right under the homepage hero. Headline and training stay as the homepage has them.
        n = p["note"]
        vid = ""
        if n.get("vid"):
            vid = ('      <div class="hook-vid"><wistia-player media-id="%s" aspect="0.5625" player-color="c9a24b"></wistia-player></div>\n'
                   '      <script src="https://fast.wistia.com/player.js" async></script>\n') % n["vid"]
        note = ('  <!-- ===== SEARCH NOTE ===== -->\n  <section class="meter">\n    <div class="wrap">\n'
                '      <div class="sec-kicker">%s</div>\n      <h2>%s</h2>\n      <p class="meter-copy">%s</p>\n%s    </div>\n  </section>\n') % (n["kicker"], n["title"], n["copy"], vid)
        h = sub_once(h, "  <!-- ===== WHO IT'S FOR ===== -->", note + "  <!-- ===== WHO IT'S FOR ===== -->", "note")
    if p.get("autoplay"):
        # Training starts by itself when the page opens (muted if the browser blocks sound; Wistia shows a tap-for-sound button).
        h = sub_once(h, "&playerColor=c9a24b&autoPlay=true\"", "&playerColor=c9a24b&autoPlay=true&silentAutoPlay=allow\"", "autoplay src")
        h = sub_once(h, "      try{f.focus();}catch(e){}\n    });\n", "      try{f.focus();}catch(e){}\n    });\n    setTimeout(function(){try{poster.click();}catch(e){}},300);\n", "autoplay start")
        h = sub_once(h, "Tap to watch with Dr. Sam &middot; sound on", "Starting&hellip; tap for sound", "autoplay note")
    if p.get("scrollplay"):
        h = sub_once(h, "<!-- ===== FEEFO WIDGET SCRIPT ===== -->", SCROLLPLAY + "<!-- ===== FEEFO WIDGET SCRIPT ===== -->", "scrollplay")
    # 6. Survey links carry this page's source.
    h = h.replace(SURVEY + "#page_source=homepage", SURVEY + "#page_source=" + p["source"])
    assert "page_source=homepage" not in h
    # 7. Extra CSS at the end of the page's stylesheet.
    h = sub_once(h, "</style>", EXTRA_CSS + "</style>", "css")
    page = HEAD.format(title=p["title"], desc=p["desc"], tags="@@TAGS@@").replace("@@TAGS@@", META_TAGS if p.get("net") == "meta" else GOOGLE_TAGS) + h + FOOT_SCRIPT % {"source": p["source"]}
    d = OUT / slug
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page)
    print(f"built {slug}/index.html  {len(page):,} bytes")


if __name__ == "__main__":
    # Meta ads copies: same page, own URL, own source tag, Meta pixel instead of the Google Ads tag.
    # Night nurse split-test page (B): same page with the bassinet-page structure. The original stays untouched.
    # nogate: test from Nov 30: survey buttons on B go straight to the survey (no "did you watch the training?" pop-up).
    # Dec 1 (Kale): every Google page goes back to the homepage layout; one short note section per search theme.
    PAGES["night-nurse"].update(plain=True, autoplay=True, scrollplay=True, note=NOTE_NURSE)
    PAGES["smart-bassinet"].update(plain=True, autoplay=True, scrollplay=True, note=NOTE_BASSINET)
    META_KEEP = dict(plain=False, autoplay=False, scrollplay=False, note=None)  # Meta copies are not ours to change
    PAGES["night-nurse-b"] = dict(PAGES["night-nurse"], source="g-nightnurse-b", hook="eiexdabosj",
                                  hook_marker="  <!-- ===== NIGHT NURSE COST METER", sy=NURSE_SY)
    PAGES["m/night-nurse"] = dict(PAGES["night-nurse-b"], source="fb-nightnurse", net="meta", **META_KEEP)
    PAGES["m/smart-bassinet"] = dict(PAGES["smart-bassinet"], source="fb-bassinet", net="meta", **META_KEEP)
    for slug, p in PAGES.items():
        build(slug, p)
    # Survey buttons open the embedded survey on our own domain (see embed_patch.py)
    import subprocess
    subprocess.run([sys.executable, str(HERE / "embed_patch.py"), str(OUT)], check=True)
