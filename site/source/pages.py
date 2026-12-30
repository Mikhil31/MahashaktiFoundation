"""Every page other than the home page. build.py calls write(). Temple text is read straight from mahashakti-website-content.md, so change it there."""
import re,json,math,html
from PIL import Image
from content import T,REG,ASHRAMS
e=lambda s:html.escape(s,quote=False)
ORDER=[i for _,ids in REG for i in ids if i in T]
PAGES=ORDER+['hinglaj']; D={**T,'hinglaj':{**ASHRAMS['hinglaj'],'ph':['hinglaj-1']}}      # Mahishasuramardini's page tells her story only: the client has not named the temple
LINKS=[('index.html','The ashrams'),('temples.html','The 12 temples'),('yatra.html','The yatra'),('about.html','About'),('contact.html','Contact')]
PETAL='<svg viewBox="0 0 24 40" aria-hidden="true"><path d="M12 40C2 28 1 14 12 0c11 14 10 28 0 40Z" fill="currentColor"/></svg>'
def links(page): return ''.join(f'<a href="{u}"{" aria-current=page" if u==page or (u=="temples.html" and page[:-5] in T) else ""}>{n}</a>' for u,n in LINKS)
def header(page=''):
    a=links(page)
    return f"""<header class="nav{"" if page=="index.html" else " solid"}"><div class="navin"><nav aria-label="Main">{a}</nav><a class="logo" href="index.html"><img src="img/logo-dark.svg" alt="Mahashakti Foundation (R), home" width="1915" height="520"></a><a class="btn gold" href="give.html">Donate</a></div></header>
<div class="drop" id="drop"><nav aria-label="Menu" inert>{a}<a href="give.html">Ways to give</a></nav><button type="button" class="tab" aria-expanded="false" aria-controls="drop"><span class="petals" aria-hidden="true">{"".join(f"<i>{PETAL}</i>" for _ in range(9))}</span><span class="tab-t">Menu</span></button></div>"""
BAR='<div class="dbar"><a class="btn gold" href="give.html">Donate</a></div>'
def footer():
    t=''.join(f'<li><a href="{i+".html" if i in PAGES else "temples.html"}">{e(T[i]["n"])}</a></li>' for i in ORDER)+'<li><a href="hinglaj.html">Hinglaj Mata</a></li>'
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
def top(eyebrow,h1,lede,pic,act='',right='',alt=''):
    """The top of every page but the home page: one large photo with the words over it."""
    return f'<section class="bh{" duo" if right else ""}"><picture><source media="(max-width:767.98px)" srcset="img/top/{pic}-s.avif"><img src="img/top/{pic}.avif" alt="{html.escape(alt)}" width="2000" height="1125" fetchpriority="high"></picture><div class="shell"><div class="bh-t"><p class="soon">{eyebrow}</p><h1>{h1}</h1><p>{lede}</p>{act}</div>{right}</div></section>'
