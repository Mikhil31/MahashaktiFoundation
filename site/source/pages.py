"""Every page other than the home page. build.py calls write(). Temple text is read straight from mahashakti-website-content.md, so change it there."""
import re,json,math,html
from PIL import Image
from content import T,REG
e=lambda s:html.escape(s,quote=False)
ORDER=[i for _,ids in REG for i in ids if i in T]
PAGES=[i for i in ORDER if T[i].get('at')]                                      # Mahishasuramardini has no page until the client names the temple
LINKS=[('yatra.html','The yatra'),('temples.html','Temples'),('give.html','Give'),('about.html','About'),('contact.html','Contact')]
def header(page=''):
    a=''.join(f'<a href="{u}"{" aria-current=page" if u==page or (u=="temples.html" and page[:-5] in T) else ""}>{n}</a>' for u,n in LINKS)
    return f'''<header class="nav{"" if page=="index.html" else " solid"}"><div class="navin"><nav aria-label="Main">{a}</nav><a class="logo" href="index.html"><img src="img/logo-dark.svg" alt="Mahashakti Foundation (R), home" width="1915" height="520"></a><a class="btn gold" href="register.html">Register<span class="more-w"> your interest</span></a>
<details class="menu"><summary aria-label="Menu"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary><div><a href="index.html">Home</a>{a}<a href="register.html">Register your interest</a></div></details></div></header>'''
def footer():
    t=''.join(f'<li><a href="{i+".html" if i in PAGES else "temples.html"}">{e(T[i]["n"])}</a></li>' for i in ORDER)
    return f'''<footer><div class="foot"><div class="fcall"><p class="soon">Opening shortly</p><p class="fbig">Pancha Punya <em>Yatra</em></p><p>Free food, free cottage and free travel, by bus.</p><a class="btn gold" href="register.html">Register your interest</a></div>
<nav class="ftemples" aria-label="Temples"><h2>The temples</h2><ul>{t}</ul></nav>
<div class="fbase"><a href="index.html"><img src="img/logo-dark.svg" alt="Mahashakti Foundation (R), home" width="1915" height="520" loading="lazy"></a><p>Mahashakti Foundation is not connected with the temple trusts, shrine boards or government bodies that manage these temples.</p><p class="fend">{"".join(f'<a class="fabout" href="{u}">{n}</a>' for u,n in LINKS if u!="temples.html")}<a class="fcred" href="credits.html">Credits</a></p></div></div></footer>'''
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Sanskrit&family=Mukta:wght@400;500&display=swap">'
def page(name,title,desc,main,extra=''):
    open('site/'+name,'w',encoding='utf-8').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Mahashakti Foundation (R)</title><meta name="description" content="{html.escape(desc)}">
