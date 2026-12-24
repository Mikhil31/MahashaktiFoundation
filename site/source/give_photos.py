# Makes the meal and homa photos on the Give page. Run from the project folder.
import numpy as np, cv2, sys
P=r'originals/give/'
g=cv2.imread('originals/give/food-gita-prasad.jpg').astype(np.float32)/255
# lift shadows on luminance, keep highlights
Y=cv2.GaussianBlur(g.max(2),(0,0),25); gain=np.clip((0.62/(Y+.22)),1,1.8); g2=1-np.exp(-1.35*g*gain[...,None]); g2=np.clip(g2/ (1-np.exp(-2.2)),0,1)
g2=cv2.bilateralFilter((g2*255).astype(np.uint8),7,22,5)
food=g2[60:1080, 200:1560]
h=cv2.imread(P+'homa-pexels-33590540.jpg'); k=h.shape[1]/1800
x0,y0,x1,y1=[round(v*k) for v in (330,282,1240,964)]; c=h[y0:y1,x0:x1]; H,W=c.shape[:2]
f=lambda x,y:((x*k-x0),(y*k-y0))
m=np.zeros((H,W),np.float32)
poly=[f(300,565),f(515,520),f(655,470),f(690,500),f(860,515),f(870,430),f(935,430),f(985,520),f(1060,520),f(1300,640),f(1300,1000),f(300,1000)]
cv2.fillPoly(m,[np.array(poly,np.int32)],1)
fl=[f(655,520),f(690,440),f(720,385),f(745,375),f(770,430),f(805,470),f(812,530)]; cv2.fillPoly(m,[np.array(fl,np.int32)],1)
m=cv2.GaussianBlur(m,(0,0),7*k)[...,None]
lin=(c/255.)**2.2; r=int(9*k); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)).astype(np.float32); K/=K.sum()
b=cv2.filter2D(lin,-1,K); out=(lin*m+b*(1-m))**(1/2.2)*255
# far rows of the meal: same soft focus, so nobody's face stands out
H2,W2=food.shape[:2]; s=W2/840; yy=np.mgrid[0:H2,0:W2][0]/s
far=np.clip((330-yy)/50,0,1).astype(np.float32); near=np.zeros((H2,W2),np.float32)
near_poly=[(385,460),(390,350),(430,300),(470,268),(505,258),(535,275),(535,330),(560,390),(560,460)]
cv2.fillPoly(near,[(np.array(near_poly)*s).astype(np.int32)],1); near=cv2.GaussianBlur(near,(0,0),4*s)
far=(far*(1-near))[...,None]; r=int(4.5*s); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)).astype(np.float32); K/=K.sum()
l=(food/255.)**2.2; food=((l*(1-far)+cv2.filter2D(l,-1,K)*far)**(1/2.2)*255).astype(np.uint8)
q=out.shape[1]/840; homa=out.astype(np.uint8)[round(30*q):round(570*q),round(118*q):round(838*q)]
# brighter, warmer and more colourful, to sit with the other photos
v=(food/255.)**.68; v=v*np.array([.86,1.0,1.10]); L=v.mean(2,keepdims=True); v=L+(v-L)*1.32; v=np.clip(v,0,1); v=v+(v*v*(3-2*v)-v)*.35
food=(np.clip(v,0,1)*255).astype(np.uint8)
for a,n in((food,'food'),(homa,'homa')): cv2.imwrite(f'site/img/photos/give-{n}.webp',a,[cv2.IMWRITE_WEBP_QUALITY,86]); print(n,a.shape)
