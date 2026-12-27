import json, os, shutil, html
from urllib.parse import quote
C=json.load(open('content.json',encoding='utf-8'))
def esc(v):
    if isinstance(v,str): return html.escape(v)
    if isinstance(v,list): return [esc(x) for x in v]
    if isinstance(v,dict): return {k:esc(x) for k,x in v.items()}
    return v
R,C=C,esc(C)
URL=(R['site_url'] or os.getenv('URL','')).rstrip('/')
ADDR=', '.join(x for x in [C['floor'],C['street'],C['city'],C['region']+' '+C['pin']] if x)
CID='https://maps.google.com/maps?cid=6086024730647984028'
DIR='https://www.google.com/maps/dir/?api=1&amp;destination='+quote('Shree Gym, Semnari Road, Ashta, Madhya Pradesh 466116')+'&amp;destination_place_id=ChIJaflGTgDFfDkRnPeDVD_ndVQ'
BTN=f'<a class="btn" href="{DIR}" target="_blank" rel="noopener">Get Directions</a>'
JOIN='<a class="btn" href="/contact/#enquire">Join Now</a>'
MAP=f'<iframe class="map" title="Shree Gym on Google Maps" src="{CID}&amp;z=17&amp;output=embed" loading="lazy" allowfullscreen></iframe>'
def img(i,lazy=True):
    g=C['gallery'][i]; a=f'src="/images/{g["src"]}" alt="{g["alt"]}"'
    if g.get('small'): a+=f' srcset="/images/{g["small"]} 700w, /images/{g["src"]} {g["w"]}w" sizes="(min-width:900px) 50vw, 100vw"'
    if g.get('w'): a+=f' width="{g["w"]}" height="{g["h"]}"'
    return f'<img {a}{" loading=lazy" if lazy else " fetchpriority=high"}>'
def contact():
    o=''
    if C['phone']: o+=f'<a class="btn ghost" href="tel:{C["phone"]}">Call {C["phone"]}</a>'
    if C['whatsapp']: o+=f'<a class="btn ghost" href="https://wa.me/{C["whatsapp"]}">WhatsApp us</a>'
    if C['email']: o+=f'<p><a href="mailto:{C["email"]}">{C["email"]}</a></p>'
    if C['hours']: o+=f'<p><b>Opening hours:</b> {C["hours"]}</p>'
    return o
FORM='''<form id="enquire" name="enquiry" method="POST" data-netlify="true" netlify-honeypot="website">
<h2>Send an enquiry</h2><input type="hidden" name="form-name" value="enquiry">
<p hidden><label>Leave empty <input name="website"></label></p>
<label>Name<input name="name" required maxlength="80" autocomplete="name"></label>
<label>Phone number<input name="phone" type="tel" required pattern="[0-9+ \\-]{10,16}" autocomplete="tel"></label>
<label>Email (optional)<input name="email" type="email" autocomplete="email"></label>
<label>Message<textarea name="message" rows="4" required maxlength="1000"></textarea></label>
<button class="btn">Send enquiry</button><p id="status" role="status"></p></form>'''
def cards():
    return '<div class="grid">'+''.join(f'<article>{img(s["photo"])}<h3>{s["name"]}</h3><p>{s["text"]}</p><a href="/contact/#enquire">Enquire about {s["name"].lower()}</a></article>' for s in C['services'])+'</div>'
def gallery():
    return '<div class="grid">'+''.join(f'<figure><a href="/images/{g["src"]}">{img(i)}</a><figcaption>{g["caption"]}</figcaption></figure>' for i,g in enumerate(C['gallery']))+'</div>'
def plans():
    priced=[p for p in C['plans'] if p['price']]
    if not priced: return '<p class="lead">Contact Us for Membership Details and Pricing.</p>'
    return '<div class="grid">'+''.join(f'<article class="plan"><h3>{p["name"]}</h3><p class="lead">{p["price"]}</p>{JOIN}</article>' for p in priced)+'</div>'
