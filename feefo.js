/* Actually Sleeping: our 5-star Feefo reviews, newest first, live from Feefo.
   This is a highlights row, not the full list, and the page must keep saying so: the heading says "five-star
   reviews". Never label this row "all reviews".
   TEMPORARY since Dec 29 2026: the link goes to Feefo's own page about how it verifies reviews while Feefo decides on a
   reported review. When settled, put back ALL='https://www.feefo.com/en-US/reviews/actually-sleeping' with the text "See every review on Feefo". */
(function(){
  if(window.__asFeefo)return;window.__asFeefo=1;
  var F='https://api.feefo.com/api/20/reviews/',M='merchant_identifier=actually-sleeping',ALL='https://business.feefo.com/consumer/who-are-feefo';
  var CSS=':host{all:initial;display:block}*{box-sizing:border-box}.w{font-family:Outfit,Poppins,system-ui,-apple-system,sans-serif;color:#1c1917;font-size:15px;line-height:1.5;text-align:left;background:#fff;border-radius:18px}'+
  '.h{display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px;padding:14px 16px 0}.h b{font-size:36px;line-height:1.1;font-weight:700}.h b small{font-size:15px;font-weight:500;color:#5b524b;margin-left:6px}.h em{flex-basis:100%;font-style:normal;color:#5b524b;font-size:14px}'+
  '.s{color:#e0a92e;font-size:17px;letter-spacing:2px;line-height:1.2}.s i{color:#d5cec1;font-style:normal}.h .s{font-size:21px}'+
  '.r{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 16px;padding:14px 16px 6px;scrollbar-width:none;-webkit-overflow-scrolling:touch}.r::-webkit-scrollbar{display:none}'+
  '.c{background:#faf7f1;border-radius:14px;padding:15px;display:flex;flex-direction:column}.r .c{flex:0 0 min(280px,80%);scroll-snap-align:start}.l{padding:12px 12px 4px}.l .c{margin-bottom:12px}'+
  'h4{font-size:16px;line-height:1.3;font-weight:600;margin:8px 0 5px}p{margin:0;color:#4a443a;white-space:pre-line;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:6;overflow:hidden}.o p{display:block}'+
  'button{align-self:flex-start;background:none;border:0;padding:8px 0 2px;font:600 14.5px/1.4 Outfit,Poppins,system-ui,sans-serif;color:#8a6418;cursor:pointer;text-decoration:underline;text-underline-offset:3px}button[hidden]{display:none}'+
  'footer{margin-top:auto;padding-top:10px;font-size:13px;color:#5b524b}.f{padding:8px 16px 14px}.f a{color:#1c1917;font-weight:600;font-size:14.5px;text-underline-offset:3px}'+
  '.b{padding:12px 16px 2px;max-width:420px}.b div{display:grid;grid-template-columns:30px 1fr 30px;gap:8px;align-items:center;font-size:13.5px;color:#5b524b}.b u{display:block;height:8px;border-radius:8px;background:#ece5d8;overflow:hidden;text-decoration:none}.b u i{display:block;height:100%;background:#e0a92e;border-radius:8px}';
  /* small version for the top of a page: <feefo-service-carousel data-mini> */
  var MINI='.h{gap:2px 10px;padding:12px 14px 0}.h b{font-size:32px}.h b small{font-size:14px}.h .s{font-size:19px}.r{gap:10px;padding:11px 14px 4px;scroll-padding:0 14px}.r .c{flex-basis:min(236px,70%);padding:12px 13px;border-radius:12px}.c .s{font-size:14px}h4{font-size:15px;margin:5px 0 3px;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:1;overflow:hidden}.o h4{display:block}p{font-size:14px;line-height:1.42;-webkit-line-clamp:3}button{padding:4px 0 0;font-size:13.5px}footer{padding-top:7px;font-size:12px}.f{padding:5px 14px 11px}.f a{font-size:13.5px}';
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
  function rate(r){return +(r.service&&r.service.rating&&r.service.rating.rating)||0}
  function stars(n){var s=el('div','s','\u2605\u2605\u2605\u2605\u2605'.slice(0,n));s.setAttribute('role','img');s.setAttribute('aria-label',n+' out of 5 stars');if(n<5)s.appendChild(el('i','','\u2605\u2605\u2605\u2605\u2605'.slice(n)));return s}
  function card(r){
    var s=r.service,c=el('article','c');c.appendChild(stars(Math.round(rate(r))));if(s.title)c.appendChild(el('h4','',s.title));
    c.appendChild(el('p','',s.review));var b=el('button','','Read more');b.type='button';b.onclick=function(){b.textContent=c.classList.toggle('o')?'Show less':'Read more'};c.appendChild(b);
    var f=el('footer','',((r.customer&&r.customer.display_name)||'Trusted Customer')+', '+new Date(s.created_at).toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'}));
    if(s.feedbackVerificationState==='feefoVerified'){f.appendChild(el('br'));f.appendChild(document.createTextNode('\u2713 Feefo verified'))}c.appendChild(f);return c}
  function draw(host,list,full,score,count){
    if(host.__as)return;host.__as=1;var cap=host.closest&&host.closest('.as-feefo-cap');if(cap)cap.classList.add('scrolled');host.textContent='';host.style.display='block';
    var box=host.appendChild(el('div')),root=box.attachShadow?box.attachShadow({mode:'open'}):box,mini=host.hasAttribute&&host.hasAttribute('data-mini'),st=el('style','',CSS+(mini?MINI:'')),w=el('div','w');root.appendChild(st);root.appendChild(w);
    var h=el('div','h');if(score){var b=el('b','',score);b.appendChild(el('small','','out of 5 OVERALL RATING'));h.appendChild(b);h.appendChild(stars(Math.round(score)))}/* data-nocount: the page already says it in its own headline above the box */if(!(host.hasAttribute&&host.hasAttribute('data-nocount')))h.appendChild(el('em','',count+' independently verified five-star reviews'));w.appendChild(h);
    if(full){var g=el('div','b');[5,4,3,2,1].forEach(function(n){var k=list.filter(function(r){return Math.round(rate(r))===n}).length,d=el('div');d.appendChild(el('span','',n+' \u2605'));var u=el('u'),i=el('i');i.style.width=(list.length?100*k/list.length:0)+'%';u.appendChild(i);d.appendChild(u);d.appendChild(el('span','',k));g.appendChild(d)});w.appendChild(g)}
    var r=el('div',full?'l':'r');if(!full){r.tabIndex=0;r.setAttribute('role','region');r.setAttribute('aria-label','Customer reviews from Feefo')}
    list.forEach(function(x){r.appendChild(card(x))});w.appendChild(r);
    var f=el('div','f'),a=el('a','','How Feefo verifies our reviews');a.href=ALL;a.target='_blank';a.rel='noopener';f.appendChild(a);w.appendChild(f);
    function trim(){[].forEach.call(r.children,function(c){var p=c.querySelector('p');if(!c.classList.contains('o')&&p.clientHeight)c.querySelector('button').hidden=p.scrollHeight<=p.clientHeight+2})}
    trim();if(window.ResizeObserver)new ResizeObserver(trim).observe(box)}
  function go(){
    var row=document.querySelectorAll('feefo-service-carousel'),full=document.querySelectorAll('.feefo-review-widget-service');if(!row.length&&!full.length)return;
    Promise.all([fetch(F+'service?'+M+'&page_size=100').then(function(r){return r.json()}),fetch(F+'summary/all?'+M).then(function(r){return r.json()}).catch(function(){return {}})]).then(function(a){
      var L=(a[0].reviews||[]).filter(function(r){return r.service&&r.service.review&&rate(r)===5});if(!L.length)return;
      L.sort(function(x,y){return x.service.created_at<y.service.created_at?1:-1});
      var v=a[1].rating&&+a[1].rating.rating,n=L.length,score=v?v.toFixed(1):'';
      document.querySelectorAll('[data-feefo-count]').forEach(function(e){e.textContent=n});row.forEach(function(e){draw(e,L,false,score,n)});full.forEach(function(e){draw(e,L,false,score,n)});
    }).catch(function(){})}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();
})();
