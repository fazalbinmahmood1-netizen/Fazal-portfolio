/* The free audit form: name, email, website and budget, then the calendar in the same card.
   The request is saved first (/api/leads), so it is never lost if the visitor does not pick a time.
   The calendar (Cal.com) loads only after the form is sent. Its address comes from data-cal on the form. */
(()=>{const d=document,f=d.querySelector('.au-form');if(!f)return;
const card=f.closest('.au-card'),box=card.querySelector('.au-next'),msg=f.querySelector('.au-status'),btn=f.querySelector('button'),label=btn.textContent,t0=Date.now(),count=(e,l)=>window.fzCount&&window.fzCount(e,l);
let id=crypto.randomUUID?crypto.randomUUID():String(t0)+Math.random(),busy=false,last='';f.noValidate=true;
const site=v=>{if(!v)return'';const u=new URL(/^[a-z][a-z\d+.-]*:/i.test(v)?v:'https://'+v);if(!/^https?:$/.test(u.protocol)||!u.hostname.includes('.')||u.username||u.password)throw 0;return u.href};
const rules={name:v=>v.length<2?'Please enter your name.':'',email:v=>/^[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+$/.test(v)?'':'Enter an email like name@example.com.',website:v=>{if(!v)return'Enter your website, like yourstore.com.';try{site(v);return''}catch(_){return'Enter a website like yourstore.com.'}},budget:v=>v?'':'Choose a range, or “Not sure yet”.'};
const check=c=>{const t=rules[c.name](c.value.trim()),e=d.getElementById(c.id+'-e');e.textContent=t;t?c.setAttribute('aria-invalid','true'):c.removeAttribute('aria-invalid');return!t};
const fields=Object.keys(rules).map(n=>f.elements[n]);
f.addEventListener('input',e=>{if(e.target.hasAttribute('aria-invalid'))check(e.target)});
f.addEventListener('change',()=>count('audit_start'),{once:true});
f.addEventListener('focusout',e=>{if(rules[e.target.name]&&e.target.value)check(e.target)});
const el=(t,c,x)=>{const n=d.createElement(t);if(c)n.className=c;if(x)n.textContent=x;return n};
function calendar(b){const link=f.dataset.cal,wrap=el('div','au-cal');wrap.id='au-cal';box.append(wrap);wrap.append(el('p','au-load','Loading the calendar'));
const direct=()=>{if(wrap.querySelector('iframe'))return;wrap.textContent='';const p=el('p','au-load'),a=el('a','btn','Open the calendar');a.href='https://cal.com/'+link+'?name='+encodeURIComponent(b.name)+'&email='+encodeURIComponent(b.email);a.target='_blank';a.rel='noopener';p.append(a);wrap.append(p)};
/* official Cal.com inline embed */
(function(C,A,L){const p=(a,r)=>a.q.push(r);C.Cal=C.Cal||function(){const cal=C.Cal,ar=arguments;if(!cal.loaded){cal.ns={};cal.q=cal.q||[];const s=d.head.appendChild(d.createElement('script'));s.src=A;s.onerror=direct;cal.loaded=true}if(ar[0]===L){const api=function(){p(api,arguments)},ns=ar[1];api.q=api.q||[];if(typeof ns==='string'){cal.ns[ns]=cal.ns[ns]||api;p(cal.ns[ns],ar);p(cal,['initNamespace',ns])}else p(cal,ar);return}p(cal,ar)}})(window,'https://app.cal.com/embed/embed.js','init');
Cal('init',{origin:'https://cal.com'});let booked=false;const done=()=>{if(booked)return;booked=true;count('call_booked')};
Cal('on',{action:'bookingSuccessful',callback:done});Cal('on',{action:'bookingSuccessfulV2',callback:done});Cal('on',{action:'linkReady',callback:()=>{const l=wrap.querySelector('.au-load');l&&l.remove()}});
Cal('inline',{elementOrSelector:'#au-cal',calLink:link,config:{name:b.name,email:b.email,theme:'light',layout:'month_view'}});
Cal('ui',{theme:'light',hideEventTypeDetails:true,cssVarsPerTheme:{light:{'cal-brand':'#1c1917'}}});
setTimeout(direct,12000);count('calendar_shown')}
function next(b,ref){f.hidden=true;const head=card.querySelector('.au-head');if(head)head.hidden=true;card.classList.add('sent');box.hidden=false;box.textContent='';
const first=b.name.split(/\s+/)[0],h=el('h2','',f.dataset.cal?'Now pick your time':'Thank you, '+first);h.tabIndex=-1;
box.append(el('p','au-tick',f.dataset.cal?'Step 2 of 2 · Your details are saved':'Your request is saved'),h);
if(f.dataset.cal){box.append(el('p','au-sub','Times are shown in your own time zone. You get an email with the meeting link.'));calendar(b)}
else box.append(el('p','au-sub','I will email you at '+b.email+' within one business day to agree a time for your call.'),el('p','au-ref','Your reference: '+ref));
h.focus({preventScroll:true});const top=card.getBoundingClientRect().top+scrollY-90;scrollTo({top:Math.max(0,top),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
f.addEventListener('submit',async e=>{e.preventDefault();if(busy)return;const bad=fields.filter(c=>!check(c));if(bad.length){bad[0].focus();return}
const b={name:f.elements.name.value.trim(),email:f.elements.email.value.trim(),website:site(f.elements.website.value.trim()),budget:f.elements.budget.value,service:f.dataset.page,website_confirm:f.elements.website_confirm.value,consent:true};
const now=JSON.stringify(b);if(last&&now!==last)id=crypto.randomUUID?crypto.randomUUID():String(Date.now())+Math.random();last=now;
busy=true;btn.disabled=true;btn.textContent='One moment';msg.textContent='';const c=new AbortController,tm=setTimeout(()=>c.abort(),20000);
try{const r=await fetch('/api/leads',{method:'POST',headers:{'content-type':'application/json'},signal:c.signal,body:JSON.stringify({...b,startedAt:t0,submissionId:id})}),j=await r.json().catch(()=>({}));
if(!r.ok||j.ok!==true)throw new Error(j.error||'Your request could not be saved. Please try again.');count('audit_sent');next(b,j.requestId||'')}
catch(x){msg.textContent=x.name==='AbortError'||x instanceof TypeError?'I could not save your request. Your details are still here. Try again, or email info@xylosolutions.com.':x.message}
finally{clearTimeout(tm);busy=false;btn.disabled=false;btn.textContent=label}});
})();
