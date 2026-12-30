"""Every page other than the home page. build.py calls write(). Temple text is read straight from mahashakti-website-content.md, so change it there."""
import re,json,math,html
from PIL import Image
from content import T,REG
e=lambda s:html.escape(s,quote=False)
ORDER=[i for _,ids in REG for i in ids if i in T]
PAGES=[i for i in ORDER if T[i].get('at')]                                      # Mahishasuramardini has no page until the client names the temple
LINKS=[('index.html','The ashrams'),('temples.html','The 12 temples'),('yatra.html','The yatra'),('about.html','About'),('contact.html','Contact')]
PETAL='<svg viewBox="0 0 24 40" aria-hidden="true"><path d="M12 40C2 28 1 14 12 0c11 14 10 28 0 40Z" fill="currentColor"/></svg>'
def links(page): return ''.join(f'<a href="{u}"{" aria-current=page" if u==page or (u=="temples.html" and page[:-5] in T) else ""}>{n}</a>' for u,n in LINKS)
def header(page=''):
    a=links(page)
    return f"""<header class="nav{"" if page=="index.html" else " solid"}"><div class="navin"><nav aria-label="Main">{a}</nav><a class="logo" href="index.html"><img src="img/logo-dark.svg" alt="Mahashakti Foundation (R), home" width="1915" height="520"></a><a class="btn gold" href="give.html">Donate</a></div></header>
<div class="drop" id="drop"><nav aria-label="Menu" inert>{a}<a href="give.html">Ways to give</a></nav><button type="button" class="tab" aria-expanded="false" aria-controls="drop"><span class="petals" aria-hidden="true">{"".join(f"<i>{PETAL}</i>" for _ in range(9))}</span><span class="tab-t">Menu</span></button></div>"""
BAR='<div class="dbar"><a class="btn gold" href="give.html">Donate</a></div>'
def footer():
    t=''.join(f'<li><a href="{i+".html" if i in PAGES else "temples.html"}">{e(T[i]["n"])}</a></li>' for i in ORDER)+'<li><a href="temples.html">Hinglaj Mata</a></li>'
    return f"""<footer><div class="foot"><div class="fcall"><p class="soon">12 temples, 12 ashrams</p><p class="fbig">Help build the <em>ashrams</em></p><p>For the land, the buildings and the food.</p><a class="btn gold" href="give.html">Donate</a></div>
<nav class="ftemples" aria-label="The 12 temples"><h2>The 12 temples</h2><ul>{t}</ul></nav>
<div class="fbase"><a href="index.html"><img src="img/logo-dark.svg" alt="Mahashakti Foundation (R), home" width="1915" height="520" loading="lazy"></a><p>Mahashakti Foundation is not connected with the temple trusts, shrine boards or government bodies that manage these temples.</p><p class="fend">{"".join(f'<a class="fabout" href="{u}">{n}</a>' for u,n in LINKS if u not in ("temples.html","index.html"))}<a class="fcred" href="credits.html">Credits</a></p></div></div></footer>"""
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Tiro+Devanagari+Sanskrit&family=Mukta:wght@400;500&display=swap">'
def head(name,title,desc,cls):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)+" | " if title else ""}Mahashakti Foundation (R)</title><meta name="description" content="{html.escape(desc)}">
<meta name="color-scheme" content="only light"><meta name="darkreader-lock"><meta name="theme-color" content="{"#3A0506" if cls=="home" else "#3A0506"}">
<link rel="icon" href="img/icons/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="img/icons/apple-touch-icon.png">{FONTS}<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="ashram.css"><script>document.documentElement.classList.add('js')</script></head><body class="{cls}">
{header(name)}
"""
def page(name,title,desc,main,extra=''):
    bar='' if name in ('give.html','contact.html','register.html') else BAR      # these pages already have the giving buttons or a form
    open('site/'+name,'w',encoding='utf-8').write(head(name,title,desc,'sub')+f"""<main>{main}</main>
{footer()}{bar}
<script src="buttons.js" defer></script><script src="site.js" defer></script>{extra}</body></html>""")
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
MAPID={}
def india_all():
    """Every state once, hidden, so the maps in the home page panels can reuse them."""
    I=json.loads(open('site/india.js',encoding='utf-8').read().split('=',1)[1].strip().rstrip(';')); MAPID.update({k:f'st{n}' for n,k in enumerate(I)})
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><g id="st">'+''.join(f'<path id="{MAPID[k]}" d="{p}" vector-effect="non-scaling-stroke"/>' for k,p in I.items())+'</g></defs></svg>'
def india_use(d):
    s=india(d) if d.get('at') else india({**d,'at':(0,0)}); a=s[:s.index('>')+1]; dot=s[s.index('<circle'):] if d.get('at') else '</svg>'
    if not d.get('at'): a=a.replace(f'{html.escape(d["n"])} on the map of {html.escape(d["st"])}',f'Map of {html.escape(d["st"])}')
    return f'<p class="side-m">{a}<use href="#st" fill="#fbfaf5" stroke="#c3cdd1" stroke-width=".8"/><use href="#{MAPID[d["st"]]}" fill="#f2a273" stroke="#b0441c" stroke-width="1.4"/>{dot}<span>{e(d["st"])}</span></p>'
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
    W=[('room','Build a room','In the name of your family or a friend.'),('food','Food and stay','Pay towards one day’s meals and stay.'),('pooja','Pooja, homa or havan','Have one done at an ashram.')]
    return W
def form():
    F=dict(name=('Full name','autocomplete="name"','Enter your name'),phone=('Phone number','type="tel" inputmode="numeric" autocomplete="tel-national"','Enter a 10-digit phone number'),city=('City','autocomplete="address-level2"','Enter your city'),age=('Age','inputmode="numeric"','Enter your age in years'),people=('Number of people','inputmode="numeric"','Enter how many people will travel, including you'))
    f=''.join(f'<div class="f"><label for="{k}">{l}</label><input id="{k}" name="{k}" data-label="{l}" {a} required aria-describedby="{k}-e"><p class="err" id="{k}-e" hidden>{m}</p></div>' for k,(l,a,m) in F.items())
    return f'<form class="form" data-subject="I would like to join the Pancha Punya Yatra (Mahashakti Foundation)" novalidate><div class="fields">{f}</div><div class="gact"><button class="btn">Register your interest</button><p class="gnote">This opens WhatsApp with your details filled in. It’s free, and it doesn’t book a seat.</p></div><p class="msg" role="status" tabindex="-1" hidden></p></form>'
def ask():
    """The form on the Contact page. Links such as contact.html?about=room choose the subject."""
    I=[('name','Full name','autocomplete="name"','Enter your name'),('phone','Phone number','type="tel" inputmode="numeric" autocomplete="tel-national"','Enter a 10-digit phone number')]
    f=''.join(f'<div class="f"><label for="{k}">{l}</label><input id="{k}" name="{k}" data-label="{l}" {a} required aria-describedby="{k}-e"><p class="err" id="{k}-e" hidden>{m}</p></div>' for k,l,a,m in I)
    o=''.join(f'<option data-key="{k}">{t}</option>' for k,t in (('yatra','The yatra'),('room','Building a room'),('food','Donating food and stay'),('pooja','A pooja, homa or havan'),('other','Something else')))
    return f'<form class="form askform" data-subject="Message from the Mahashakti Foundation website" novalidate><h2>Send us a message</h2><div class="fields">{f}<div class="f wide"><label for="about">What is it about?</label><select id="about" name="about" data-label="About" required aria-describedby="about-e"><option value="">Choose one</option>{o}</select><p class="err" id="about-e" hidden>Choose what your message is about</p></div><div class="f wide"><label for="message">Your message (optional)</label><textarea id="message" name="message" data-label="Message" rows="4"></textarea></div></div><div class="gact"><button class="btn">Send on WhatsApp</button><p class="gnote">This opens WhatsApp with your message filled in.</p></div><p class="msg" role="status" tabindex="-1" hidden></p></form>'
FORMS='<script src="forms.js" defer></script>'
def faq(Q): return ''.join(f'<details><summary>{q}<i aria-hidden="true"></i></summary><div class="ans"><p>{a}</p></div></details>' for q,a in Q)
def write(JOIN,SIR,cr):
    A=approved(); reg=CTA.format('Pancha Punya Yatra','A free pilgrimage to these temples. Leave your number and we’ll tell you when the dates and route are announced.','register.html','Register your interest')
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
    cards+='<li class="rise"><div><span class="tpic"><img src="img/photos/hinglaj-1.webp" alt="Pilgrims outside the cave temple of Hinglaj Mata" width="1200" height="900" loading="lazy" decoding="async"></span><h2>Hinglaj Mata</h2><p class="place">Balochistan, Pakistan</p><p>The temple is in a cave in Hingol National Park. It is one of the 51 Shakti Peethas.</p></div></li>'
    page('temples.html','The 12 temples','The 12 temples of the Goddess near which Mahashakti Foundation (R) plans to build an ashram.',
     top('Where the ashrams will be','The 12 <em>temples</em>','We plan to build an ashram 10 to 15 km from each of these temples. Food and stay will be free.',img('kanyakumari-1.webp','Sunrise over the sea at Kanyakumari',False))+f'<section class="sec tgrid"><div class="shell"><ul>{cards}</ul></div></section>'+reg)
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
    G=[('room','Build a room','room.webp','A white cottage with a red tiled roof and a veranda','Have a room built at an ashram in the name of your family or a friend.'),
       ('food','Food and stay','give-food.webp','Rows of devotees seen from behind, sitting on the ground under a decorated tent and eating prasad together','Pay towards one day’s meals and stay at an ashram. Each one is planned to feed 30,000 people a day, three times a day.'),
       ('pooja','Pooja, homa or havan','give-homa.webp','People seen from behind, sitting around a large homa fire','Have one done at an ashram, for a birthday, an anniversary or in memory of someone.')]
    rows=''.join(f'<article class="gway"><div class="rise">{img(p,a)}</div><div class="rise"><h2>{n}</h2><p>{t}</p><a class="btn" href="contact.html?about={k}">Ask about this</a></div></article>' for k,n,p,a,t in G)
    page('give.html','Donate','Donate a room, a day of food and stay, or a pooja at the ashrams planned by Mahashakti Foundation (R).',
     top('For the ashrams','<em>Donate</em>','Your money will go towards buying land, building the ashrams and feeding the people who stay there. You can’t pay on the website yet. Send us a message and we’ll reply with the details.',img('giving.avif','A family pours an offering together at a pooja',False))+f'<section class="sec gways"><div class="shell">{rows}</div></section>')
    # contact
    dirs='https://www.google.com/maps/dir/?api=1&amp;destination=277%2FA%2C+1st+Floor%2C+6th+Cross+Road%2C+Near+Madhavan+Park%2C+Jayanagar+1st+Block%2C+Bengaluru%2C+Karnataka+560011'
    page('contact.html','Contact','Call, message or visit Mahashakti Foundation (R) in Jayanagar, Bengaluru.',
     top('Get in touch','Talk to <em>us</em>','Call us, send a message, or come to the office in Jayanagar, Bengaluru.',ask())
     +f'<section class="sec contact"><div class="shell"><ul class="rise"><li><h2>Call</h2><a href="tel:+919449904569">+91 94499 04569</a></li><li><h2>WhatsApp</h2><a href="https://wa.me/919449904569" target="_blank" rel="noopener">+91 94499 04569</a></li><li><h2>Visit the office</h2><address>#277/A, 1st Floor, 6th Cross, near Madhavan Park, 1st Block, Jayanagar, Bengaluru 560011</address><a class="btn" href="{dirs}" target="_blank" rel="noopener">Get directions</a></li></ul><iframe class="rise" title="Map of the Mahashakti Foundation office, Jayanagar 1st Block, Bengaluru" src="https://www.google.com/maps?q=12.9387148,77.5860902&amp;z=17&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div></section>'+reg,FORMS)
    # about
    page('about.html','About the foundation','Mahashakti Foundation (R), its sister charity Mahashiva Foundation (R), and Sir M. Visvesvaraya, our inspiration and our guru.',
     top('Who we are','About the <em>foundation</em>','Mahashakti Foundation (R) is a registered charity in India. It plans to build 12 ashrams near 12 Shakti temples, with free food and stay.','<img class="emb" src="img/emblem.svg" alt="The emblem of Mahashakti Foundation: a trident, the eyes of the Goddess and a lotus" width="600" height="600">')
     +f'''<section class="sec why"><div class="shell"><div class="rise">{img("chintpurni-1.webp","Pilgrims praying inside Chintpurni Temple")}</div><div class="rise"><h2>Why we are doing this</h2><p>Many families want to visit these temples and cannot afford the journey, or have nobody to go with. At the ashrams they will not pay for food or for a place to sleep.</p><p>The Pancha Punya Yatra, our pilgrimage to the temples, will be free as well.</p></div></div></section>
<section class="sec care"><div class="shell"><h2 class="rise">What each ashram will have</h2><ul><li class="rise"><h3>30 acres</h3><p>Within 10 to 15 km of the temple.</p></li><li class="rise"><h3>A community kitchen</h3><p>Three free meals a day for 30,000 people.</p></li><li class="rise"><h3>Cottages and rest halls</h3><p>Free for everyone who stays.</p></li><li class="rise"><h3>A place for prayer</h3><p>For pooja, homa and havan.</p></li></ul></div></section>
<section class="sec story emblem-words"><div class="shell"><h2 class="rise">The words on our emblem</h2><div class="rise"><p class="sa" lang="sa">या देवी सर्वभूतेषु</p><p class="lede">“The Goddess who is in all beings.”</p><p>The words are from the Devi Mahatmya, a Sanskrit text in praise of the Goddess. The emblem also shows her trident, her eyes and a lotus.</p></div></div></section>'''+SIR+'<section class="sec story"><div class="shell"><h2 class="rise">Where we are today</h2><div class="rise"><p>We are still planning the ashrams. We have not bought any land yet. The dates and route of the yatra have not been announced.</p><p>Our sister charity, Mahashiva Foundation (R), is planning the same for the 12 Jyotirlingas of Lord Shiva.</p></div></div></section>'+reg)
    page('credits.html','Credits','Photo, video, map and model credits.',f'<section class="credits"><h1>Credits</h1><p>The photos and maps on this site come from these people. None of them shows an ashram of ours.</p><ul>{cr}</ul></section>')
    page('register.html','Register your interest','Register your interest in the Pancha Punya Yatra.',f'<section class="joinform"><h1>Register your interest</h1><p>The yatra is opening shortly. Leave your details and we’ll get in touch when the dates, starting city and route are decided.</p>{form()}</section>',FORMS)
