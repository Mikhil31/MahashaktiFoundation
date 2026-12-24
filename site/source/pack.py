"""Turns the downloaded photos into web files.  python site/source/pack.py FOLDER   (FOLDER has g/ for ground and road, t/ for temples)"""
import sys,os,glob,numpy as np
from PIL import Image,ImageFilter,ImageOps,ImageEnhance
N=sys.argv[1]; S='site/img/scene/'; P='site/img/photos/'; os.makedirs(P+'th',exist_ok=True)
# a straight piece of real road, edges faded, ends blended so it repeats
im=Image.open(N+'/g/roadA.jpg').convert('RGB'); A=np.array(im).astype(float); W=A.shape[1]
L=A.mean(2); H=A.shape[0]; lo,hi=W//2-330,W//2+330; B=np.array(Image.fromarray(np.clip(L[:,lo:hi],0,255).astype('uint8')).filter(ImageFilter.BoxBlur(14))).astype(float); D=L[:,lo:hi]-B
yy=[];xx=[]
for y in range(0,H-30,30):
    q=np.convolve(D[y:y+30].mean(0),np.ones(9)/9,'same'); q[:60]=q[-60:]=-9; yy.append(y+15); xx.append(lo+q.argmax())
yy,xx=np.array(yy),np.array(xx); ok=abs(xx-np.median(xx))<120
for _ in range(4): c=np.polyfit(yy[ok],xx[ok],2); ok=abs(xx-np.polyval(c,yy))<9
print('centre line',c,ok.sum(),'of',len(yy))
tw=300; hw=262; u=np.linspace(-1,1,tw); out=np.zeros((H,tw,3))      # hw = half the strip in photo pixels: tar, gravel edge and a little grass
for y in range(H):
    x=np.clip(np.polyval(c,y)+u*hw,0,W-2); i=x.astype(int); f=(x-i)[:,None]; out[y]=A[y,i]*(1-f)+A[y,i+1]*f
k=260; f=np.linspace(0,1,k)[:,None,None]; out[:k]=out[:k]*f+out[-k:]*(1-f); out=out[:-k]; h=out.shape[0]
mid=np.abs(u)<.085; per=h/5                                        # paint out the centre line in stretches, so it becomes a dashed line
for y in range(h):
    if (y%per)/per>.46: out[y,mid]=out[y,np.where(mid)[0]+34]
rm=out[:,np.abs(u)<.65].mean((1,2)); rm=np.convolve(np.r_[rm[-120:],rm,rm[:120]],np.ones(121)/121,'same')[120:-120]; out=out*(rm.mean()/rm)[:,None,None]      # even tone, so the repeat does not show
# mud: the tar keeps its real grain, dirt creeps in from both sides and fades unevenly into the ground
rng=np.random.default_rng(4); TW=400; R=.52; sm=lambda v,a,b:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))     # tar half-width is .52 of the strip
def noise(ry,rx,w=TW): z=rng.random((ry,rx)).astype('float32'); z=np.vstack([z,z,z]); return np.array(Image.fromarray(z).resize((w,h*3),Image.BICUBIC))[h:2*h]
fb=lambda ry,rx:sum(noise(ry*2**k,rx*2**k)*.55**k for k in range(4))/sum(.55**k for k in range(4))
v=np.linspace(-1,1,TW); av=np.abs(v)[None]; src=np.clip((v/R*.68+1)/2*(tw-1),0,tw-2); i=src.astype(int); f=(src-i)[None,:,None]; T=out[:,i]*(1-f)+out[:,i+1]*f
g=T.mean(2,keepdims=True); T=((g*.7+T*.3)-118)*1.05+88; T=T*np.array([1.04,1.0,.93])
n1,n2,n3=fb(26,6),fb(60,14),fb(9,3); L1=noise(9,2)*.7+noise(17,2)*.3; L2=noise(7,2)*.7+noise(15,2)*.3      # long, slow waves for the edges
grit=rng.normal(0,1,(h,TW)); grit=np.array(Image.fromarray(np.clip(grit*40+128,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.9))).astype(float)-128
mud=np.array([136,114,82])[None,None]*(.74+.55*n2[...,None])+grit[...,None]*.40; wet=np.array([98,79,55]); mud=mud*(1-.45*sm(n1,.52,.7)[...,None])+wet*(.45*sm(n1,.52,.7)[...,None])
edge=sm(av+(L1-.5)*.20+(n1-.5)*.07,R-.17,R+.05)[...,None]                                                          # how far the dirt covers the tar edge
track=np.exp(-((av-.25)/.07)**2); film=np.clip(.10+.55*sm(n3,.45,.72)*(.35+.65*sm(av,.05,R))+.16*track*n1,0,.62)[...,None]   # dust and tyre marks on the tar
O=T*(1-film)+mud*film*1.0; O=O*(1-edge)+mud*edge
al=1-sm(av+(L2-.5)*.05,R-.05,R+.09)      # only the tar and its dirty rim: drive.js paints the soft dirt beside it
r=Image.fromarray(np.dstack([np.clip(O,0,255),al*255]).astype('uint8')); r=r.resize((280,round(h*280*R/(tw*.68/2*2)*.98)),Image.LANCZOS); r.save(S+'road.webp',quality=84); print(r.size)
def ground(n,f,flip=False,rot=True,box=None):
    im=Image.open(f'{N}/{f}').convert('RGB'); im=ImageEnhance.Color(im).enhance(.62) if n=='fields' else im; im=ImageOps.flip(im) if flip else im; w,h=im.size
    im.resize((2200,round(2200*h/w)),Image.LANCZOS).save(f'{S}{n}.avif',quality=50)
    if rot: s=w/2.7; y=int((h-s)*.4); q=im.crop((0,y,w,int(y+s))).rotate(90,expand=True)
    else: s=h/2.7; x=int((w-s)*.45); q=im.crop((x,0,int(x+s),h))
    q.resize((850,2295),Image.LANCZOS).save(f'{S}{n}-s.avif',quality=46)
