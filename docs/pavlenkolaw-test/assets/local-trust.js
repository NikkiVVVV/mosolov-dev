(()=>{
 const root=document.querySelector('.local-trust');if(!root)return;
 const track=root.querySelector('.local-trust__track');
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 let inView=false,hovered=false,paused=reduced.matches,timer=null;
 const stop=()=>{clearInterval(timer);timer=null;};
 const move=direction=>{const step=track.querySelector('article').getBoundingClientRect().width+16;const end=track.scrollWidth-track.clientWidth;const next=direction>0&&track.scrollLeft>=end-4?0:direction<0&&track.scrollLeft<=4?end:track.scrollLeft+step*direction;track.scrollTo({left:next,behavior:reduced.matches?'auto':'smooth'});};
 const sync=()=>{stop();if(inView&&!paused&&!hovered&&!document.hidden&&!document.querySelector('.t-popup_show')&&!track.contains(document.activeElement)){timer=setInterval(()=>{if(document.querySelector('.t-popup_show')){stop();return;}move(1);},3000);}};
 root.querySelectorAll('[data-trust-direction]').forEach(button=>button.addEventListener('click',()=>{paused=true;move(button.dataset.trustDirection==='next'?1:-1);sync();}));
 ['pointerdown','wheel','keydown','focusin'].forEach(name=>track.addEventListener(name,()=>{paused=true;sync();},{passive:true}));
 root.addEventListener('mouseenter',()=>{hovered=true;sync();});root.addEventListener('mouseleave',()=>{hovered=false;sync();});
 document.addEventListener('visibilitychange',sync);
 new IntersectionObserver(entries=>{inView=entries[0].isIntersecting;sync();},{threshold:.35}).observe(root);
 
})();