def sec(h,b): return f'<section><h2>{h}</h2>{b}</section>'
FIND=f'<section class="find"><div><h2>Find Us in Ashta</h2><address>Shree Gym<br>{ADDR}</address>{BTN}<p><a href="/contact/">Contact Us</a></p></div>{MAP}</section>'
def head(h,p): return f'<section class="band"><h1>{h}</h1><p>{p}</p></section>'
fac=''.join(f'<li>{f}</li>' for f in C['facilities'])
story=C['story']
PAGES={
'':('Shree Gym Ashta | Gym in Ashta, Madhya Pradesh','Shree Gym on Semnari Road, Ashta. Strength training, cardio and general fitness. See real gym photos, map and directions.',
 f'<section class="hero"><div><h1>Build Strength. Build Confidence. Build Yourself.</h1><p>Your fitness journey starts here. Discover strength training, cardio and general fitness at Shree Gym, Ashta.</p>{JOIN}<a class="btn ghost" href="/gallery/">Explore Our Gym</a></div>{img(0,False)}</section>'
 +sec('About Shree Gym','<p>Shree Gym is a fitness gym on Semnari Road, Ashta, for strength, cardio and general fitness.</p><a href="/about/">More about us</a>')
 +sec('Training',cards())
 +sec('Why choose Shree Gym?','<ul><li>Strength and cardio equipment in one place, as our photos show.</li><li>Located on Semnari Road in Ashta.</li>'+fac+'</ul>')
 +sec('Inside the gym',gallery())+sec('Membership','<p>Ask us about current plans.</p>'+JOIN)+FIND),
'about':('About Shree Gym | Fitness Centre in Ashta','Our approach to strength, cardio and general fitness at Shree Gym, a fitness centre in Ashta.',
 head('About Shree Gym','A local fitness centre on Semnari Road, Ashta.')
 +sec('Our approach','<p>Good fitness comes from steady practice: learn the movement, start with a manageable load and build up over time.</p>')
 +sec('Who it is for','<p>Beginners starting out, regular lifters and anyone who wants to improve their general fitness.</p>')
 +(sec('Our story',f'<p>{story}</p>') if story else '')+sec('Visit',JOIN+BTN)),
'services':('Strength Training and Cardio Gym in Ashta | Shree Gym','Strength training, cardio, general fitness and coaching enquiries at Shree Gym, Ashta.',
 head('Strength, cardio and fitness in Ashta','Choose where you want to start.')+sec('Services',cards())),
'membership':('Gym Membership in Ashta | Shree Gym','Ask about membership plans and pricing at Shree Gym, Semnari Road, Ashta.',
 head('Membership','Tell us your goal and we will share the details.')+sec('Plans',plans()+JOIN)),
'gallery':('Shree Gym Photos | Gym Gallery, Ashta','Real photographs of the training floor, free weights and cardio equipment at Shree Gym, Ashta.',
 head('Gym gallery','Photographs taken inside Shree Gym.')+sec('Photos',gallery())),
'contact':('Contact Shree Gym Ashta | Address, Map and Directions','Find Shree Gym at Semnari Road, Ashta, Madhya Pradesh 466116. Map, directions and enquiry form.',
 f'<section class="find"><div><h1>Contact Us</h1><h2>Shree Gym</h2><address>{ADDR}</address>{BTN}{contact()}<p><a href="{CID}">View on Google Maps</a></p></div>{MAP}</section><section>{FORM}</section>')}
