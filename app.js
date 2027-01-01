(()=>{
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const io=new IntersectionObserver(es=>es.forEach(x=>{if(!x.isIntersecting)return;const t=x.target;io.unobserve(t);
  if(t.classList.contains('reveal'))t.classList.add('in');
  if(t.matches('img.hand')){t.src=t.dataset.src;t.onload=()=>t.classList.add('on')}
  if(t.hasAttribute('data-count'))count(t);
  if(t.hasAttribute('data-map'))draw(t,true);
}),{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.reveal,img.hand,[data-count],[data-map]').forEach(el=>io.observe(el));
function count(el){const end=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length;if(RM){return}
  const t0=performance.now(),D=1100;setTimeout(()=>el.textContent=end.toFixed(dec),D+150);const f=n=>{const p=Math.min(1,(n-t0)/D),v=end*(1-Math.pow(1-p,3));el.textContent=v.toFixed(dec);if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
const NS='http://www.w3.org/2000/svg';
function box(el,c){const a=el.getBoundingClientRect(),b=c.getBoundingClientRect();return{l:a.left-b.left,t:a.top-b.top,r:a.right-b.left,b:a.bottom-b.top,w:a.width,h:a.height}}
function col(el){return getComputedStyle(el).getPropertyValue('--c').trim()||'#ffb84a'}
function edges(c){const E=[],narrow=innerWidth<760;
  if(c.classList.contains('crumb')){const r=c.querySelector('.root'),br=c.querySelector('.br');
    E.push([r,br,'h']);c.querySelectorAll('.sibs .node').forEach(n=>E.push([br,n,'h']));return E}
  const r=c.querySelector('.root');c.querySelectorAll('.col').forEach(cl=>{const br=cl.querySelector('.br');E.push([r,br,narrow?'spine':'v']);cl.querySelectorAll('.leaf').forEach(l=>E.push([br,l,'elbow']))});return E}
function pathFor(a,b,k){
  if(k==='h'){const x1=a.r,y1=a.t+a.h/2,x2=b.l,y2=b.t+b.h/2,m=(x1+x2)/2;return `M${x1},${y1} C${m},${y1} ${m},${y2} ${x2},${y2}`}
  if(k==='v'){const x1=a.l+a.w/2,y1=a.b,x2=b.l+b.w/2,y2=b.t,m=(y1+y2)/2;return `M${x1},${y1} C${x1},${m} ${x2},${m} ${x2},${y2}`}
  if(k==='spine'){const x=a.l+16,y1=a.b,y2=b.t+b.h/2;return `M${x},${y1} V${y2-10} Q${x},${y2} ${x+10},${y2} H${b.l}`}
  const x=a.l+14,y1=a.b,y2=b.t+Math.min(22,b.h/2);return `M${x},${y1} V${y2-10} Q${x},${y2} ${x+10},${y2} H${b.l}`}
function draw(c,animate){const svg=c.querySelector('svg.wires');if(!svg)return;svg.innerHTML='';
  edges(c).forEach(([a,b,k],i)=>{if(!a||!b)return;const p=document.createElementNS(NS,'path');p.setAttribute('d',pathFor(box(a,c),box(b,c),k));p.setAttribute('stroke',col(b));svg.appendChild(p);b._wire=(b._wire||[]).concat(p);
    if(k!=='h'||true){const L=p.getTotalLength();p.style.strokeDasharray=L;
      if(animate&&!RM&&!c._drawn){p.style.strokeDashoffset=L;p.style.transitionDelay=(i*45)+'ms';requestAnimationFrame(()=>requestAnimationFrame(()=>p.style.strokeDashoffset=0))}else p.style.strokeDashoffset=0}});
  c._drawn=true;
  c.querySelectorAll('.leaf,.br').forEach(n=>{if(n._hov)return;n._hov=1;const on=v=>{(n._wire||[]).forEach(p=>p.classList.toggle('hot',v));const br=n.closest('.col')?.querySelector('.br');if(br&&br!==n)(br._wire||[]).forEach(p=>p.classList.toggle('hot',v))};
    n.addEventListener('mouseenter',()=>on(true));n.addEventListener('mouseleave',()=>on(false));n.addEventListener('focus',()=>on(true));n.addEventListener('blur',()=>on(false))})}
let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>document.querySelectorAll('[data-map]').forEach(c=>{if(c._drawn){c.querySelectorAll('.node').forEach(n=>n._wire=[]);draw(c,false)}}),150)});
document.fonts&&document.fonts.ready.then(()=>document.querySelectorAll('[data-map]').forEach(c=>{if(c._drawn){c.querySelectorAll('.node').forEach(n=>n._wire=[]);draw(c,false)}}));
// grid: fill the shortest column in order, so the first pieces are the ones on top
const grids=[...document.querySelectorAll('.grid')];grids.forEach(g=>g._it=[...g.children]);
function lay(){const nar=innerWidth<=760,min=nar?150:290,gap=nar?10:16,max=nar?2:3;grids.forEach(g=>{const n=Math.max(1,Math.min(max,Math.floor((g.clientWidth+gap)/(min+gap))));if(g._n===n)return;g._n=n;
  const cs=Array.from({length:n},()=>document.createElement('div'));g.classList.add('js');g.replaceChildren(...cs);
  g._it.forEach(i=>cs.reduce((a,b)=>b.offsetHeight<a.offsetHeight-4?b:a).appendChild(i))})}
lay();addEventListener('resize',lay);
const lb=document.querySelector('.lb');
if(lb){const v=lb.querySelector('video'),cap=lb.querySelector('.cap');let last;
  const close=()=>{lb.classList.remove('open');v.pause();v.removeAttribute('src');v.load();last&&last.focus()};
  document.querySelectorAll('[data-v]').forEach(b=>b.addEventListener('click',()=>{last=b;v.src=b.dataset.v;cap.textContent=b.dataset.t;lb.classList.add('open');lb.querySelector('.x').focus();v.play().catch(()=>{})}));
  lb.querySelector('.x').addEventListener('click',close);lb.addEventListener('click',ev=>{if(ev.target===lb)close()});
  addEventListener('keydown',ev=>{if(ev.key==='Escape'&&lb.classList.contains('open'))close()});}
})();
