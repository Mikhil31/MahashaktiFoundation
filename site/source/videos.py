"""Makes the landing film and the sea video, with the still picture shown before each one loads. Needs ffmpeg.
python site/source/videos.py            all four videos        python site/source/videos.py route      only names starting with route
Clips (Pexels License). Landing, in order: pexels.com/video/3939524 (Kolkata), 30152883 (road, Himachal Pradesh), 5126105 (Haridwar), 29563752 (Jwalamukhi), 4419452 (Kanyakumari).
Sea: pexels.com/video/4226164, turned upside down so the sand is at the top. The end of each video fades into its start, so it loops."""
import sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
X,HOLD=.8,4.2                                                    # seconds of cross-fade, and seconds from one shot to the next. drive.js uses the same 4.2 for the place names
SHOTS=[('3939524',.3,.50,'eq=brightness=-.02:saturation=1.05'),('30152883',.4,.66,'eq=brightness=-.02:contrast=1.06:saturation=1.05,colorbalance=rm=.05:bm=-.05'),('5126105',30,.50,'eq=brightness=-.05:saturation=.95,colorbalance=rm=.05:bm=-.06'),
       ('29563752',1.2,.46,'eq=brightness=-.06:saturation=1.0,colorbalance=rm=.06:bm=-.07'),('4419452',1,.70,'eq=brightness=-.05:saturation=.95,colorbalance=rm=.08:rh=.05:bm=-.08:bh=-.06')]   # clip, start, centre of the phone crop, colour
TEAL='huesaturation=hue=14:saturation=.12:colors=g+c,eq=brightness=.03:contrast=1.04'       # a little bluer, like the beach photo
def run(inputs,graph,out,crf,still):
    subprocess.run(['ffmpeg','-v','error','-y',*inputs,'-filter_complex',graph,'-map','[o]','-an','-c:v','libx264','-preset','medium','-crf',str(crf),'-threads','2','-movflags','+faststart',f'site/video/{out}.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'site/video/{out}.mp4','-frames:v','1',f'site/video/{out}.png'],check=True)
    Image.open(f'site/video/{out}.png').convert('RGB').save(f'site/img/{still}.avif',quality=60); os.remove(f'site/video/{out}.png'); print(out,'done')
def route(phone):
    g='';n=len(SHOTS); inp=[]
    for i,(f,t,cx,col) in enumerate(SHOTS+SHOTS[:1]):                  # the first shot again at the end, so the loop closes
        inp+=['-ss',str(t if i<n else t),'-t',str(HOLD+X+.1),'-i',f'originals/route/{f}.mp4']
        crop=f"crop=ih*.52:ih:'min(max(iw*{cx}-ih*.26,0),iw-ih*.52)':0,scale=600:1154" if phone else 'crop=iw:iw*9/16,scale=1440:810'
        g+=f'[{i}]fps=24,setpts=PTS-STARTPTS,{crop},setsar=1,{col},format=yuv420p[s{i}];'
    last='s0'
    for i in range(1,n+1): g+=f'[{last}][s{i}]xfade=duration={X}:offset={HOLD*i:.2f}[x{i}];'; last=f'x{i}'
    g+=f'[{last}]trim={X}:{HOLD*n+X},setpts=PTS-STARTPTS[o]'
    run(inp,g,'route-s' if phone else 'route',30 if phone else 29,'hero/route-s' if phone else 'hero/route')
def sea(phone):
    t,x=11.5,1.5; crop='crop=iw*.48:ih*.7:iw*.4:ih*.3,scale=780:640' if phone else 'crop=iw:ih*.7:0:ih*.3,scale=1600:630'
    run(['-i','originals/sea-pexels-4226164.mp4'],f'[0]fps=24,hflip,vflip,{crop},hqdn3d=2:2:5:5,{TEAL},split[a][b];[a]trim={x}:{t},setpts=PTS-STARTPTS[a1];[b]trim=0:{x},setpts=PTS-STARTPTS[b1];[a1][b1]xfade=duration={x}:offset={t-2*x},format=yuv420p[o]','sea-s' if phone else 'sea',30 if phone else 29,'scene/sea-s' if phone else 'scene/sea')
JOBS={'route':(route,0),'route-s':(route,1),'sea':(sea,0),'sea-s':(sea,1)}
with ThreadPoolExecutor(2) as e: list(e.map(lambda n:JOBS[n][0](JOBS[n][1]),[n for n in JOBS if n.startswith(tuple(sys.argv[1:]) or '')]))
