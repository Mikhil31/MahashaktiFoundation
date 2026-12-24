"""Makes india.js: simplified state outlines for the card map.  python site/source/indiamap.py india_states.geojson
Source: https://github.com/india-in-data/india-states-2019, from DataMeet India community maps, CC BY 4.0. Shows India's official borders."""
import json,sys,math
import numpy as np
d=json.load(open(sys.argv[1],encoding='utf-8')); K=math.cos(math.radians(22)); S=300/((97.5-68)*K); X=lambda x:(x-68)*K*S; Y=lambda y:(37.3-y)*S
def dp(p,e):
    if len(p)<4: return p
    k=np.zeros(len(p),bool); k[0]=k[-1]=1; st=[(0,len(p)-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        q=p[a+1:b]; v=p[b]-p[a]; n=np.hypot(*v); w=q-p[a]; r=np.abs(v[0]*w[:,1]-v[1]*w[:,0])/n if n>1e-9 else np.hypot(*w.T); i=r.argmax()
        if r[i]>e: k[a+1+i]=1; st+=[(a,a+1+i),(a+1+i,b)]
    return p[k]
out={}
for f in d['features']:
    g=f['geometry']; P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]; s=''
    for poly in P:
        a=np.array(poly[0])[:,:2]; a=np.stack([X(a[:,0]),Y(a[:,1])],1); area=abs(np.sum(a[:-1,0]*a[1:,1]-a[1:,0]*a[:-1,1]))/2
        if area<.8: continue
        h=len(a)//2; a=np.vstack([dp(a[:h+1],.22),dp(a[h:],.22)[1:]]); s+='M'+' '.join(f'{x:.1f} {y:.1f}' for x,y in a)+'z'
    if s: out[f['properties']['ST_NM']]=out.get(f['properties']['ST_NM'],'')+s
print(len(out),sorted(out)); open('site/india.js','w',encoding='utf-8').write('window.INDIA='+json.dumps(out,separators=(',',':'),ensure_ascii=False)); print(len(json.dumps(out))//1024,'KB')
