/* Free calculators at /tools/. Same math as the book. Numbers are kept on this device only, and shared with the book. */
(()=>{const d=document,c=d.querySelector('.tl-calc');if(!c)return;
const LS={get(k){try{return JSON.parse(localStorage.getItem(k)||'{}')}catch(e){return{}}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const fm=x=>!isFinite(x)?'0':Math.abs(x)>=100?Math.round(x).toLocaleString('en-US'):x.toFixed(2),pc=x=>!isFinite(x)?'0%':(Math.abs(x)<10?Math.round(x*10)/10:Math.round(x))+'%',n0=x=>Math.round(x).toLocaleString('en-US');
const TYP=[.07,.46,.46],ins=[...c.querySelectorAll('[data-i]')],def={};ins.forEach(n=>def[n.dataset.i]=n.value);
const o=(k,t)=>{const x=c.querySelector('[data-o="'+k+'"]');if(x&&x.textContent!==t)x.textContent=t};
function run(save){const v=LS.get('bk-vals'),g={};ins.forEach(n=>{const k=n.dataset.i;if(!save&&v[k]!=null&&v[k]!=='')n.value=v[k];g[k]=Math.max(0,parseFloat(n.value)||0);if(save)v[k]=n.value});
let say='';switch(c.dataset.calc){
case'roas':{const k=g.p-g.c-g.s-g.f;o('keep',fm(k));o('margin',g.p?pc(k/g.p*100):'0%');o('cpa',fm(Math.max(0,k)));o('roas',k>0?(g.p/k).toFixed(2):'None');if(save&&k>0)v.keep_=String(Math.round(k*100)/100);
say=k>0?`You keep ${fm(k)} from each ${fm(g.p)} order before ads. Below a ROAS of ${(g.p/k).toFixed(2)} your ads lose money.`:'You lose money on every order before ads. Fix the price or the costs first.';break}
case'cpc':{const x=g.cr/100*g.keep_;o('cpc',fm(x));o('cpc2',fm((g.cr+1)/100*g.keep_));o('cpa',fm(g.keep_));say=`One visitor is worth ${fm(x)} to you. Pay more than that for a click and you lose money on the first order.`;break}
case'discount':{const cut=g.p*g.d/100,k=g.keep_-cut;o('dkeep',fm(k));o('dmore',k>0?pc((g.keep_/k-1)*100):'No way back');o('dper',k>0?n0(100*g.keep_/k):'None');
say=k>0?`A ${pc(g.d)} discount takes ${fm(cut)} out of the ${fm(g.keep_)} you keep. You need ${pc((g.keep_/k-1)*100)} more orders to earn the same money.`:'This discount is bigger than what you keep. You lose money on every order.';break}
case'leak':{const r=[g.fv?g.fa/g.fv:0,g.fa?g.fc/g.fa:0,g.fc?g.fo/g.fc:0];r.forEach((x,j)=>o('l'+(j+1),pc(x*100)));o('conv',g.fv?pc(g.fo/g.fv*100):'0%');let w=0;r.forEach((x,j)=>{if(x/TYP[j]<r[w]/TYP[w])w=j});
const bad=g.fa>g.fv||g.fc>g.fa||g.fo>g.fc,ok=r.every((x,j)=>x>=TYP[j]);c.querySelectorAll('[data-st]').forEach((s,j)=>s.classList.toggle('worst',!bad&&!ok&&j===w));
say=bad?'Check your numbers. Each step should be smaller than the one before.':ok?'Every step is at or above the usual level. Your next win is more of the right visitors.':['Your biggest drop is before the cart. Start with the product page.','Your biggest drop is between cart and checkout. Start with the cart.','Your biggest drop is inside the checkout. Start there.'][w];break}
case'test':{const p=Math.min(1,g.cr/100),dl=p*g.lift/100,n=dl?16*p*(1-p)/(dl*dl):0,m=g.fv?2*n/g.fv:0;o('tn',n0(n));o('tt',n0(2*n));o('tm',!n||!g.fv?'0 days':m>=24?Math.round(m/12)+' years':m>=1.5?Math.round(m*10)/10+' months':Math.max(1,Math.round(m*30))+' days');
say=!n||!g.fv?'Type in your visitors, how many buy and the lift you hope for.':m<=2?'Your store can run this test. Choose the end date before you start.':m<=6?'Possible, but slow. Test a bigger change to get an answer sooner.':'This test is too slow for your store. Fix clear problems and compare before and after.';break}
case'value':{const rr=Math.min(100,g.rr),x=g.keep_*(1+rr/100*g.xo);o('lv',fm(x));o('lv1',fm(g.keep_));o('lv2',fm(x-g.keep_));o('cac',fm(x));say=`${n0(rr)} of 100 customers come back, so each new customer is worth ${fm(x)} in the first year, not ${fm(g.keep_)}.`;break}}
o('say',say);if(save)LS.set('bk-vals',v)}
c.addEventListener('input',e=>{if(e.target.matches('[data-i]'))run(true)});
c.addEventListener('focusin',e=>{if(e.target.matches('[data-i]'))try{e.target.select()}catch(x){}});
const rs=c.querySelector('[data-reset]');if(rs)rs.addEventListener('click',()=>{ins.forEach(n=>n.value=def[n.dataset.i]);run(true)});
run(false)})();
