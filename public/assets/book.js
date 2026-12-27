/* Opens the free book over the page. Without JavaScript the same links go to /book/, where all the text is on the page. */
(()=>{const d=document,Q=(s,r=d)=>r.querySelector(s),LS={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const calm=matchMedia('(prefers-reduced-motion:reduce)');let P=null,cover='',load=null,R=null,from=null;
const ic=p=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${p}"/></svg>`;
function css(){if(Q('link[href*="/assets/book.css"]'))return Promise.resolve();return new Promise(r=>{const l=d.createElement('link');l.rel='stylesheet';l.href='/assets/book.css?v=1';l.onload=l.onerror=r;d.head.append(l)})}
function get(){return load||(load=(async()=>{let b=Q('#book');const c=css();if(!b){const r=await fetch('/book/');if(!r.ok)throw 0;b=new DOMParser().parseFromString(await r.text(),'text/html').querySelector('#book')}
cover=b.dataset.cover;P=[...b.children].map(x=>d.importNode(x,true));const i=new Image;i.src=cover;await Promise.all([c,i.decode().catch(()=>0)])})().catch(e=>{load=null;throw e}))}
const total=()=>P.length;let i=0,one=false,busy=false,w=0,h=0;const fit={};
/* page 0 is the cover, 1 to total are pages, total+1 is the back */
const ticks=()=>{try{return JSON.parse(LS.get('bk-ticks')||'{}')}catch(e){return{}}};
function side(n,s){const p=d.createElement('div');p.className='bkp '+s;if(n===0){p.classList.add('cov');p.innerHTML=`<img src="${cover}" alt="Websites That Sell, a free book by Fazal bin Mahmood">`}
else if(n<0||n>last())p.classList.add('none');else if(n>total()){p.classList.add('cov','back');p.innerHTML='<img src="/assets/fazal-signature.webp" alt="Fazal bin Mahmood">'}
else{const a=P[n-1].cloneNode(true);p.dataset.n=n;a.removeAttribute('id');a.querySelectorAll('img').forEach(m=>m.loading='eager');const t=ticks();a.querySelectorAll('input[data-k]').forEach(c=>c.checked=!!t[c.dataset.k]);p.append(a)}return p}
const last=()=>one?total()+1:total()+1+(total()%2?0:1);
function size(p){const n=p.dataset.n;if(!n)return;const g=p.firstChild,b=Q('.pgi',g),key=n+'|'+w+'|'+h;const base=one?17:Math.min(19,Math.max(15.5,h/41));
if(!fit[key]){let f=base,min=one?16:15,a=1;g.style.setProperty('--fs',f+'px');while(f>min&&b.scrollHeight>b.clientHeight+1){f-=.5;g.style.setProperty('--fs',f+'px')}while(a>.62&&b.scrollHeight>b.clientHeight+1){a-=.06;g.style.setProperty('--a',a)}if(b.scrollHeight>b.clientHeight+1&&one){a=1}fit[key]=[f,a]}
g.style.setProperty('--fs',fit[key][0]+'px');g.style.setProperty('--a',fit[key][1]);const m=()=>b.classList.toggle('bk-more',b.scrollHeight-b.clientHeight-b.scrollTop>6);b.tabIndex=b.scrollHeight>b.clientHeight+1?0:-1;b.onscroll=m;m()}
function put(par,...ps){ps.forEach(p=>{par.append(p);size(p)})}
const norm=n=>one?n:(n<1?0:n%2?n:n-1),max=()=>one?total()+1:norm(total()+1);
const sides=n=>n===0?[-1,0]:[n,n+1];
function draw(){const b=R.b;b.replaceChildren();if(one)put(b,side(i,'r'));else{const[l,r]=sides(i);put(b,side(l,'l'),side(r,'r'))}state();bar()}
function state(n=i){R.b.classList.toggle('closed',n===0);R.b.classList.toggle('done',!one&&n===max()&&n+1>total()+1)}
function bar(){const t=total(),n=Math.min(i,t),c=i&&i<=t?(!one&&i<t&&P[i].dataset.c)||P[i-1].dataset.c:'';R.t.textContent=c||'Websites That Sell';R.o.textContent=i===0?'Cover':i>t?'The end':one||n===t?`${n} of ${t}`:`${n} to ${n+1} of ${t}`;R.p.disabled=i===0;R.n.disabled=i>=max();R.n.firstChild.textContent=i===0?'Open':'Next';R.g.max=max();R.g.value=i;R.g.setAttribute('aria-valuetext',R.o.textContent);if(i)LS.set('bk-page',i>t?1:i)}
async function go(n,fast){n=norm(Math.max(0,Math.min(n,max())));if(n===i||busy)return;const f=n>i,o=i;i=n;if(fast||calm.matches){draw();return}
busy=true;const b=R.b,L=d.createElement('div');L.className='leaf';L.setAttribute('aria-hidden','true');b.replaceChildren();
if(one){put(b,side(f?n:o,'r'));b.append(L);put(L,side(f?o:n,'r'))}
else{const[a,z]=sides(o),[x,y]=sides(n);put(b,side(f?a:x,'l'),side(f?y:z,'r'));b.append(L);put(L,side(f?z:y,'r'),side(f?x:a,'l'))}
state();const an=L.animate(f?[{transform:'rotateY(0)'},{transform:'rotateY(-180deg)'}]:[{transform:'rotateY(-180deg)'},{transform:'rotateY(0)'}],{duration:o===0||n===0?900:one?480:620,easing:'cubic-bezier(.45,.05,.3,1)',fill:'both'});
bar();await Promise.race([an.finished.catch(()=>0),new Promise(r=>setTimeout(r,1200))]);busy=false;if(R)draw()}
const step=f=>go(i===0?1:i+(f?1:-1)*(one||(!f&&i===1)?1:2));
function lay(){const s=R.s,W=s.clientWidth,H=s.clientHeight;one=W<900||W<H*1.15;R.r.classList.toggle('one',one);h=Math.min(H-(one?6:20),940);w=one?Math.min(W-16,620):Math.min((W-60)/2,Math.max(h*.8,Math.min(h*1.02,600)));if(!one)h=Math.min(h,w*1.42);w=Math.round(w);h=Math.round(h);R.b.style.setProperty('--w',w+'px');R.b.style.setProperty('--h',h+'px');i=norm(Math.min(i,max()));draw()}
function find(hash){const k=P.findIndex(x=>'#'+x.id===hash);return k<0?0:k+1}
function open(at){const r=d.createElement('div');r.className='bkr';r.setAttribute('role','dialog');r.setAttribute('aria-modal','true');r.setAttribute('aria-label','Websites That Sell, the book');
r.innerHTML=`<div class="bkt"><button type="button" data-a="toc" aria-label="Contents">${ic('M4 6h16M4 12h16M4 18h10')}</button><span></span><button type="button" data-a="close" aria-label="Close the book">${ic('M5 5l14 14M19 5L5 19')}</button></div><div class="bks"><div class="bkb"></div></div><div class="bkn"><button type="button" class="pv" aria-label="Previous page">${ic('M15 5l-7 7 7 7')}</button><input type="range" min="0" aria-label="Go to page"><output aria-live="polite"></output><button type="button" class="nx"><span>Next</span>${ic('M9 5l7 7-7 7')}</button></div>`;
R={r,b:Q('.bkb',r),s:Q('.bks',r),t:Q('.bkt span',r),p:Q('.pv',r),n:Q('.nx',r),g:Q('input',r),o:Q('output',r)};
from=d.activeElement;R.off=[...d.body.children].filter(x=>!x.inert);d.body.append(r);R.off.forEach(x=>x.inert=true);R.ov=d.documentElement.style.overflow;d.documentElement.style.overflow='hidden';i=0;busy=false;lay();requestAnimationFrame(()=>r.classList.add('on'));R.n.focus({preventScroll:true});
history.pushState({bk:1},'');setTimeout(()=>{if(R&&R.r===r&&i===0)go(at||1)},calm.matches?0:750);
r.addEventListener('click',e=>{const a=e.target.closest('a'),b=e.target.closest('button');if(b){if(b===R.p)step(false);else if(b===R.n)step(true);else if(b.dataset.a==='toc')go(find('#contents'));else shut()}
else if(a){const u=a.getAttribute('href');if(u[0]==='#'){e.preventDefault();go(find(u))}}else if(i===0&&e.target.closest('.bkp'))step(true)});
r.addEventListener('change',e=>{const k=e.target.dataset.k;if(k){const t=ticks();t[k]=e.target.checked?1:0;LS.set('bk-ticks',JSON.stringify(t))}});
R.g.addEventListener('input',()=>go(+R.g.value,true));
let x=0,y=0,id=null;R.s.addEventListener('touchstart',e=>{id=e.touches.length===1;x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});
R.s.addEventListener('touchend',e=>{if(!id||(window.visualViewport&&visualViewport.scale>1.05))return;const c=e.changedTouches[0],a=c.clientX-x,b=c.clientY-y;if(Math.abs(a)>45&&Math.abs(a)>Math.abs(b)*1.6)step(a<0)},{passive:true})}
function drop(){if(!R)return;const r=R;R=null;r.off.forEach(x=>x.inert=false);d.documentElement.style.overflow=r.ov;r.r.classList.remove('on');setTimeout(()=>r.r.remove(),260);if(from&&from.focus)from.focus({preventScroll:true})}
function shut(){if(history.state&&history.state.bk)history.back();else drop()}
addEventListener('popstate',drop);let rt;addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{if(R&&!busy)lay()},150)});
d.addEventListener('keydown',e=>{if(!R||e.altKey||e.metaKey||e.ctrlKey)return;const k=e.key;if(k==='Escape'){shut();return}if(e.target.type==='range')return;if(k==='ArrowRight'||k==='PageDown'){e.preventDefault();step(true)}else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();step(false)}else if(k==='Home')go(1);else if(k==='End')go(max())});
d.querySelectorAll('a[data-book]').forEach(a=>{const warm=()=>get().catch(()=>0);a.addEventListener('pointerenter',warm,{once:true});a.addEventListener('touchstart',warm,{once:true,passive:true});
a.addEventListener('click',async e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();if(R)return;try{await get();const p=+LS.get('bk-page')||1;if(!R)open(Math.min(p,total()))}catch(_){location.href='/book/'}})})})();
