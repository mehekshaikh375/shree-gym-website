const f=document.getElementById('enquire');
if(f)f.addEventListener('submit',async e=>{e.preventDefault();const s=document.getElementById('status'),b=f.querySelector('button');b.disabled=true;s.textContent='Sending…';
try{const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f))});if(!r.ok)throw 0;f.reset();s.textContent='Enquiry sent. Thank you.'}
catch{s.textContent='Your enquiry was not sent. Please try again or visit the gym.'}b.disabled=false});
const ga=document.querySelector('script[data-ga]').dataset.ga;
if(ga){const t=document.createElement('script');t.src='https://www.googletagmanager.com/gtag/js?id='+ga;document.head.append(t);window.dataLayer=[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date);gtag('config',ga)}