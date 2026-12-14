/* Adds the new reviews to the plain-text "In Parents' Own Words" block on the reviews page. */
(function (root) {
  var RES = { 'Night 1': 'in the first night', 'Night 2': 'in 2 nights', '2 Nights': 'in 2 nights', '3 Days': 'in 3 nights',
    'Night 3': 'in 3 nights', 'Under a Week': 'in under a week', '5 Nights': 'in 5 nights', '1 Week': 'in 7 nights',
    'A Few Nights': 'in a few nights', '1 Month': 'in 30 nights', 'Twins': null };
  var HEADS = { '4-6': '4 TO 6 MONTHS', '7-9': '7 TO 9 MONTHS', '10-12': '10 TO 12 MONTHS', '12plus': '12 MONTHS AND OLDER' };
  var SKIP = { 'newborn': 1, '4-6': 1, '7-9': 1, '10-12': 2, '12plus': 2 };
  function line(c) {
    var b = c.badge.replace(/&#\d+;/g, '').replace(/&ndash;/g, '-').trim();
    var res = RES.hasOwnProperty(b) ? RES[b] : (/^2.3 Days$/.test(b) ? 'in 3 nights' : undefined);
    if (res === undefined) throw new Error('unmapped badge ' + b);
    return c.n + '. ' + c.meta + '. ' + (res ? 'Result reported ' + res + '. ' : '') +
      c.q.replace(/<\/?strong>/g, '') + ' Would they recommend it? ' + c.rec;
  }
  function addText(ne, CARDS) {
    var doc = ne.ownerDocument, rep = { before: 0, added: 0, skipped: [], per: {} };
    var kids = Array.prototype.slice.call(ne.children);
    var isEntry = function (k) { return k.tagName === 'DIV' && k.textContent.trim().length > 60; };
    rep.before = kids.filter(isEntry).length;
    var all = ne.textContent;
    ['newborn', '4-6', '7-9', '10-12', '12plus'].forEach(function (age) {
      var start = 0;
      if (HEADS[age]) {
        var hi = -1; kids.forEach(function (k, i) { if (k.textContent.trim() === HEADS[age]) hi = i; });
        if (hi < 0) throw new Error('no heading ' + age);
        start = hi + 1;
      }
      var seen = 0, anchor = null;
      for (var i = start; i < kids.length && seen < SKIP[age]; i++) { if (isEntry(kids[i])) { seen++; anchor = kids[i]; } }
      if (!anchor) throw new Error('no anchor ' + age);
      var sp = anchor.nextElementSibling;           /* the blank <div><br></div> after the anchor entry */
      if (!sp || sp.textContent.trim() !== '') throw new Error('no spacer ' + age);
      var ref = sp.nextSibling; rep.per[age] = 0;
      CARDS.filter(function (c) { return c.tag.split(',')[0] === age; }).forEach(function (c) {
        var tmp = doc.createElement('div'); tmp.innerHTML = c.n; var nm = tmp.textContent;
        if (all.indexOf(nm + '.') > -1) { rep.skipped.push(nm); return; }
        var d = doc.createElement('div'); d.innerHTML = line(c);
        var s = doc.createElement('div'); s.appendChild(doc.createElement('br'));
        ne.insertBefore(doc.createTextNode('\n'), ref); ne.insertBefore(d, ref);
        ne.insertBefore(doc.createTextNode('\n'), ref); ne.insertBefore(s, ref);
        rep.added++; rep.per[age]++;
      });
    });
    rep.after = Array.prototype.slice.call(ne.children).filter(isEntry).length;
    return rep;
  }
  root.AS900T = { addText: addText, line: line };
})(typeof window !== 'undefined' ? window : globalThis);