def rows(L): return '<dl class="rows">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in L)+'</dl>'
def pcards(L): return '<ul class="pc">'+''.join(f'<li class="rise"><img src="img/{f}" alt="{html.escape(a)}" width="{w}" height="{h}" loading="lazy" decoding="async"><div><h3>{t}</h3><p>{x}</p></div></li>' for f,a,w,h,t,x in L)+'</ul>'
WILL=[("ashram/c-fields.avif",'Green fields and a pond from the air',900,600,'30 acres of land','Near each temple, 10 to 15 km away. The kitchen, cottages and halls will all be built on it.'),
("ashram/c-people.avif",'Hundreds of people eating together in rows at the Golden Temple in Amritsar',900,600,'A community kitchen','Three free meals a day for 30,000 people. It will run like the langar at a gurudwara.'),
('ashram/house.avif','A low house with a tiled roof behind a garden',1300,885,'Cottages and rest halls','A free place to sleep for people who come to see the temple.'),
('photos/give-homa.webp','People sitting around a large homa fire',1126,845,'A place for pooja and homa','For prayer, pooja, homa and havan, and spiritual programmes.')]
def steps(h,L,btn=''): return f'<section class="sec join"><div class="shell"><h2 class="rise">{h}</h2><ol>'+''.join(f'<li class="rise"><h3>{a}</h3><p>{b}</p></li>' for a,b in L)+f'</ol>{btn}</div></section>'
def asks(h,p,btn,Q): return f'<section class="sec ask dawnbg"><picture class="askbg" aria-hidden="true"><source media="(max-width:767.98px)" srcset="img/ashram/mist-s.avif"><img src="img/ashram/mist.avif" alt="" width="2200" height="1360" loading="lazy" decoding="async"></picture><div class="shell"><div class="aside rise"><h2>{h}</h2><p>{p}</p>{btn}</div><div class="rise panel">{faq(Q)}</div></div></section>'
WHY='<section class="sec story"><div class="shell"><h2 class="rise">Why these temples</h2><div class="rise"><p class="lede">Sati, the wife of Shiva, gave up her life at a great sacrifice held by her father, Daksha. Shiva carried her body and danced in grief. Vishnu used his discus to part the body, and the places where the parts fell became Shakti Peethas, seats of the Goddess.</p><p>There is more than one list of them. The lists name 51, 52, 64 or 108 places, and a hymn of Adi Shankara names 18. Kamakhya, Kalighat, Jwalamukhi and Hinglaj are among the 51.</p><p>Vaishno Devi is counted among the 108. Vindhyavasini and Manasa Devi are honoured as Siddha Peethas, where devotees go to have their prayers fulfilled.</p>{}</div></div></section>'
def place_map(d):
    if d.get('at'): return india(d)
    if not d.get('st'): return ''
    s=india({**d,'at':(0,0)}); return s[:s.index('<circle')]+'</svg>'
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
    W=[('room','Build a room','Have a room built at an ashram in the name of your family or a friend.'),('food','Food and stay','Pay towards one day’s meals and stay for the people who come.'),('pooja','Pooja, homa or havan','Have a pooja, homa or havan done at an ashram.')]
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
    reach=[('kamakhya','The shrine is inside a cave, down narrow and steep stone steps.'),('vaishno-devi','The road ends at Katra. The shrine is 12 to 13 km uphill from there, on foot, by pony or palki, or by helicopter to Sanjichhat.'),('chintpurni','A path and steps lead up to the temple.'),('naina-devi','Steps or a ropeway from the hill road.'),('manasa-devi','Steps or a ropeway up the hill from Haridwar.'),('jwalamukhi','A short climb with steps from the bazaar.')]
    rws=''.join(f'<li class="rise"><a href="{i}.html">{img("th/"+T[i]["ph"][0]+".webp","")}<h3>{e(T[i]["n"])}</h3><p>{t}</p></a></li>' for i,t in reach)
    page('yatra.html','The yatra','How the Pancha Punya Yatra works: what is free, how to join and how each temple is reached.',
     top('Opening shortly','Pancha Punya <em>Yatra</em>','A free pilgrimage to the 12 temples of the Goddess. The dates, the starting city and the route have not been announced yet.','yatra','<a class="btn gold" href="register.html">Register your interest</a>',alt='Clouds over a dark forested hillside near Vaishno Devi')
     +'<section class="sec care"><div class="shell"><h2 class="rise">What is free</h2><ul class="three"><li class="rise"><h3>Food</h3><p>All your meals on the yatra.</p></li><li class="rise"><h3>Cottage</h3><p>A place to stay each night.</p></li><li class="rise"><h3>Travel</h3><p>The journey from temple to temple. Most of it will be by bus.</p></li></ul></div></section>'
     +JOIN+WHY.format('<a class="btn" href="temples.html">See the 12 temples</a>')
     +f'<section class="sec reach"><div class="shell"><h2 class="rise">The last part of the way</h2><p class="rise">Vehicles can’t go up to every temple door. At these six there are steps, a climb or a ropeway.</p><ul>{rws}</ul></div></section>'
     +asks('Questions about the yatra','If yours isn’t here, send us a message.','<a class="btn" href="contact.html?about=yatra">Ask about the yatra</a>',[
      ('When does it start?','The dates have not been announced. Leave your number on the <a href="register.html">register page</a> and we’ll get in touch when they are.'),
      ('Does registering book me a seat?','No. It tells us that you are interested, so we can contact you. It is free, and you can change your mind.'),
      ('How will we travel?','Mostly by bus. No bus goes up to Vaishno Devi, so we are planning that part by flight and helicopter.'),
      ('Which temples will we visit?','The plan covers 12 temples of the Goddess, from Kamakhya in Assam to Kanyakumari in Tamil Nadu. The route has not been decided. <a href="temples.html">Read about each temple</a>'),
      ('Is there a lot of walking?','At some temples, yes. Kamakhya has narrow, steep steps, and the climb at Vaishno Devi is 12 to 13 km each way if you walk. Naina Devi and Manasa Devi have a ropeway. If you have knee, heart or breathing trouble, ask your doctor before you join.')]))
    # temples
    more='<i class="more">See details<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i>'
    cards=''.join(f'<li><a href="{i}.html"><i class="tp"><img src="img/ashram/p-{i}.avif" alt="" width="720" height="576" loading="lazy" decoding="async"></i><span><b>{e(D[i]["n"]).replace("suramar","sura&shy;mar")}</b>{e(D[i]["pl"])}<small>{e(re.split(r"(?<=[.]) ",D[i]["tx"][0])[0])}</small>{more}</span></a></li>' for i in PAGES)
    page('temples.html','The 12 temples','The 12 temples of the Goddess near which Mahashakti Foundation (R) plans to build an ashram.',
     top('Where the ashrams will be','The 12 <em>temples</em>','We plan to build an ashram 10 to 15 km from each of these temples. Food and stay will be free. Choose a temple to read its story, its festivals and how to get there.','temples',alt='The domes of Kamakhya Temple with a tall trident in front')
     +f'<section class="ring flat done"><div class="ring-bg" aria-hidden="true"><picture><source media="(max-width:767.98px)" srcset="img/ashram/brass-s.avif"><img src="img/ashram/brass.avif" alt="" width="2200" height="1360" loading="lazy" decoding="async"></picture></div><div class="ring-in"><ul>{cards}</ul></div></section>'+WHY.format('')+reg)
    # one page for each temple
    for k,i in enumerate(PAGES):
        d=D[i]; prev,nxt=PAGES[k-1],PAGES[(k+1)%len(PAGES)]
        if i=='hinglaj': a=dict(title='Hinglaj Mata Temple, Balochistan',desc='Hinglaj Mata, a cave temple of the Goddess in Balochistan, Pakistan: its story and its yearly pilgrimage.',head='Hinglaj Mata, Balochistan',text=[e(d['tx'][0]),'Hinglaj is one of the 51 Shakti Peethas. It is also called Hinglaj Devi. Local Muslims respect the shrine too, and call it Nani Mandir.'],notes=[('The pilgrimage','The Hinglaj Yatra, held every year, is one of the largest Hindu pilgrimages in Pakistan.'),('On the way','Pilgrims stop at Chandragup, a mud volcano, to make a wish, and bathe in the Hingol river.')])
        else: a=A[{'chintpurni':'Maa Chintpurni'}.get(i,d['n'])]
        name=a['head'].split(',')[0]; first,*rest=a['text']
        if i=='mahishasuramardini': rest+=['The scene has been carved in stone for many centuries. One well-known carving is in the 7th-century cave at Mahabalipuram in Tamil Nadu, shown here.']
        notes=''.join(f'<div class="rise"><h3>{l}</h3><p>{t}</p></div>' for l,t in a['notes'] if '[TBD]' not in t)
        facts=[*d.get('f',[])]+([(d['go'][0],d['go'][1])] if d.get('go') and i!='kanyakumari' else [])
        pics=''.join(f'<li class="rise">{img(p+".webp",d["n"]+", photo "+str(n+2))}</li>' for n,p in enumerate(d['ph'][1:]))
        words=name.rsplit(' ',1); h1=f'{e(words[0])} <em>{e(words[1])}</em>' if len(words)>1 else e(name).replace('suramar','sura&shy;mar'); m=place_map(d); plan=d.get('plan') or 'We plan to buy 30 acres 10 to 15 km from this temple and build an ashram there.'
        page(f'{i}.html',a['title'],a['desc'],top(e(d['pl']),h1,first,i,alt=d.get('alt') or d['n'])
         +(f'<section class="fstrip"><dl class="shell">{"".join(f"<div><dt>{e(x)}</dt><dd>{e(y)}</dd></div>" for x,y in facts)}</dl></section>' if facts else '')
         +(f'<section class="sec temple{"" if m else " one"}"><div class="shell"><div class="rise prose"><h2>{"Her story" if i=="mahishasuramardini" else "About the temple"}</h2>{"".join(f"<p>{p}</p>" for p in rest)}</div>'+(f'<div class="rise tmap">{m}<span>{e(d["st"])}</span></div>' if m else '')+'</div></section>' if rest else '')
         +(f'<section class="sec tnotes"><div class="shell"><h2 class="rise">If you are going</h2><div class="tn">{notes}</div></div></section>' if notes else '')
         +(f'<section class="sec pics n{len(d["ph"])-1}"><div class="shell"><h2 class="rise">Photos</h2><ul>{pics}</ul></div></section>' if pics else '')
         +f'<section class="sec will"><div class="shell"><h2 class="rise">The ashram we plan near {e(d["n"]).replace("suramar","sura&shy;mar")}</h2><p class="rise">{e(plan)} It will have these four things. We have not bought the land yet.</p>{pcards(WILL)}</div></section>'
         +f'<nav class="step" aria-label="Other temples"><div class="shell"><a href="{prev}.html"><span>Previous temple</span>{e(D[prev]["n"]).replace("suramar","sura&shy;mar")}</a><a href="temples.html">All 12 temples</a><a href="{nxt}.html"><span>Next temple</span>{e(D[nxt]["n"]).replace("suramar","sura&shy;mar")}</a></div></nav>')
    # give
    G=[('room','Build a room','room.webp','A white cottage with a red tiled roof and a veranda',['Every ashram will have cottages and rest halls where people stay for free. You can have one room built in the name of your family or a friend.','When you write to us, tell us whose name the room should carry.'],[('In the name of','Your family or a friend'),('Used by','People who come to stay'),('They pay','Nothing')],'Ask about a room'),
       ('food','Food and stay','give-food.webp','Rows of devotees seen from behind, sitting on the ground under a decorated tent and eating prasad together',['You can pay towards one day’s food and stay at an ashram. The kitchen will work like a gurudwara’s langar: everyone sits together, eats the same food, and nobody is asked to pay.'],[('Meals','Three a day'),('People','30,000 a day at each ashram'),('Stay','Free cottages and rest halls')],'Ask about food and stay'),
       ('pooja','Pooja, homa or havan','give-homa.webp','People seen from behind, sitting around a large homa fire',['Every ashram will have a place for prayer. You can have a pooja, homa or havan done there as your donation.','Tell us which one you would like and in whose name.'],[('Choose','Pooja, homa or havan'),('Where','At an ashram')],'Ask about a pooja')]
    ways_=''.join(f'<article class="gway" id="{k}"><div class="rise">{img(p,al)}</div><div class="rise"><h2>{n}</h2>{"".join(f"<p>{x}</p>" for x in t)}{rows(r)}<a class="btn" href="contact.html?about={k}">{b}</a></div></article>' for k,n,p,al,t,r,b in G)
    page('give.html','Donate','Donate a room, a day of food and stay, or a pooja at the ashrams planned by Mahashakti Foundation (R).',
     top('For the ashrams','<em>Donate</em>','Help us buy the land, build the ashrams and feed the people who come. You can give a room, a day’s food and stay, or a pooja.','give','<div class="acts"><a class="btn gold" href="contact.html?about=food">Send us a message</a><a class="btn line-b" href="tel:+919449904569">Call +91 94499 04569</a></div>',alt='Hands rolling out dough for rotis on a long table')
     +f'<section class="sec gways"><div class="shell">{ways_}</div></section>'
     +f'<section class="sec will"><div class="shell"><h2 class="rise">What your money will help build</h2><p class="rise">Each of the 12 ashrams will need the same four things. The land comes first.</p>{pcards(WILL)}</div></section>'
     +steps('How to donate',[('Send us a message','Tell us your name, your phone number and what you would like to give. You can also call us.'),('We reply with the details','We’ll tell you the amount and how to pay. You can’t pay on this website yet.'),('You decide','Ask us anything you want to know first. You don’t have to give anything after writing to us.')],'<a class="btn rise" href="contact.html?about=food">Send us a message</a>')
     +asks('Questions about donating','If yours isn’t here, send us a message.','<a class="btn" href="contact.html">Ask us a question</a>',[
      ('Does my money go to the temples?','No. It goes to the ashrams. We are not connected with the temple trusts, shrine boards or government bodies that run the temples. If you want to give to a temple, please give to its own trust.'),
      ('Have you started building?','Not yet. We are still planning, and we have not bought any land. The first step is 30 acres near each of the 12 temples.'),
      ('How much does a room or a day’s food cost?','<a href="contact.html">Send us a message</a> and we’ll tell you.'),
      ('Who will use the ashrams?','Everyone who comes to see the temples. Nobody will pay for food or for a place to sleep.'),
      ('Can I visit you before I give?','Yes. The office is in Jayanagar, Bengaluru. Please call first. <a href="contact.html#office">See the address</a>')]))
    # contact
    dirs='https://www.google.com/maps/dir/?api=1&amp;destination=277%2FA%2C+1st+Floor%2C+6th+Cross+Road%2C+Near+Madhavan+Park%2C+Jayanagar+1st+Block%2C+Bengaluru%2C+Karnataka+560011'
    page('contact.html','Contact','Call, message or visit Mahashakti Foundation (R) in Jayanagar, Bengaluru.',
     top('Get in touch','Contact <em>us</em>','Ask us about the ashrams, a donation or the yatra. Fill in the form and it opens in WhatsApp, ready to send. You can also call us or come to the office.','contact','<div class="acts"><a class="btn gold" href="tel:+919449904569">Call +91 94499 04569</a><a class="btn line-b" href="https://wa.me/919449904569" target="_blank" rel="noopener">Open WhatsApp</a></div>',ask(),alt='Terraced fields on a green hillside')
     +f'<section class="sec contact" id="office"><div class="shell"><ul class="rise"><li><h2>Visit the office</h2><address>#277/A, 1st Floor, 6th Cross, near Madhavan Park, 1st Block, Jayanagar, Bengaluru 560011</address><p>Please call before you come, so that someone is there to meet you.</p><a class="btn" href="{dirs}" target="_blank" rel="noopener">Get directions</a></li><li><h2>Call or WhatsApp</h2><a href="tel:+919449904569">+91 94499 04569</a></li></ul><iframe class="rise" title="Map of the Mahashakti Foundation office, Jayanagar 1st Block, Bengaluru" src="https://www.google.com/maps?q=12.9387148,77.5860902&amp;z=17&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div></section>'
     +asks('Before you write','You may find your answer here.','<a class="btn" href="index.html#questions">See all questions</a>',[
      ('I want to donate. What should I write?','Tell us what you would like to give: a room, a day’s food and stay, or a pooja. We’ll reply with the amount and how to pay. <a href="give.html">See the three ways to donate</a>'),
      ('I want to join the yatra','Use the <a href="register.html">register page</a> instead of this form. It asks for the few extra details we need.'),
      ('Can I stay at an ashram now?','No. The ashrams have not been built yet, and we have not bought the land.'),
      ('I have a question about a temple','We don’t run the temples. For darshan, rooms or poojas at a temple, please contact its own trust or shrine board. <a href="temples.html">Read about the 12 temples</a>')]),FORMS)
    # about
    st=[('Land','Not bought yet'),('Ashrams','Being planned'),('The yatra','Dates not announced'),('Donations','Send us a message')]
    page('about.html','About the foundation','Mahashakti Foundation (R), its sister charity Mahashiva Foundation (R), and Sir M. Visvesvaraya, our inspiration and our guru.',
     top('Who we are','About the <em>foundation</em>','Mahashakti Foundation (R) is a registered charity in India. We plan to build 12 ashrams near 12 Shakti temples, where anyone can eat and stay for free.','about','','<img class="emb" src="img/emblem.svg" alt="The emblem of Mahashakti Foundation: a trident, the eyes of the Goddess and a lotus" width="600" height="600">','Mountains at dawn')
     +f'''<section class="sec why"><div class="shell"><div class="rise">{img("chintpurni-1.webp","Pilgrims praying inside Chintpurni Temple")}</div><div class="rise"><h2>Why we are doing this</h2><p>Many families want to visit these temples and cannot afford the journey, or have nobody to go with. At the ashrams they will not pay for food or for a place to sleep.</p><p>We took the idea for the kitchen from the gurudwaras. In a langar, everyone sits together and eats the same food, and nobody is asked to pay. We want to do the same near each of the 12 temples, three times a day.</p><p>We are also planning a free pilgrimage to the temples, the <a href="yatra.html">Pancha Punya Yatra</a>.</p></div></div></section>
<section class="sec will"><div class="shell"><h2 class="rise">What each ashram will have</h2>{pcards(WILL)}</div></section>
<section class="sec story"><div class="shell"><h2 class="rise">Where we are today</h2><div class="rise"><p>We are at the start. The ashrams are planned but not built, and the first step is to buy the land.</p>{rows(st)}<a class="btn" href="give.html">See how to donate</a></div></div></section>'''+SIR+'''<section class="sec story emblem-words"><div class="shell"><h2 class="rise">The words on our emblem</h2><div class="rise"><p class="sa" lang="sa">या देवी सर्वभूतेषु</p><p class="lede">“The Goddess who is in all beings.”</p><p>The words are from the Devi Mahatmya, a Sanskrit text in praise of the Goddess. The emblem also shows her trident, her eyes and a lotus.</p></div></div></section>
<section class="sec care"><div class="shell"><h2 class="rise">Two foundations, 24 places</h2><ul class="two2"><li class="rise"><h3>Mahashakti Foundation (R)</h3><p>12 ashrams near 12 Shakti temples, for the devotees of the Goddess.</p></li><li class="rise"><h3>Mahashiva Foundation (R)</h3><p>Our sister charity. It is planning the same near the 12 Jyotirlingas of Lord Shiva.</p></li></ul></div></section>''')
    page('credits.html','Credits','Photo, video, map and model credits.',f'<section class="credits"><h1>Credits</h1><p>The photos and maps on this site come from these people. None of them shows an ashram of ours.</p><ul>{cr}</ul></section>')
    page('register.html','Register your interest','Register your interest in the Pancha Punya Yatra.',
     top('Pancha Punya Yatra','Register your <em>interest</em>','Food, cottage and travel are free. Leave your details and we’ll get in touch when the dates, the starting city and the route are decided.','register','',f'<div class="askform">{form()}</div>','The Vivekananda Rock and the Thiruvalluvar statue in the sea at Kanyakumari')
     +steps('What happens next',[('You send your details','The form opens WhatsApp with everything filled in. Press send there.'),('We note your name','It is not a booking, and there is nothing to pay.'),('We call or message you','When the dates, the starting city and the route are decided.')],'<a class="btn rise" href="yatra.html">Read about the yatra</a>'),FORMS)
