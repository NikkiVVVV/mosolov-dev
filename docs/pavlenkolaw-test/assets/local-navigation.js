(() => {
 const intro = document.getElementById('rec641836306');
 const dismissIntro = () => { if (intro) intro.hidden = true; };
 if (document.readyState === 'complete') dismissIntro();
 else { window.addEventListener('load', dismissIntro, {once:true}); setTimeout(dismissIntro, 3000); }
 const targets = {bt:'rec641125656',srvs:'rec641463174',cntcct:'rec641556601'};
 function navigate(hash, smooth) {
  const target = document.getElementById(targets[hash]);
  if (!target) return;
  const offset = window.matchMedia('(min-width:1200px)').matches ? 92 : 24;
  window.scrollTo({top:Math.max(0, target.getBoundingClientRect().top + window.scrollY - offset),behavior:smooth && !matchMedia('(prefers-reduced-motion: reduce)').matches?'smooth':'instant'});
 }
 document.addEventListener('click', event => {
  const link = event.target.closest('a[href]');
  if (!link || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  const url = new URL(link.href, location.href);
  const hash = url.hash.slice(1);
  if (url.origin !== location.origin || url.pathname !== location.pathname || !targets[hash]) return;
  event.preventDefault();
  history.pushState(null,'','#'+hash);
  navigate(hash,true);
 });
 window.addEventListener('popstate',()=>navigate(location.hash.slice(1),false));
 window.addEventListener('load',()=>{if(targets[location.hash.slice(1)])navigate(location.hash.slice(1),false);},{once:true});
})();
