/* Whop ads: decides where a person goes when the survey ends. Loaded before the survey, so it answers first. */
(function(w){
  function to(url,src){
    var u;try{u=new URL(url,'https://go.actuallysleeping.com');}catch(e){return null;}
    var p=u.pathname.toLowerCase(),q=new URLSearchParams();
    var email=u.searchParams.get('email');if(email)q.set('email',email);
    q.set('page_source',src);
    if(p.indexOf('lets-go')>-1||p.indexOf('booked')>-1) return '/w/booked/?'+q;
    q.delete('email');
    if(p.indexOf('both')>-1||p.indexOf('partner')>-1) return '/w/both-parents/?'+q;
    return '/w/not-yet/?'+q;
  }
  function fromSurvey(origin){try{return /(^|\.)typeform\.com$/.test(new URL(origin).hostname);}catch(e){return false;}}
  function listen(win,src,go){
    win.addEventListener('message',function(e){
      var d=e.data;
      if(!d||(d.type!=='redirect-after-submit'&&d.type!=='thank-you-screen-redirect')) return;
      if(!fromSurvey(e.origin)) return;
      e.stopImmediatePropagation();
      var next=to(d.url,src);
      if(next)(go||function(n){win.location.replace(n);})(next);
    },true);
  }
  w.asWhopRoute={to:to,listen:listen};
})(window);