<meta name="color-scheme" content="only light"><meta name="darkreader-lock"><meta name="theme-color" content="#3A0506">
<link rel="icon" href="img/icons/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="img/icons/apple-touch-icon.png">{FONTS}<link rel="stylesheet" href="style.css"><script>document.documentElement.classList.add('js')</script></head><body class="sub">
{header(name)}
<main>{main}</main>
{footer()}
<script src="buttons.js" defer></script><script src="site.js" defer></script>{extra}</body></html>''')
def img(f,alt,lazy=True,cls=''):
    w,h=Image.open(f'site/img/photos/{f}').size
    return f'<img{f" class={cls}" if cls else ""} src="img/photos/{f}" alt="{html.escape(alt)}" width="{w}" height="{h}"'+(' loading="lazy" decoding="async">' if lazy else ' fetchpriority="high">')
def top(eyebrow,h1,lede,pic,act=''):
    return f'<section class="phero"><div class="shell"><div><p class="soon">{eyebrow}</p><h1>{h1}</h1><p>{lede}</p>{act}</div>{pic}</div></section>'
def india(d):
    """The state on the map of India, drawn the same way as in the cards (see fill() in drive.js)."""
    I=json.loads(open('site/india.js',encoding='utf-8').read().split('=',1)[1].strip().rstrip(';')); K=math.cos(math.radians(22)); Z=300/(29.5*K); x=(d['at'][0]-68)*K*Z; y=(37.3-d['at'][1])*Z
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',I[d['st']])]; X,Y=n[::2],n[1::2]; bw,bh=max(X)-min(X),max(Y)-min(Y); v=max(bw*1.5,bh*1.75,62); cx,cy=(max(X)+min(X))/2,(max(Y)+min(Y))/2; r=v/46
    P=lambda k,on:f'<path d="{I[k]}" fill="{"#f2a273" if on else "#fbfaf5"}" stroke="{"#b0441c" if on else "#c3cdd1"}" stroke-width="{v/130 if on else v/260:.2f}"/>'
    return f'<svg class="pmap" viewBox="{cx-v/2:.1f} {cy-v*.33:.1f} {v:.1f} {v*.66:.1f}" role="img" aria-label="{html.escape(d["n"])} on the map of {html.escape(d["st"])}">'+''.join(P(k,0) for k in I if k!=d['st'])+P(d['st'],1)+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*1.7:.2f}" fill="#fff"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="#580608"/></svg>'
def approved():
    """name in the content file -> title, description, heading, paragraphs, labelled notes"""
    md=open('mahashakti-website-content.md',encoding='utf-8').read(); out={}
    for part in re.split(r'\n## 3\.\d+ ',md.split('\n# 3. Temples')[1].split('\n# 4.')[0])[1:]:
        name,rest=part.split('\n',1); meta,body=rest.split('\n### ',1); head,body=body.split('\n',1)
        paras=[p.strip() for p in body.split('\n\n') if p.strip() and not p.startswith('---') and not p.startswith('>')]
        fmt=lambda s:re.sub(r'\*([^*]+)\*',r'<em>\1</em>',e(s).replace("'",'’'))
        out[name.strip()]=dict(title=re.search(r'Page title:\*\* (.*?) \|',meta)[1],desc=re.search(r'Description:\*\* (.*)',meta)[1],head=head.strip(),text=[fmt(p) for p in paras if not p.startswith('**')],notes=[(m[1],fmt(m[2])) for p in paras if (m:=re.match(r'\*\*(.+?):\*\* (.*)',p,re.S))])
    return out
CTA='<section class="sec cta"><div class="shell"><h2 class="rise">{}</h2><p class="rise">{}</p><a class="btn rise" href="{}">{}</a></div></section>'
def ways(cls=''):
    W=[('A room','Have one built in the name of your family or a friend.'),('Food and stay','Sponsor a day of meals and stay for pilgrims.'),('Pooja and homa','Sponsor a pooja, homa or havan.')]
    return W
def form():
    F=dict(name=('Full name','autocomplete="name"','Enter your name'),phone=('Phone number','type="tel" inputmode="numeric" autocomplete="tel-national"','Enter a 10-digit phone number'),city=('City','autocomplete="address-level2"','Enter your city'),age=('Age','inputmode="numeric"','Enter your age in years'),people=('Number of people','inputmode="numeric"','Enter how many people will travel, including you'))
    f=''.join(f'<div class="f"><label for="{k}">{l}</label><input id="{k}" name="{k}" data-label="{l}" {a} required aria-describedby="{k}-e"><p class="err" id="{k}-e" hidden>{m}</p></div>' for k,(l,a,m) in F.items())
    return f'<form class="form" data-subject="I would like to join the Pancha Punya Yatra (Mahashakti Foundation)" novalidate><div class="fields">{f}</div><div class="gact"><button class="btn">Register your interest</button><p class="gnote">This opens WhatsApp with your details filled in. It’s free, and it doesn’t book a seat.</p></div><p class="msg" role="status" tabindex="-1" hidden></p></form>'
def ask():
    """The form on the Contact page. Links such as contact.html?about=room choose the subject."""
    I=[('name','Full name','autocomplete="name"','Enter your name'),('phone','Phone number','type="tel" inputmode="numeric" autocomplete="tel-national"','Enter a 10-digit phone number')]
    f=''.join(f'<div class="f"><label for="{k}">{l}</label><input id="{k}" name="{k}" data-label="{l}" {a} required aria-describedby="{k}-e"><p class="err" id="{k}-e" hidden>{m}</p></div>' for k,l,a,m in I)
    o=''.join(f'<option data-key="{k}">{t}</option>' for k,t in (('yatra','The yatra'),('room','Giving a room'),('food','Giving food and stay'),('pooja','Giving a pooja or homa'),('other','Something else')))
    return f'<form class="form askform" data-subject="Message from the Mahashakti Foundation website" novalidate><h2>Send us a message</h2><div class="fields">{f}<div class="f wide"><label for="about">What is it about?</label><select id="about" name="about" data-label="About" required aria-describedby="about-e"><option value="">Choose one</option>{o}</select><p class="err" id="about-e" hidden>Choose what your message is about</p></div><div class="f wide"><label for="message">Your message (optional)</label><textarea id="message" name="message" data-label="Message" rows="4"></textarea></div></div><div class="gact"><button class="btn">Send on WhatsApp</button><p class="gnote">This opens WhatsApp with your message filled in.</p></div><p class="msg" role="status" tabindex="-1" hidden></p></form>'
FORMS='<script src="forms.js" defer></script>'
def faq(Q): return ''.join(f'<details><summary>{q}<i aria-hidden="true"></i></summary><div class="ans"><p>{a}</p></div></details>' for q,a in Q)
def write(JOIN,SIR,cr):
    A=approved(); reg=CTA.format('Come with us','Leave your name, and we’ll get in touch when the dates, starting city and route are decided.','register.html','Register your interest')
    # the yatra
    reach=[('kamakhya','The shrine is inside a cave, down narrow and steep stone steps.'),('vaishno-devi','The road ends at Katra. The shrine is 12 to 13 km uphill from there.'),('chintpurni','A path and steps lead up to the temple.'),('naina-devi','Steps or a ropeway from the hill road.'),('manasa-devi','Steps or a ropeway up the hill.'),('kanyakumari','About 3,790 km by rail from Katra, at the other end of the country.')]
    rows=''.join(f'<li class="rise"><a href="{i}.html">{img("th/"+T[i]["ph"][0]+".webp","")}<h3>{e(T[i]["n"])}</h3><p>{t}</p></a></li>' for i,t in reach)
    page('yatra.html','The yatra','How the Pancha Punya Yatra works: what is free, how to join and how each temple is reached.',
     top('Opening shortly','Pancha Punya <em>Yatra</em>','A bus pilgrimage to temples of the Goddess. Food, cottage and travel are free. The dates, starting city and route have not been announced yet.',img('road-himachal.avif','A mountain road beside a river in Himachal Pradesh',False),'<a class="btn gold" href="register.html">Register your interest</a>')+JOIN
     +'<section class="sec story"><div class="shell"><h2 class="rise">Why these temples</h2><div class="rise"><p class="lede">Sati, the wife of Shiva, gave up her life at a great sacrifice held by her father, Daksha. Shiva carried her body and danced in grief. Vishnu used his discus to part the body, and the places where the parts fell became Shakti Peethas, seats of the Goddess.</p><p>There is more than one list of them. The lists name 51, 52, 64 or 108 places, and a hymn of Adi Shankara names 18. Some temples on this yatra are on nearly every list. Vaishno Devi is on only some, and Vindhyavasini and Manasa Devi are honoured as Siddha Peethas, where devotees go to have their prayers fulfilled.</p><a class="btn" href="temples.html">See the temples</a></div></div></section>'
     +f'<section class="sec reach"><div class="shell"><h2 class="rise">Where the bus stops and you walk</h2><p class="rise">A bus cannot reach every temple door. This is the last part of the journey.</p><ul>{rows}</ul></div></section>')
    # temples
    cards=''
    for i in ORDER:
        d=T[i]; inner=f'<span class="tpic">{img(d["ph"][0]+".webp",d["alt"])}</span><h2>{e(d["n"]).replace("suramar","sura&shy;mar")}</h2><p class="place">{e(d["pl"])}</p>'
        cards+=f'<li class="rise"><a href="{i}.html">{inner}<p>{e(" ".join(re.split(r"(?<=[.]) "," ".join(d["tx"]))[:2]))}</p></a></li>' if i in PAGES else f'<li class="rise"><div>{inner}<p>{e(re.split(r"(?<=[.]) ",d["tx"][0])[0])} {d.get("note","")}</p></div></li>'
    page('temples.html','The temples','The temples of the Goddess on the Pancha Punya Yatra, from Kamakhya in Assam to Kanyakumari in Tamil Nadu.',
     top('From Assam to the sea','The <em>temples</em>','Kamakhya in the hills of Assam. The flames of Jwalamukhi. Vaishno Devi, high on Trikuta mountain. Kanyakumari, where India meets the sea.',img('kanyakumari-1.webp','Sunrise over the sea at Kanyakumari',False))+f'<section class="sec tgrid"><div class="shell"><ul>{cards}</ul></div></section>'+reg)
    # one page for each temple
    for k,i in enumerate(PAGES):
        d=T[i]; a=A[{'chintpurni':'Maa Chintpurni'}.get(i,d['n'])]; name=a['head'].split(',')[0]; first,*more=a['text']; prev,nxt=PAGES[k-1],PAGES[(k+1)%len(PAGES)]
        notes=''.join(f'<div><h3>{l}</h3><p>{t}</p></div>' for l,t in a['notes'])
        pics=''.join(f'<li class="rise">{img(p+".webp",d["n"]+", photo "+str(n+2))}</li>' for n,p in enumerate(d['ph'][1:]))
        words=name.rsplit(' ',1); h1=f'{e(words[0])} <em>{e(words[1])}</em>' if len(words)>1 else e(name)
        page(f'{i}.html',a['title'],a['desc'],top(e(d['pl']),h1,first,img(d['ph'][0]+'.webp',d['alt'],False))
         +f'<section class="sec temple"><div class="shell"><div class="rise prose">{"".join(f"<p>{p}</p>" for p in more)}{india(d)}</div><div class="rise notes">{notes}</div></div></section>'
         +(f'<section class="sec pics n{len(d["ph"])-1}"><div class="shell"><h2 class="rise">Photos</h2><ul>{pics}</ul></div></section>' if pics else '')
         +f'<nav class="step" aria-label="Other temples"><div class="shell"><a href="{prev}.html"><span>Previous temple</span>{e(T[prev]["n"])}</a><a href="temples.html">All temples</a><a href="{nxt}.html"><span>Next temple</span>{e(T[nxt]["n"])}</a></div></nav>')
    # give
    G=[('A room','give-room.webp','Marble plaques on the wall of a Goddess Chamunda temple in West Bengal, with the names of people who gave towards building it','Have one built in the name of your family or a friend.','Many temples in India carry the names of the people who helped build them: a father, a grandmother, a whole family. A room can carry the name of someone you love in the same way.'),
       ('Food and stay','give-food.webp','Rows of devotees seen from behind, sitting on the ground under a decorated tent and eating prasad together','Sponsor a day of meals and stay for pilgrims.','Annadanam, the gift of food, is one of the oldest ways to give. Everyone sits down, and everyone eats.'),
       ('Pooja and homa','give-homa.webp','People seen from behind, sitting around a large homa fire','Sponsor a pooja, homa or havan.','For a birthday, an anniversary, or in memory of someone. Tell us the occasion when you get in touch.')]
    rows=''.join(f'<article class="gway"><div class="rise">{img(p,a)}</div><div class="rise"><h2>{n}</h2><p class="lede">{t}</p><p>{m}</p><a class="btn" href="contact.html?about={dict(zip(("A room","Food and stay","Pooja and homa"),("room","food","pooja")))[n]}">Talk to us about this</a></div></article>' for n,p,a,t,m in G)
    page('give.html','Give','Give a room, a day of food and stay, or a pooja in the name of someone you love.',
     top('For your family, or a friend','Give in the name of someone you <em>love</em>','The foundation is planning a building for pilgrims. You can help build it, and help run it.',img('giving.avif','A family pours an offering together at a pooja',False))+f'<section class="sec gways"><div class="shell">{rows}</div></section>')
    # contact
    dirs='https://www.google.com/maps/dir/?api=1&amp;destination=277%2FA%2C+1st+Floor%2C+6th+Cross+Road%2C+Near+Madhavan+Park%2C+Jayanagar+1st+Block%2C+Bengaluru%2C+Karnataka+560011'
    page('contact.html','Contact','Call, message or visit Mahashakti Foundation (R) in Jayanagar, Bengaluru.',
     top('Get in touch','Talk to <em>us</em>','Ask about the yatra, about giving, or about bringing your parents. Send us a message, call, or come to the office in Jayanagar, Bengaluru.',ask())
     +f'<section class="sec contact"><div class="shell"><ul class="rise"><li><h2>Call</h2><a href="tel:+919449904569">+91 94499 04569</a></li><li><h2>WhatsApp</h2><a href="https://wa.me/919449904569" target="_blank" rel="noopener">+91 94499 04569</a></li><li><h2>Visit the office</h2><address>#277/A, 1st Floor, 6th Cross, near Madhavan Park, 1st Block, Jayanagar, Bengaluru 560011</address><a class="btn" href="{dirs}" target="_blank" rel="noopener">Get directions</a></li></ul><iframe class="rise" title="Map of the Mahashakti Foundation office, Jayanagar 1st Block, Bengaluru" src="https://www.google.com/maps?q=12.9387148,77.5860902&amp;z=17&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div></section>'+reg,FORMS)
    # about
    page('about.html','About the foundation','Mahashakti Foundation (R), its sister charity Mahashiva Foundation (R), and Sir M. Visvesvaraya, our inspiration and our guru.',
     top('Who we are','About the <em>foundation</em>','Mahashakti Foundation (R) is a registered charity in India. It is starting the Pancha Punya Yatra, a free bus pilgrimage to temples of the Goddess.','<img class="emb" src="img/emblem.svg" alt="The emblem of Mahashakti Foundation: a trident, the eyes of the Goddess and a lotus" width="600" height="600">')
     +f'''<section class="sec why"><div class="shell"><div class="rise">{img("chintpurni-1.webp","Pilgrims praying inside Chintpurni Temple")}</div><div class="rise"><h2>We love to serve</h2><p class="lede">There is a word for it: seva. It means service, given with love and without asking for anything back.</p><p>For many families, a pilgrimage is something they talk about for years. The money isn’t there, or the journey is too much to plan, or there is nobody to go with. So it waits for another year.</p><p>We think a visit to the Goddess shouldn’t have to wait for that. That is why the food, the cottage and the travel on this yatra are free.</p></div></div></section>