ground('pine1','air/45full.jpg'); ground('pine2','g/pine46.jpg'); ground('pine3','g/pine49.jpg'); ground('fields','g/fields.jpg'); ground('grove','g/grove.jpg'); # the shore: mostly sand, with the sea only at the very end where the road stops
im=ImageOps.flip(Image.open(N+'/g/beach.jpg').convert('RGB')); w,h=im.size; sand=im.crop((0,int(h*.02),w,int(h*.34))); q=sand.height; B=Image.new('RGB',(w,q*4)); [B.paste(ImageOps.flip(sand) if k%2 else sand,(0,q*k)) for k in range(4)]; h2=B.height
B.crop((w//2-int(h2*.36),0,w//2+int(h2*.36),h2)).resize((1900,round(1900/.72)),Image.LANCZOS).save(S+'beach.avif',quality=46); B.crop((w//2-int(h2*.12),0,w//2+int(h2*.12),h2)).resize((720,3000),Image.LANCZOS).save(S+'beach-s.avif',quality=44)
im.crop((0,int(h*.33),w,int(h*.86))).resize((2200,round(2200*h*.53/w)),Image.LANCZOS).save(S+'sea.avif',quality=50); im.crop((int(w*.1),int(h*.33),int(w*.62),int(h*.86))).resize((1000,round(1000*h*.53/(w*.52))),Image.LANCZOS).save(S+'sea-s.avif',quality=48)
for f in glob.glob(N+'/t/*.jpg'):
    n=os.path.basename(f)[:-4]; im=ImageOps.exif_transpose(Image.open(f)).convert('RGB'); q=ImageOps.fit(im,(150,110),Image.LANCZOS); q.save(P+'th/'+n+'.webp',quality=72); im.thumbnail((1200,1200)); im.save(P+n+'.webp',quality=76)
for n in('vaishno-devi/vaishno-devi-1','vaishno-devi/vaishno-devi-2','vaishno-devi/vaishno-devi-4','kanyakumari/kanyakumari-1','kanyakumari/kanyakumari-2','kamakhya/kamakhya-4'):
    im=Image.open(f'images/{n}.jpg').convert('RGB'); n=n.split('/')[1]; ImageOps.fit(im,(150,110),Image.LANCZOS).save(P+'th/'+n+'.webp',quality=72); im.thumbnail((1200,1200)); im.save(P+n+'.webp',quality=76)
