/* The book as a PDF for an email address. Opens a small dialog from any link with data-pdf, and runs the forms on the page.
   Without JavaScript the same form posts to /api/book and lands on /book/pdf/. */
(()=>{const d=document,V='4',KEY='bk-pdf',PDF='/downloads/websites-that-sell.pdf',NAME='Websites That Sell by Fazal bin Mahmood.pdf',t0=Date.now();let dlg=null,opener=null,n=0;
const got=()=>{try{return localStorage.getItem(KEY)}catch(e){return null}},keep=()=>{try{localStorage.setItem(KEY,'1')}catch(e){}};
const css=()=>{if(!d.querySelector('link[href*="/assets/lead.css"]')){const l=d.createElement('link');l.rel='stylesheet';l.href='/assets/lead.css?v='+V;d.head.append(l)}};
const form=()=>{const id='ld-e'+(++n);return `<form class="ld-form" action="/api/book" method="post" novalidate><label class="sr" for="${id}">Your email address</label>
<div class="ld-row"><input id="${id}" name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" placeholder="you@yourstore.com" required><button type="submit">Get the PDF</button></div>
<input class="ld-hp" name="company" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">
<p class="ld-err" role="alert" hidden></p><p class="ld-fine">It downloads right away. I may email you about the book and my work. No spam. <a href="/privacy/">Privacy</a></p></form>`};
const done=(url,fresh)=>`<div class="ld-done" tabindex="-1"><svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="22"/><path d="M14 24.5l7 7 13-14"/></svg><h3>Your PDF is ready</h3>
<p>${fresh?'The download has started. If it did not, use the button.':'Use the button to download it again.'}</p><a class="ld-dl" href="${url}" download="${NAME}">Download the PDF</a>
<p class="ld-next">Want me to look at your store? <a href="/free-audit/">Get a free 15 minute audit</a></p></div>`;
function finish(f,url,fresh){keep();if(fresh&&window.fzCount)fzCount('book_sent');d.querySelectorAll('.ld-form').forEach(x=>{const me=x===f;x.outerHTML=done(url,fresh&&me)});
if(fresh){const a=d.createElement('a');a.href=url;a.download=NAME;a.hidden=true;d.body.append(a);a.click();a.remove()}
const k=(dlg&&dlg.open?dlg:d).querySelector('.ld-done');if(k)k.focus({preventScroll:true})}
const fail=(f,t)=>{const e=f.querySelector('.ld-err'),i=f.email,b=f.querySelector('button');e.textContent=t;e.hidden=false;i.setAttribute('aria-invalid','true');b.disabled=false;b.textContent='Get the PDF';f.classList.remove('busy');i.focus()};
d.addEventListener('submit',async e=>{const f=e.target;if(!f.matches||!f.matches('.ld-form'))return;e.preventDefault();if(f.classList.contains('busy'))return;
const email=f.email.value.trim(),b=f.querySelector('button');if(!/^[^\s<>@]+@[^\s<>@]+\.[^\s<>@]+$/.test(email))return fail(f,'Enter an email like name@example.com.');
f.classList.add('busy');b.disabled=true;b.textContent='One moment';f.querySelector('.ld-err').hidden=true;f.email.removeAttribute('aria-invalid');
let url=PDF;try{const c=new AbortController,tm=setTimeout(()=>c.abort(),9000);const r=await fetch('/api/book',{method:'POST',headers:{'content-type':'application/json'},signal:c.signal,body:JSON.stringify({email,company:f.company.value,source:location.pathname,startedAt:t0})});clearTimeout(tm);
const j=await r.json().catch(()=>null);if(j&&j.ok===false&&(r.status===400||r.status===429))return fail(f,j.error||'Please check your email address.');if(j&&j.url)url=j.url}catch(_){/* our problem, not the reader's: still hand over the book */}
finish(f,url,true)});
d.addEventListener('input',e=>{const f=e.target.closest&&e.target.closest('.ld-form');if(f){f.querySelector('.ld-err').hidden=true;e.target.removeAttribute('aria-invalid')}});
function build(){css();dlg=d.createElement('dialog');dlg.className='ld';dlg.setAttribute('aria-labelledby','ld-t');
dlg.innerHTML=`<button class="ld-x" type="button" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
<div class="ld-art"><img src="/assets/booklet-websites-that-sell-600.webp" width="600" height="675" alt=""></div>
<div class="ld-body"><p class="ld-eye">Free PDF</p><h2 id="ld-t">Take the book with you</h2>
<ul class="ld-list"><li>The whole book, to print or read offline</li><li>Worksheets for your own numbers</li><li>A score sheet for your store</li></ul>
<div class="ld-slot">${got()?done(PDF,false):form()}</div></div>`;
d.body.append(dlg);dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.closest('.ld-x'))dlg.close()});
dlg.addEventListener('keydown',e=>e.stopPropagation());
dlg.addEventListener('close',()=>{d.documentElement.classList.remove('ld-open');if(opener&&opener.focus)opener.focus({preventScroll:true})})}
d.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[data-pdf]');if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;if(!window.HTMLDialogElement)return;
e.preventDefault();opener=a;if(!dlg)build();if(dlg.open)return;if(window.fzCount)fzCount('book_open');dlg.showModal();d.documentElement.classList.add('ld-open');const i=dlg.querySelector('input[type=email]');if(i&&matchMedia('(hover:hover)').matches)i.focus()});
if(got())d.querySelectorAll('.ld-form').forEach(f=>f.outerHTML=done(PDF,false));
})();
