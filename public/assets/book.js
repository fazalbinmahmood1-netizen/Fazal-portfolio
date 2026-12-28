/* Opens the free book over the page. Without JavaScript the same links go to /book/, where all the text is on the page. */
(()=>{const d=document,Q=(s,r=d)=>r.querySelector(s),LS={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
const calm=matchMedia('(prefers-reduced-motion:reduce)');let P=null,cover='',load=null,R=null,from=null;
const ic=p=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${p}"/></svg>`;
function css(){if(Q('link[href*="/assets/book.css"]'))return Promise.resolve();return new Promise(r=>{const l=d.createElement('link');l.rel='stylesheet';l.href='/assets/book.css?v=3';l.onload=l.onerror=r;d.head.append(l)})}
function get(){return load||(load=(async()=>{let b=Q('#book');const c=css();if(!b){const r=await fetch('/book/');if(!r.ok)throw 0;b=new DOMParser().parseFromString(await r.text(),'text/html').querySelector('#book')}
cover=b.dataset.cover;P=[...b.children].map(x=>d.importNode(x,true));const i=new Image;i.src=cover;await Promise.all([c,i.decode().catch(()=>0)])})().catch(e=>{load=null;throw e}))}
const total=()=>P.length;let i=0,one=false,busy=false,w=0,h=0;const fit={};
/* page 0 is the cover, 1 to total are pages, total+1 is the back */
const jget=k=>{try{return JSON.parse(LS.get(k)||'{}')}catch(e){return{}}},ticks=()=>jget('bk-ticks');
const fm=x=>!isFinite(x)?'0':Math.abs(x)>=100?Math.round(x).toLocaleString('en-US'):x.toFixed(2),pc=x=>!isFinite(x)?'0%':(Math.abs(x)<10?Math.round(x*10)/10:Math.round(x))+'%';
/* benchmarks for the leak finder: typical share that moves on at each step */
const TYP=[.07,.46,.46];
function calc(root){const v=jget('bk-vals');root.querySelectorAll('.bk-calc').forEach(c=>{const g={};c.querySelectorAll('[data-i]').forEach(n=>{const k=n.dataset.i;if(d.activeElement!==n&&v[k]!=null)n.value=v[k];g[k]=Math.max(0,parseFloat(n.value)||0)});
const o=(k,t)=>{const x=Q('[data-o="'+k+'"]',c);if(x)x.textContent=t};switch(c.dataset.calc){
case'keep':o('keep',fm(g.p-g.c-g.s-g.f));break;
case'click':o('cpc',fm(g.cr/100*g.keep_));o('cpc2',fm((g.cr+1)/100*g.keep_));break;
case'discount':{const k=g.keep_-g.p*g.d/100;o('dkeep',fm(k));o('dmore',k>0?pc((g.keep_/k-1)*100):'You lose on every order');break}
case'leak':{const r=[g.fv?g.fa/g.fv:0,g.fa?g.fc/g.fa:0,g.fc?g.fo/g.fc:0];o('l1',pc(r[0]*100));o('l2',pc(r[1]*100));o('l3',pc(r[2]*100));let w=0;r.forEach((x,j)=>{if(x/TYP[j]<r[w]/TYP[w])w=j});
o('lmsg',r.every((x,j)=>x>=TYP[j])?'Every step is at or above the usual level. Your next win is more of the right visitors.':['Your biggest drop is before the cart. Start with the product page.','Your biggest drop is between cart and checkout. Start with the cart.','Your biggest drop is inside the checkout. Start there.'][w]);break}
case'test':{const p=g.cr/100,dl=p*g.lift/100,n=dl?16*p*(1-p)/(dl*dl):0,m=g.fv?2*n/g.fv:0;o('tn',Math.round(n).toLocaleString('en-US'));o('tm',m>=24?Math.round(m/12)+' years':m>=1.5?Math.round(m*10)/10+' months':Math.max(1,Math.round(m*30))+' days');break}
case'value':o('lv',fm(g.keep_*(1+g.rr/100)));break}})}
function quiz(root){const q=jget('bk-quiz');root.querySelectorAll('.bk-q').forEach(x=>{const a=q[x.dataset.q];x.classList.toggle('done',!!a);x.classList.toggle('ok',a===x.dataset.a);x.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===a))})}
function score(root){const el=Q('.bk-score',root);if(!el)return;const t=ticks(),q=jget('bk-quiz'),src=P||[...d.querySelectorAll('#book>.pg')],m=[];let n=0,y=0,qs=0,qy=0;
src.forEach(pg=>{const z=Q('.bk-q',pg);if(z){qs++;if(q[z.dataset.q]===z.dataset.a)qy++}pg.querySelectorAll('input[data-k]').forEach(c=>{const ch=+c.dataset.k.split('-')[0];const r=m[ch]||(m[ch]={ch,n:0,y:0,name:(pg.dataset.c||'').replace(/^\d+\. /,''),todo:[]});r.n++;n++;if(t[c.dataset.k]){r.y++;y++}else r.todo.push(c.nextElementSibling.textContent)})});
const L=m.filter(Boolean),weak=L.filter(r=>r.y<r.n).sort((a,b)=>a.y/a.n-b.y/b.n||a.ch-b.ch)[0];
el.innerHTML=`<p class="bk-sn"><b>${y}</b> of ${n}</p><p class="bk-ss">${y===0?'Tick the boxes at the end of each chapter. This page adds them up.':y===n?'Every box is ticked. Now watch your numbers for a month.':'things your store already does well.'}${Object.keys(q).length?` You answered ${Object.keys(q).length} of ${qs} true or myth questions and got ${qy} right.`:''}</p><ul class="bk-sl">${L.map(r=>`<li><a href="#ch-${r.ch}"><span>${r.ch}. ${r.name}</span><i style="--v:${r.y/r.n}"></i><b>${r.y}/${r.n}</b></a></li>`).join('')}</ul>${weak&&y?`<p class="bk-sw"><b>Start with chapter ${weak.ch}.</b> Still open: ${weak.todo.slice(0,2).join('. ')}.</p>`:''}`}
function hyd(root){const t=ticks();root.querySelectorAll('input[data-k]').forEach(c=>c.checked=!!t[c.dataset.k]);calc(root);quiz(root);score(root)}
function side(n,s){const p=d.createElement('div');p.className='bkp '+s;if(n===0){p.classList.add('cov');p.innerHTML=`<img src="${cover}" alt="Websites That Sell, a free book by Fazal bin Mahmood">`}
else if(n<0||n>last())p.classList.add('none');else if(n>total()){p.classList.add('cov','back');p.innerHTML='<img src="/assets/fazal-signature.webp" alt="Fazal bin Mahmood">'}
else{const a=P[n-1].cloneNode(true);p.dataset.n=n;a.removeAttribute('id');a.querySelectorAll('img').forEach(m=>m.loading='eager');hyd(a);p.append(a)}return p}
const last=()=>one?total()+1:total()+1+(total()%2?0:1);
function size(p,again){const n=p.dataset.n;if(!n)return;const g=p.firstChild,b=Q('.pgi',g),key=n+'|'+w+'|'+h+'|'+(Q('.bk-q.done',g)?1:0);if(again)delete fit[key];const base=one?17:Math.min(19,Math.max(15.5,h/41));
/* make the page fit its sheet so nothing scrolls: smaller type, then a smaller drawing, then tighter spacing, then the last steps of both */
const ov=()=>b.scrollHeight>b.clientHeight+1,set=(f,a,t)=>{g.style.setProperty('--fs',f+'px');g.style.setProperty('--a',a);g.classList.toggle('tight',!!t)};b.classList.remove('fits');
const run=()=>{let f=base,a=1,t=0;const lo=one?16:15;set(f,a,t);while(ov()&&f>lo){f-=.5;set(f,a,t)}while(ov()&&a>.7){a-=.05;set(f,a,t)}if(ov()){t=1;set(f,a,t)}while(ov()&&f>14.5){f-=.25;set(f,a,t)}while(ov()&&a>.56){a-=.04;set(f,a,t)}while(ov()&&f>13){f-=.25;set(f,a,t)}while(ov()&&a>.42){a-=.04;set(f,a,t)}return[f,a,t]};
if(!fit[key])fit[key]=run();set(...fit[key]);if(ov())fit[key]=run();const more=ov(),m=()=>b.classList.toggle('bk-more',b.scrollHeight-b.clientHeight-b.scrollTop>6);b.classList.toggle('fits',!more);b.tabIndex=more?0:-1;b.onscroll=m;m()}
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
function lay(){const s=R.s,W=s.clientWidth,H=s.clientHeight;R.lw=W;R.lh=H;one=W<900||W<H*1.15;R.r.classList.toggle('one',one);h=Math.min(H-(one?6:20),940);w=one?Math.min(W-16,620):Math.min((W-60)/2,Math.max(h*.8,Math.min(h*1.02,600)));if(!one)h=Math.min(h,w*1.42);w=Math.round(w);h=Math.round(h);R.b.style.setProperty('--w',w+'px');R.b.style.setProperty('--h',h+'px');i=norm(Math.min(i,max()));draw()}
function find(hash){const k=P.findIndex(x=>'#'+x.id===hash);return k<0?0:k+1}
function open(at){const r=d.createElement('div');r.className='bkr';r.setAttribute('role','dialog');r.setAttribute('aria-modal','true');r.setAttribute('aria-label','Websites That Sell, the book');
r.innerHTML=`<div class="bkt"><button type="button" data-a="toc" aria-label="Contents">${ic('M4 6h16M4 12h16M4 18h10')}</button><span></span><button type="button" data-a="close" aria-label="Close the book">${ic('M5 5l14 14M19 5L5 19')}</button></div><div class="bks"><div class="bkb"></div></div><div class="bkn"><button type="button" class="pv" aria-label="Previous page">${ic('M15 5l-7 7 7 7')}</button><input type="range" min="0" aria-label="Go to page"><output aria-live="polite"></output><button type="button" class="nx"><span>Next</span>${ic('M9 5l7 7-7 7')}</button></div>`;
R={r,b:Q('.bkb',r),s:Q('.bks',r),t:Q('.bkt span',r),p:Q('.pv',r),n:Q('.nx',r),g:Q('input',r),o:Q('output',r)};
from=d.activeElement;R.off=[...d.body.children].filter(x=>!x.inert);d.body.append(r);R.off.forEach(x=>x.inert=true);R.ov=d.documentElement.style.overflow;d.documentElement.style.overflow='hidden';i=0;busy=false;lay();requestAnimationFrame(()=>r.classList.add('on'));R.n.focus({preventScroll:true});
history.pushState({bk:1},'');setTimeout(()=>{if(R&&R.r===r&&i===0)go(at||1)},calm.matches?0:750);
r.addEventListener('click',e=>{const a=e.target.closest('a'),b=e.target.closest('button');if(b){if(b===R.p)step(false);else if(b===R.n)step(true);else if(b.dataset.a==='toc')go(find('#contents'));else if(b.dataset.a==='close')shut()}
else if(a){const u=a.getAttribute('href');if(u[0]==='#'){e.preventDefault();go(find(u))}}else if(i===0&&e.target.closest('.bkp'))step(true)});
R.g.addEventListener('input',()=>go(+R.g.value,true));
let x=0,y=0,id=null;R.s.addEventListener('touchstart',e=>{id=e.touches.length===1&&!e.target.closest('input,.bk-calc');x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});
R.s.addEventListener('touchmove',e=>{if(e.cancelable&&e.touches.length===1&&!(window.visualViewport&&visualViewport.scale>1.05)&&!e.target.closest('input,.pgi:not(.fits)'))e.preventDefault()},{passive:false});
R.s.addEventListener('touchend',e=>{if(!id||(window.visualViewport&&visualViewport.scale>1.05))return;const c=e.changedTouches[0],a=c.clientX-x,b=c.clientY-y;if(Math.abs(a)>45&&Math.abs(a)>Math.abs(b)*1.6)step(a<0)},{passive:true})}
function drop(){if(!R)return;const r=R;R=null;r.off.forEach(x=>x.inert=false);d.documentElement.style.overflow=r.ov;r.r.classList.remove('on');setTimeout(()=>r.r.remove(),260);if(from&&from.focus)from.focus({preventScroll:true})}
function shut(){if(history.state&&history.state.bk)history.back();else drop()}
addEventListener('popstate',drop);let rt;const typing=()=>R&&d.activeElement&&d.activeElement.matches('.bkr input[data-i]');addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{if(R&&!busy&&!typing())lay()},150)});
const scope=()=>R?R.b:Q('#book');
d.addEventListener('change',e=>{const k=e.target.dataset&&e.target.dataset.k;if(!k)return;const t=ticks();t[k]=e.target.checked?1:0;LS.set('bk-ticks',JSON.stringify(t));const s=scope();if(s)score(s)});
d.addEventListener('input',e=>{const n=e.target;if(!n.dataset||!n.dataset.i)return;const v=jget('bk-vals'),c=n.closest('.bk-calc');v[n.dataset.i]=n.value;if(c.dataset.calc==='keep'){const g=k=>Math.max(0,parseFloat(Q('[data-i="'+k+'"]',c).value)||0);v.keep_=Math.round((g('p')-g('c')-g('s')-g('f'))*100)/100}LS.set('bk-vals',JSON.stringify(v));const s=scope();if(s)calc(s);if(R){const p=n.closest('.bkp');if(p)size(p)}});
d.addEventListener('focusout',e=>{if(R&&e.target.matches&&e.target.matches('.bkr input[data-i]'))setTimeout(()=>{if(R&&!busy&&!typing()&&(R.s.clientWidth!==R.lw||R.s.clientHeight!==R.lh))lay()},250)});
d.addEventListener('click',e=>{const b=e.target.closest('.bk-q button');if(!b)return;const x=b.closest('.bk-q'),q=jget('bk-quiz');if(q[x.dataset.q])return;q[x.dataset.q]=b.dataset.v;LS.set('bk-quiz',JSON.stringify(q));const s=scope();if(s){quiz(s);score(s)}if(R){const p=x.closest('.bkp');if(p)size(p,1)}});
if(Q('#book'))hyd(Q('#book'));
d.addEventListener('keydown',e=>{if(!R||e.altKey||e.metaKey||e.ctrlKey)return;const k=e.key;if(k==='Escape'){shut();return}if(e.target.type==='range'||e.target.type==='number')return;if(k==='ArrowRight'||k==='PageDown'){e.preventDefault();step(true)}else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();step(false)}else if(k==='Home')go(1);else if(k==='End')go(max())});
d.querySelectorAll('a[data-book]').forEach(a=>{const warm=()=>get().catch(()=>0);a.addEventListener('pointerenter',warm,{once:true});a.addEventListener('touchstart',warm,{once:true,passive:true});
a.addEventListener('click',async e=>{if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();if(R)return;try{await get();const p=+LS.get('bk-page')||1;if(!R)open(Math.min(p,total()))}catch(_){location.href='/book/'}})})})();