ld={"@context":"https://schema.org","@type":"ExerciseGym","name":R['name'],"address":{"@type":"PostalAddress","streetAddress":', '.join(x for x in [R['floor'],R['street']] if x),"addressLocality":R['city'],"addressRegion":R['region'],"postalCode":R['pin'],"addressCountry":"IN"},"hasMap":CID}
if URL: ld.update(url=URL+'/',image=URL+'/images/'+R['gallery'][0]['src'])
if R['phone']: ld['telephone']=R['phone']
if R['geo_verified']: ld['geo']={"@type":"GeoCoordinates","latitude":R['lat'],"longitude":R['lng']}
if R['opening_hours_schema']: ld['openingHoursSpecification']=R['opening_hours_schema']
if R['social']: ld['sameAs']=R['social']
LD=json.dumps(ld).replace('<','\\u003c')
shutil.rmtree('dist',ignore_errors=True); shutil.copytree('images','dist/images',ignore=shutil.ignore_patterns('*original*'))
NAV=[('','Home'),('about','About'),('services','Services'),('membership','Membership'),('gallery','Gallery'),('contact','Contact Us')]
soc=''.join(f' <a href="{s}">{s.split("//")[-1].split("/")[0]}</a>' for s in C['social'])
def write(path,title,desc,body,cur=None,extra=''):
    nav=''.join(f'<a href="/{s+"/" if s else ""}"{" aria-current=page" if s==cur else ""}>{n}</a>' for s,n in NAV)
    if URL and cur is not None:
        u=URL+'/'+(cur+'/' if cur else '')
        extra+=f'<link rel="canonical" href="{u}"><meta property="og:url" content="{u}"><meta property="og:image" content="{URL}/images/{C["gallery"][0]["src"]}">'
    note=f'<p class="note">{C["announcement"]}</p>' if C['announcement'] else ''
    foot=f'<footer><b>Shree Gym</b><br>{ADDR}<nav>{nav}</nav>{contact()}{soc}<p>&copy; 2026 Shree Gym</p></footer>'
    os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,'w',encoding='utf-8').write(f'<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta name="twitter:card" content="summary_large_image">{extra}<link rel="icon" href="/favicon.svg"><link rel="stylesheet" href="/styles.css"><script type="application/ld+json">{LD}</script><script src="/site.js" defer data-ga="{C["ga4_id"]}"></script></head><body><header><a class="brand" href="/"><i></i>Shree Gym</a><nav aria-label="Main">{nav}</nav></header>{note}<main>{body}</main>{foot}</body></html>')
for s,(t,d,b) in PAGES.items(): write(f'dist/{s+"/" if s else ""}index.html',t,d,b,s)
write('dist/404.html','Page not found | Shree Gym','This page does not exist.',head('Page not found','<a href="/">Go to the homepage</a>'),extra='<meta name="robots" content="noindex">')
def put(n,s): open('dist/'+n,'w').write(s)
put('styles.css',open('base.css').read()+'''header{position:sticky;top:0;z-index:9}nav{flex-wrap:wrap}h1{font-size:clamp(2.8rem,6vw,5rem)}
.band{background:var(--wall);color:var(--led)}.grid{grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr))}
article img{aspect-ratio:4/3;object-fit:cover;width:100%;margin-bottom:.8rem}.lead{font-size:1.5rem;font-weight:600}
.note{margin:0;padding:.6rem 4vw;background:var(--sign);color:#1c1d1f}
form{max-width:34rem}label{display:block;margin-bottom:.8rem}input,textarea{display:block;width:100%;padding:.7rem;font:inherit;border:1px solid #888;background:var(--bg);color:var(--ink)}
button{font:inherit;cursor:pointer}@media(max-width:600px){header{position:static}}''')
put('site.js','''const f=document.getElementById('enquire');
if(f)f.addEventListener('submit',async e=>{e.preventDefault();const s=document.getElementById('status'),b=f.querySelector('button');b.disabled=true;s.textContent='Sending…';
try{const r=await fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f))});if(!r.ok)throw 0;f.reset();s.textContent='Enquiry sent. Thank you.'}
catch{s.textContent='Your enquiry was not sent. Please try again or visit the gym.'}b.disabled=false});
const ga=document.querySelector('script[data-ga]').dataset.ga;
if(ga){const t=document.createElement('script');t.src='https://www.googletagmanager.com/gtag/js?id='+ga;document.head.append(t);window.dataLayer=[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date);gtag('config',ga)}''')
put('favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" fill="#1c1d1f"/><path d="M5 8h22L16 26z" fill="none" stroke="#f4d21f" stroke-width="3"/></svg>')
put('robots.txt','User-agent: *\nAllow: /\n'+(f'Sitemap: {URL}/sitemap.xml\n' if URL else ''))
if URL: put('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}/{s+"/" if s else ""}</loc></url>' for s in PAGES)+'</urlset>')
