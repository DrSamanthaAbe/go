/* Actually Sleeping: 700+ -> 900+, add new reviews, swap VSL.
   Works on the page's custom HTML code string. Used in Node (tests) and in the browser. */
(function (root) {
  var CARDS = [
    {n:"Manuela A. &amp; Pippa", tag:"4-6", id:"ml45q7rlkw", badge:"&#127769; Night 1",
     meta:"Pippa &middot; 6 months &mdash; waking 5-6 times a night to feed, rock or replace the pacifier; paying for a night nurse",
     sum:"Manuela and Alejandro were hesitant because they didn't want Pippa to suffer. She fell asleep on her own the very first night.",
     q:"\"Pippa fell asleep on her own since the very first night. There was no suffering ever. The most she cried was the first night, which was 10 minutes. <strong>We're no longer paying for a night nurse, we have our home back. It's the best money we have spent.</strong>\"",
     rec:"\"Yes! Already have. It truly works.\""},
    {n:"Kayla &amp; Alex A. &mdash; Abigail &amp; Charlotte", tag:"12plus,multiples", id:"061lafmy3n", badge:"&#128118;&#128118; Twins",
     meta:"Twin girls &middot; 16 months &mdash; started at 14 months; in their parents' bed by 1 AM every night with a bottle or nursing, and baby number three on the way",
     sum:"Kayla and Alex had tried everything, even buying a larger bed. They chose Actually Sleeping because of the guarantee.",
     q:"\"Either we win and the babies sleep, or we win and we get our money back. Night two, they were sleeping. <strong>Now our babies sleep 11 and a half, 12 hours a night and get two to two and a half hour naps. And we like each other again.</strong>\"",
     rec:"\"100 times over, yes. It's worth every penny! With twins and a newborn... no way. It was hard at first mentally, but so worth it.\""},
    {n:"Phoebe B. &amp; William", tag:"newborn", id:"u1djg76t0g", badge:"&#127769; Night 1",
     meta:"William &middot; 8 weeks &mdash; started at 5 weeks; up every 30 minutes to an hour, would only sleep on mom or dad",
     sum:"Phoebe and her husband were running on about one hour of broken sleep a night when they started.",
     q:"\"We were running on maybe one hour of broken sleep each night. We decided to sleep train William at five weeks and it has been the best decision we have ever made. <strong>He goes down at eight, wakes up at seven with one night feed, which we're not pulling because he's only eight weeks old.</strong>\"",
     rec:"\"I would recommend Actually Sleeping to all of my postpartum friends.\""},
    {n:"Kera R. &amp; Bryson", tag:"7-9", id:"0447n9j85z", badge:"&#127769; Night 1",
     meta:"Bryson &middot; 8 months &mdash; never slept alone, up 10-15 times a night to breastfeed",
     q:"\"On average we were up 10 to 15 times a night for the last couple of months, and him and I were both pretty much walking zombies. <strong>Now this boy has hit nine nights of sleeping through the night. I can't even fathom how much sleep I have gotten.</strong>\"",
     rec:"\"Yes! Training my baby to finally sleep alone and not wake up constantly to eat has been life changing.\""},
    {n:"Kelly C. &amp; Lettie", tag:"12plus", id:"g27ydw4q9s", badge:"&#127769; 2 Nights",
     meta:"Lettie &middot; 13 months &mdash; had never slept through the night, up 2-6 times a night and nursed back to sleep, contact naps only",
     q:"\"She had never slept through the night, not even close. In two nights, Lettie was sleeping through the night, which absolutely blew our minds. <strong>Now she lays down, turns completely over and goes right to sleep silently. I've never even written a review, so the fact that I'm doing a video review right now is pretty crazy to me.</strong>\"",
     rec:"\"Yes, because I believe Sam can get any baby to learn how to sleep.\""},
    {n:"Makaela &amp; Josh K. &mdash; Lila", tag:"newborn", id:"48s7cqeqkq", badge:"&#127769; Night 1",
     meta:"Lila &middot; 3 months &mdash; started at 10 weeks; waking twice a night, parents doing shifts and completely exhausted",
     q:"\"Once we joined Actually Sleeping, our baby was sleeping through the night in one night. Our mind was honestly blown. <strong>We were skeptical at first, but we took everything Samantha said to heart and it worked like a charm.</strong>\"",
     rec:"\"100 percent. I think every family should use Actually Sleeping! It has transformed our lives.\""},
    {n:"Nicole S. &amp; Lucas", tag:"10-12", id:"9ersuezzmt", badge:"&#127769; Night 2",
     meta:"Lucas &middot; 10 months &mdash; started at 7 months; waking 3-4 times a night to be fed",
     q:"\"Our son slept 10 hours on night two. We had to wake up from our alarms, which we hadn't done since he was born. <strong>He was waking up three to four times a night before we did this, and now he goes to sleep for 10 hours every night consistently.</strong>\"",
     rec:"\"Yes! It has helped us so much with sticking to a consistent routine and knowing that when he goes to bed he will sleep through the night.\""},
    {n:"Tori J. &amp; Sutton", tag:"7-9", id:"r8atq9ox0u", badge:"&#127769; 2 Nights",
     meta:"Sutton &middot; 8 months &mdash; started at 6 months; co-sleeping since birth, contact naps only",
     q:"\"I ended up co-sleeping because that's what got us to sleep, and we did only contact naps. <strong>We got Sutton to sleep through the night in her crib by herself after two nights, and she's been sleeping 12 hours a night in her crib on her own ever since.</strong>\"",
     rec:"\"Yes, because it is a method that works and works quickly! Also, you get so much support, encouragement, and advice.\""},
    {n:"Dani S. &amp; Scottie", tag:"newborn", id:"uwubxasehc", badge:"&#127769; 2 Nights",
     meta:"Scottie &middot; 11 weeks &mdash; started at 8 weeks; waking every 2-3 hours, mom handling nights alone on maternity leave",
     q:"\"We tried several different methods from online courses and books and they just weren't working. This fully customized program helped us get her to sleep through the night after the second night. <strong>Over the last three weeks she now sleeps 12 hours straight. I have my life back.</strong>\"",
     rec:"\"10000%. I already have recommended it. It's so nice being coached through different scenarios that come up and being able to ask questions whenever I need to.\""},
    {n:"Megan J. &amp; Banx", tag:"12plus", id:"cyxjko9y3x", badge:"&#127769; Night 2",
     meta:"Banx &middot; 17 months &mdash; nursing was the only way he would fall asleep; baby number two on the way",
     q:"\"My boob was the only sleep prop, and I just couldn't keep doing it. I was expecting because of his age for things to take a little bit longer, but he just picked it up really quick. <strong>He sleeps really well throughout the night and puts himself to sleep. I truly believe that it is the least crying method there is.</strong>\"",
     rec:"\"Yes, very personalized and works fast.\""},
    {n:"Jessica L. &amp; Hudson", tag:"4-6", id:"9m5f1zv2sq", badge:"&#127769; 2 Nights",
     meta:"Hudson &middot; 6 months &mdash; waking 6-7 times a night, fed and rocked back to sleep every time; working mom heading back to work",
     q:"\"My baby was sleeping through the night after 2 nights! After 2 weeks he was sleeping without a peep from 7:30 PM to 7 AM. <strong>I no longer wait on bated breath for the next cry because I know my baby has the skill to sleep through the night. It's liberating.</strong>\"",
     rec:"\"Yes, I would absolutely recommend this program to a friend. In fact, my biggest regret is that I didn't do it a month sooner.\""},
    {n:"Kristy W. &amp; Cillian", tag:"4-6", id:"hlbg8tkpgq", badge:"&#127769; 3 Days",
     meta:"Cillian &middot; 4 months &mdash; started at 3&frac12; months; rocked to sleep in arms and transferred to the crib, tried other courses first",
     q:"\"We had tried a couple other ones and they didn't quite click for our little guy. <strong>Within three days, he went from us having to transfer him to his crib to being put down wide awake, falling asleep by himself and staying asleep through the night.</strong>\"",
     rec:"\"Absolutely! We are 100% sold on Actually Sleeping. Not only does it provide a sleep trained baby, but it educates you along the way so you know what to do long term!\""},
    {n:"Nikisha &amp; Thomas F. &mdash; Om", tag:"7-9", id:"mu5y9bojbo", badge:"&#127769; Night 3",
     meta:"Om &middot; 7 months &mdash; started at 6 months; waking every hour to hour and a half crying for the pacifier",
     q:"\"We reached our complete breaking point and we were ready to try anything. <strong>We ditched the pacifier the first night and he was sleeping through the night by night three. We were completely blown away.</strong>\"",
     rec:"\"Yes!! I think that the skill to fall asleep himself has set Om up for success through all the developmental sleep regressions that we are about to see!\""},
    {n:"Megan T. &amp; Adalynn", tag:"12plus", id:"vewyq13d6y", badge:"&#127769; Night 2",
     meta:"Adalynn &middot; 18 months &mdash; would only sleep on mom or in her parents' bed, waking to party for 2-4 hours at 2 AM",
     q:"\"She would sleep only on me, in our bed, and even at that, she still would wake up and party for two, three, four hours at two o'clock in the morning. <strong>One night of tears and we slept through the night the next night. It was amazing.</strong>\"",
     rec:"\"Yes!!! Because it actually works!!\""},
    {n:"Mariiah R. &amp; Rowen", tag:"12plus", id:"l3gclwe45m", badge:"&#127769; Night 1",
     meta:"Rowen &middot; 15 months &mdash; mom and dad were the only ones who could put her to sleep",
     q:"\"I remember watching the videos and feeling like it's a little too good to be true. <strong>Here we are, and my daughter will literally ask to go into her crib to go to bed. She doesn't cry. She puts herself to sleep in about five minutes. Now grandmas can do it, babysitters can do it.</strong>\"",
     rec:"\"Yes! The results are more than we hoped for.\""},
    {n:"Jessalyn R. &amp; Bohdi", tag:"4-6", id:"x2x8rxrzo8", badge:"&#127769; Under a Week",
     meta:"Bohdi &middot; 6 months &mdash; sleeping in his parents' room and waking every couple of hours; military family with an older son",
     q:"\"My husband's in the military, so sometimes I'm fully alone for days, weeks, sometimes months at a time. I really needed the sleep. <strong>It only took a couple of days to go from waking up every couple of hours to sleeping 10, 11, 12 hours a night on his own in his own crib.</strong>\"",
     rec:"\"I think it's 100% worth it. I would do it all over again if I had to.\""},
    {n:"Pamela G. &amp; Nayeli", tag:"12plus", id:"216unp0hp4", badge:"&#127769; 2&ndash;3 Days",
     meta:"Nayeli &middot; 22 months &mdash; no one in the house was getting rest; had tried ChatGPT and everyone's opinions",
     q:"\"It has been the best investment. Even my husband was shocked at how amazing and fast the results were. <strong>She's happily going to bed. No more tantrums, no more scared to go to bed.</strong>\"",
     rec:"\"Yes! I love having someone, and not a robot, walking me through it and comforting me! I love how FAST we got results. It was unbelievable and definitely worth the investment!\""},
    {n:"Kelly L. &amp; Lishai", tag:"10-12", id:"59xlh97v6r", badge:"&#127769; Night 1",
     meta:"Lishai &middot; 1 year &mdash; started at 11 months; had to be held, rocked and bounced to sleep for 20-30 minutes",
     q:"\"I was super worried that our son was going to be the exception to the rule. To my surprise and my relief, he only needed one check-in the very first night. <strong>We've been on it for a month now and he has slept every single night, all night, and he goes to sleep all by himself.</strong>\"",
     rec:"\"Yes - parenthood requires 100% energy, and it's hard to give your best without necessary sleep. Actually Sleeping helps achieve that!\""},
    {n:"Lexie K. &amp; James", tag:"7-9", id:"x3z0k2q9zw", badge:"&#127769; 2 Nights",
     meta:"James &middot; 8 months &mdash; started at 4 months; waking three times a night for a bottle as mom went back to work",
     q:"\"James was sleeping through the night within two nights. This whole program was very minimal crying the entire time. <strong>He sleeps for 11 and a half hours at night, and by fixing his sleep, his naps have become so much better.</strong>\"",
     rec:"\"YES! Because it works.\""},
    {n:"Kaylee I. &amp; Cooper", tag:"7-9", id:"gg8f4t42hg", badge:"&#127769; Night 2",
     meta:"Cooper &middot; 8 months &mdash; not sleeping through the night or for naps; family at their breaking point",
     q:"\"We were kind of at our breaking point with him not sleeping through the night or sleeping for naps. <strong>Cooper has been sleeping through the night ever since night two of joining this program. We are a new family.</strong>\"",
     rec:"\"Yes! This worked so quickly and we got our night time sleep back!\""},
    {n:"Maddie S. &amp; Quincey", tag:"7-9", id:"26om1vsqtj", badge:"&#127769; 5 Nights",
     meta:"Quincey &middot; 7 months &mdash; started at 5&frac12; months; waking 3-4 times a night, dependent on a bottle and co-sleeping",
     q:"\"She started sleeping through the night by night five, which I think is insane. She was completely dependent on co-sleeping and her bottle, and I was waking up three to four times a night feeding her back to sleep. <strong>Now I sleep through the night and she sleeps through the night.</strong>\"",
     rec:"\"Yes! I know each baby is different, but that's why this program is so customizable, so I would absolutely recommend it to anyone!\""},
    {n:"Rachel &amp; Leni", tag:"newborn", id:"60knuc5dqs", badge:"&#127769; 1 Week",
     meta:"Leni &middot; 3 months &mdash; started at 2 months; mom was back at work after maternity leave and desperately tired",
     q:"\"Within a week I was getting my then two-month-old to sleep through the night. <strong>She's napping. She's sleeping through the night. She's not wanting to get up every hour to eat like she was when she was a newborn.</strong>\"",
     rec:"\"Absolutely. Sam actually coaches you and actually cares. I feel like most people just write off sleep once becoming a parent. Sam goes against the grain and proves that that is not true.\""},
    {n:"Nechama D. &amp; Yossi", tag:"10-12", id:"qppyses559", orient:"landscape", badge:"&#127769; A Few Nights",
     meta:"Yossi &middot; 1 year &mdash; multiple night wakings, two working parents, mom pumping through the night",
     q:"\"We both are working, and with multiple wakings throughout the night and me pumping through the night as well, it was really difficult. <strong>Within a few nights, he was able to sleep a full night, and we got the coaching we needed for when we were traveling.</strong>\"",
     rec:"\"100%. It was able to save us, and we were coached and helped the whole time.\""},
    {n:"Rebekah L. &amp; Carson", tag:"7-9", id:"doqlskxjhp", badge:"&#127769; Under a Week",
     meta:"Carson &middot; 8 months &mdash; started at 7 months; not sleeping through the night in the crib, contact naps only",
     q:"\"I was able to get my little one sleeping through the night in just a couple of days. First night is the hardest. After that she caught on really quick. <strong>I'm able to have my bed back, and I'm able to have nap time to myself.</strong>\"",
     rec:"\"Yes! To understand the underlying issues behind sleep pressure and to learn the tips and tricks to alter daily routines.\""},
    {n:"Fiorela H. &amp; Alexander", tag:"7-9", id:"iafgomq04h", badge:"&#127769; 1 Month",
     meta:"Alexander &middot; 7 months &mdash; first-time parents; fed and rocked to sleep, waking multiple times, no predictability in the day",
     q:"\"We were completely exhausted. We had no predictability in our day, no schedule, no routine. <strong>He was sleeping through the night within a month of being dedicated to the program, and speaking to Sam and the team daily really set us up for success.</strong>\"",
     rec:"\"Absolutely! Actually Sleeping gave us so much more than a baby who sleeps through the night. It gave us confidence, structure, and a real understanding of our son's needs.\""},
    {n:"Laura A. &amp; Hayden", tag:"12plus", id:"xvbsiavdyl", badge:"&#127769; 1 Month",
     meta:"Hayden &middot; 19 months &mdash; needed a sleep schedule that worked for him; a self-described stubborn kid",
     q:"\"Out of all of the other sleep programs, this one got this guy sleeping in about a month, which is way better than what we thought it was going to take. <strong>Now we're sleeping again, and life's getting better.</strong>\"",
     rec:"\"Yes! Because this program is super interactive with techniques that work and a tailor fit process that takes your specific kid into account.\""},
    {n:"Lucy Z. &amp; Aria", tag:"7-9", id:null, badge:"&#127769; Night 2",
     meta:"Aria &middot; 7&frac12; months &mdash; waking every 2-3 hours, fed to sleep and relying on the pacifier",
     q:"\"I was initially skeptical of sleep training programs in general, but <strong>I am amazed at how fast Aria learned to self soothe and sleep through the night.</strong> The first couple nights are the hardest but we felt very supported throughout this entire process!\"",
     rec:"\"Absolutely! Sam was so wonderful and understanding!\""},
    {n:"Asha D. &amp; Miguel", tag:"7-9", id:null, badge:"&#127769; Night 1",
     meta:"Miguel &middot; 7 months &mdash; up 5+ times a night; free methods hadn't worked",
     q:"\"You guys were my last hope. <strong>After 1 night, he slept through the night with basically no wake ups.</strong> I feel human again lol.\"",
     rec:"\"Yes! The program works, plain and simple.\""}
  ];

  var AGES = ['newborn', '4-6', '7-9', '10-12', '12plus'];

  function card(c, p, foam) {
    var s = '        <article class="' + p + 'rvid" data-tags="' + c.tag + '">\n';
    if (c.id) {
      s += '          <div class="' + p + 'rvid-video"' + (c.orient ? ' data-orient="' + c.orient + '"' : '') +
        ' data-src="https://fast.wistia.net/embed/iframe/' + c.id + '?seo=true&videoFoam=' + foam + '&autoPlay=true">\n' +
        '            <div class="' + p + 'rvid-poster" data-mediaid="' + c.id + '" style="background-image:url(\'https://fast.wistia.com/embed/medias/' + c.id + '/swatch\')"></div>\n' +
        '            <div class="' + p + 'rvid-play"></div>\n' +
        '          </div>\n';
    }
    s += '          <div class="' + p + 'body"><div class="' + p + 'top"><h3 class="' + p + 'name">' + c.n + '</h3><span class="' + p + 'badge">' + c.badge + '</span></div>\n' +
      '            <p class="' + p + 'meta">' + c.meta + '</p>\n' +
      (c.sum ? '            <p class="' + p + 'summary">' + c.sum + '</p>\n' : '') +
      '            <p class="' + p + 'quote">' + c.q + '</p>\n' +
      '            <p class="' + p + 'rec-label">Would you recommend Actually Sleeping?</p>\n' +
      '            <p class="' + p + 'rec"><strong>' + c.rec + '</strong></p></div>\n' +
      '        </article>\n';
    return s;
  }

  function plainName(n) { return n.replace(/&amp;/g, '&').replace(/&mdash;/g, '-').replace(/[^A-Za-z& -]/g, '').toLowerCase(); }

  function patch(code, opt) {
    opt = opt || {};
    var rep = { notes: [] };
    var out = code;

    // ---------- 1. 700+ / 600+ -> 900+ ----------
    rep.plus = (out.match(/\b[67]00\+/g) || []).length;
    out = out.replace(/\b[67]00\+/g, '900+');
    rep.counterSpan = 0;
    out = out.replace(/(id="asCounterNum">)\s*[67]00\s*(<)/g, function (m, a, b) { rep.counterSpan++; return a + '900' + b; });
    rep.counterTarget = 0;
    out = out.replace(/(\btarget\s*=\s*)[67]00\b/g, function (m, a) { rep.counterTarget++; return a + '900'; });
    rep.counterComment = 0;
    out = out.replace(/(Animated counter to )[67]00/g, function (m, a) { rep.counterComment++; return a + '900'; });

    // ---------- 2. new review cards ----------
    var railAt = out.indexOf('id="reviewRail"');
    rep.rail = railAt > -1;
    if (rep.rail) {
      var p = /<article class="as-rvid"/.test(out) ? 'as-' : '';
      var reArt = new RegExp('<article class="' + p + 'rvid" data-tags="([^"]*)">[\\s\\S]*?</article>\\n?', 'g');
      // the rail ends where the first non-age-tagged article (or the end of articles) begins
      var arts = [], m;
      reArt.lastIndex = railAt;
      while ((m = reArt.exec(out))) {
        var tags = m[1].split(',');
        var isAge = AGES.some(function (a) { return tags.indexOf(a) > -1; });
        if (!isAge) break;
        if (arts.length && m.index - (arts[arts.length - 1].end) > 400) break; // left the rail
        arts.push({ start: m.index, end: m.index + m[0].length, tags: tags, html: m[0] });
      }
      rep.before = arts.length;
      var lastTop = -1;
      arts.forEach(function (a, i) { if (a.tags.indexOf('top') > -1) lastTop = i; });
      rep.top = arts.filter(function (a) { return a.tags.indexOf('top') > -1; }).length;
      var foamT = (out.match(/videoFoam=true/g) || []).length, foamF = (out.match(/videoFoam=false/g) || []).length;
      var foam = foamT >= foamF ? 'true' : 'false';
      var railText = out.slice(arts[0].start, arts[arts.length - 1].end);
      var railNames = (railText.match(new RegExp('class="' + p + 'name">([^<]*)<', 'g')) || []).map(function (x) { return plainName(x.replace(/^[^>]*>/, '').replace(/<$/, '')); });
      var add = '', added = [], skipped = [];
      CARDS.forEach(function (c) {
        var babies = plainName(c.n);
        var dup = (c.id && out.indexOf(c.id) > -1) || railNames.indexOf(babies) > -1;
        if (dup) { skipped.push(c.n); return; }
        add += card(c, p, foam); added.push(c);
      });
      rep.added = added.length; rep.skipped = skipped;
      var insAt = arts[lastTop].end;
      // keep the indentation of the following article intact
      var lead = out.slice(insAt).match(/^[ \t]*/)[0];
      out = out.slice(0, insAt) + lead + add.replace(/^ {8}/, '') .replace(/\n$/, '\n') + out.slice(insAt);
      // recount
      var counts = { all: arts.length + added.length };
      AGES.forEach(function (a) {
        counts[a] = arts.filter(function (x) { return x.tags.indexOf(a) > -1; }).length +
          added.filter(function (c) { return c.tag.split(',').indexOf(a) > -1; }).length;
      });
      rep.counts = counts;
      rep.tabs = 0;
      out = out.replace(new RegExp('(data-filter="(all|newborn|4-6|7-9|10-12|12plus)">[^<]*<span class="' + p + 'tab-count">)\\d+(</span>)', 'g'),
        function (m0, a, key, b) { rep.tabs++; return a + counts[key] + b; });
      var oldN = rep.before, newN = counts.all;
      rep.textCounts = 0;
      [new RegExp('(<b>)' + oldN + '(</b>\\s*five-star)', 'g'),
       new RegExp('(Swipe through )' + oldN + '( real)', 'g'),
       new RegExp('(>)' + oldN + '( video reviews)', 'g'),
       new RegExp('(\\b)' + oldN + '( five-star)', 'g'),
       new RegExp('(\\b)' + oldN + '( client video reviews)', 'g'),
       new RegExp('(All )' + oldN + '( reviews)', 'g')
      ].forEach(function (re) { out = out.replace(re, function (m0, a, b) { rep.textCounts++; return a + newN + b; }); });
    }

    // ---------- 3. VSL swap ----------
    rep.vsl = 0;
    if (opt.vslOld && opt.vslNew) {
      (Array.isArray(opt.vslOld) ? opt.vslOld : [opt.vslOld]).forEach(function (o) {
        var n = out.split(o).length - 1; rep.vsl += n; if (n) out = out.split(o).join(opt.vslNew);
      });
    }

    // ---------- leftovers to eyeball ----------
    var body = out.replace(/<style[\s\S]*?<\/style>/g, '');
    rep.left700 = (body.match(/[^\n]{0,50}\b[67]00\b(?!px|;|\}|,|f87|973)[^\n]{0,40}/g) || []).filter(function (x) { return !/font-weight|wght|min-width|max-width|width:|\b[67]00(ms|\))/.test(x); });
    rep.leftCounts = (body.match(/[^\n]{0,50}\b(?:129|130)\b[^\n]{0,40}/g) || []);
    rep.lenBefore = code.length; rep.lenAfter = out.length;
    return { code: out, report: rep };
  }

  root.AS900 = { patch: patch, CARDS: CARDS };
  if (typeof module !== 'undefined') module.exports = root.AS900;
})(typeof window !== 'undefined' ? window : globalThis);