<section class="sec care"><div class="shell"><h2 class="rise">What we care about</h2><ul><li class="rise"><h3>Feeding people</h3><p>Annadanam, the gift of food, is one of the oldest forms of giving in our tradition. Food on the yatra is free.</p></li><li class="rise"><h3>A place to rest</h3><p>A long journey is easier when you know where you will sleep. The cottage is free too.</p></li><li class="rise"><h3>Going together</h3><p>On a bus, nobody travels alone. You share the road, the food and the prayers.</p></li><li class="rise"><h3>Being straight with you</h3><p>If a temple has a hard climb, we say so. If something isn’t decided yet, we say that too.</p></li></ul></div></section>
<section class="sec story emblem-words"><div class="shell"><h2 class="rise">The words on our emblem</h2><div class="rise"><p class="sa" lang="sa">या देवी सर्वभूतेषु</p><p class="lede">“The Goddess who is in all beings.”</p><p>The words are from the Devi Mahatmya, a Sanskrit text in praise of the Goddess. If she is in everyone, then looking after a pilgrim is a way of worshipping her. That is how we see this work.</p><p>The trident, the eyes of the Goddess and the lotus on the emblem are hers as well.</p></div></div></section>'''+SIR+'<section class="sec story"><div class="shell"><h2 class="rise">Where we are today</h2><div class="rise"><p class="lede">We are at the beginning. The yatra is opening shortly, and the first bus has not left yet.</p><p>The dates, starting city and route are still being decided. We are also planning a building for pilgrims, with rooms that can be given in the name of someone you love. <a href="give.html">See the ways to give</a>.</p><p>Our sister charity, Mahashiva Foundation (R), runs the same programme for the 12 Jyotirlingas of Lord Shiva.</p></div></div></section>'+reg)
    page('credits.html','Credits','Photo, video, map and model credits.',f'<section class="credits"><h1>Credits</h1><p>The photos, videos, map and bus model on this site come from these people.</p><ul>{cr}</ul></section>')
    page('register.html','Register your interest','Register your interest in the Pancha Punya Yatra.',f'<section class="joinform"><h1>Register your interest</h1><p>The yatra is opening shortly. Leave your details and we’ll get in touch when the dates, starting city and route are decided.</p>{form()}</section>',FORMS)
