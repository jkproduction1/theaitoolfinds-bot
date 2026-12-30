"""humans143 r2: Grand-Canyon-like terrain (own procedural model, NOT the real map): layered stream-power erosion.
Domain 32 x 32 km, average depth ~1.6 km, rim to rim ~16 km (NPS averages). Output: canyon_h.png (16 bit packed RG), canyon_c.jpg (albedo x AO)."""
import numpy as np, numba as nb
from scipy.ndimage import gaussian_filter, zoom
from PIL import Image
rng=np.random.default_rng(143)
def fbm(n,o0,oct,p=.5):
    s=np.zeros((n,n));a=1
    for k in range(oct):
        m=min(o0*2**k,n); g=rng.standard_normal((m+3,m+3)); z=zoom(g,(n+2*n//m)/(m+3)*1.0+.02,order=3)[:n,:n]; s+=a*z; a*=p
    return (s-s.mean())/s.std()
@nb.njit(cache=True)
def step(h,K0,dt,dx,layK,layN,hmin,hmax,river):
    n=h.shape[0]; N=n*n; rec=np.empty(N,np.int64); L=np.empty(N); hf=h.ravel()
    order=np.argsort(hf)
    A=np.full(N,dx*dx)
    for i in range(n):
        for j in range(n):
            k=i*n+j; b=0.; rec[k]=k; L[k]=1
            if river[i,j]: continue
            for di in (-1,0,1):
                for dj in (-1,0,1):
                    if di==0 and dj==0: continue
                    ii=i+di; jj=j+dj
                    if ii<0 or jj<0 or ii>=n or jj>=n: continue
                    d=dx*(1.41421356 if di*dj else 1.); s=(h[i,j]-h[ii,jj])/d
                    if s>b: b=s; rec[k]=ii*n+jj; L[k]=d
    for q in range(N-1,-1,-1):
        k=order[q]
        if rec[k]!=k: A[rec[k]]+=A[k]
    for q in range(N):
        k=order[q]; r=rec[k]
        if r==k: continue
        l=int((hf[k]-hmin)/(hmax-hmin)*layN); l=0 if l<0 else layN-1 if l>=layN else l
        F=K0*layK[l]*dt*A[k]**.45/L[k]
        hf[k]=(hf[k]+F*hf[r])/(1+F)
    return A.reshape(n,n)
@nb.njit(cache=True)
def talus(h,dx,smax,it,layT,layN,hmin,hmax):
    n=h.shape[0]
    for _ in range(it):
        for i in range(1,n-1):
            for j in range(1,n-1):
                l=int((h[i,j]-hmin)/(hmax-hmin)*layN); l=0 if l<0 else layN-1 if l>=layN else l
                sm=smax*layT[l]
                for di,dj in ((0,1),(1,0),(0,-1),(-1,0)):
                    d=h[i,j]-h[i+di,j+dj]-sm*dx
                    if d>0: h[i,j]-=d*.2; h[i+di,j+dj]+=d*.2
SZ=32000.; HM=0.; HX=1750.
LN=70; z=np.linspace(0,1,LN)
hard=np.zeros(LN)
for a,b in ((.0,.30),(.40,.43),(.50,.62),(.70,.72),(.78,.80),(.86,.92),(.96,1.0)): hard[(z>=a)&(z<=b)]=1
layK=np.where(hard>0,.28,1.9); layT=np.where(hard>0,4.2,.62); layT[z<.30]=1.15
def river_mask(n):
    m=np.zeros((n,n),bool); y=np.linspace(0,1,n*6)
    x=.5+.075*np.sin(y*8.2+.6)+.032*np.sin(y*19+1)+.012*np.sin(y*47)
    m[np.clip((y*n).astype(int),0,n-1),np.clip((x*n).astype(int),0,n-1)]=1; return m
n=256; h=1600+fbm(n,4,6)*28
yy,xx=np.mgrid[0:n,0:n]/n
for lvl,(n,its,dt) in enumerate(((256,170,1.),(512,70,.5),(1024,42,.28),(2048,16,.12))):
    if h.shape[0]!=n: h=zoom(h,n/h.shape[0],order=1); h+=fbm(n,n//8,3)*(5 if n<2048 else 2.5)
    dx=SZ/n; riv=river_mask(n)
    from scipy.ndimage import binary_dilation
    riv=binary_dilation(riv,iterations=max(1,n//700))
    base=np.linspace(30,0,n)[:,None]*np.ones((1,n))
    for it in range(its):
        tgt=np.maximum(base,1600-1650*(it+1)/(its*.6)) if lvl==0 else base
        h[riv]=np.minimum(h[riv],tgt[riv])
        A=step(h,.021,dt*8,dx,layK,LN,HM,HX,riv)
        talus(h,dx,1.,2,layT,LN,HM,HX)
    print(n,h.min(),h.max(),np.percentile(h,[10,50,90]),flush=True)
n=2048; dx=SZ/n
# AO + colour
ao=np.zeros_like(h)
for s,w in ((3,.3),(9,.3),(28,.25),(80,.15)): ao+=w*np.clip((gaussian_filter(h,s)-h)/(s*dx*.55),-1,1)
ao=np.clip(1-ao*.95,.28,1.25)
gy,gx=np.gradient(h,dx); slope=np.hypot(gx,gy)
hh=h+fbm(n,16,6)*7
cols=[(0,(120,80,60)),(.07,(150,88,60)),(.13,(172,92,58)),(.20,(196,120,78)),(.24,(206,150,102)),(.30,(182,96,58)),(.38,(192,92,54)),(.46,(204,128,82)),(.51,(178,82,50)),(.62,(192,92,56)),(.64,(162,66,42)),(.70,(182,80,48)),(.77,(172,64,38)),(.80,(194,86,52)),(.85,(154,58,38)),(.865,(226,198,152)),(.92,(232,208,166)),(.95,(200,174,132)),(1.,(206,190,156))]
zz=np.clip((hh-HM)/HX*1.06,0,1); cs=np.array([c for c,_ in cols]); cv=np.array([c for _,c in cols],float)
c=np.stack([np.interp(zz,cs,cv[:,k]) for k in range(3)],-1)
fine=np.sin(hh*.11)*.5+np.sin(hh*.31+1)*.35+np.sin(hh*.057)*.4
c*=(1+.085*fine*np.clip(slope*1.4,0,1))[...,None]
c*=(1+.05*fbm(n,128,4))[...,None]
flat=np.clip(1-slope*2.2,0,1); veg=np.clip(fbm(n,24,7,.62)*.5+.45,0,1)*flat*np.clip((h-1350)/200,0,1)
c=c*(1-.62*veg[...,None])+np.array([62,74,44])*.62*veg[...,None]
dv=np.clip(fbm(n,60,6,.65)*.4+.25,0,1)*flat*np.clip((1300-h)/300,0,1); c=c*(1-.4*dv[...,None])+np.array([116,110,78])*.4*dv[...,None]
lum=c.mean(-1,keepdims=True); c=lum+(c-lum)*.95; c*=ao[...,None]
rv=gaussian_filter(river_mask(n).astype(float),1.3); rv=np.clip(rv*4,0,1)[...,None]; c=c*(1-rv)+np.array([74,86,72])*rv
Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save('canyon_c.jpg',quality=93)
v=np.clip((h-HM)/HX*65535,0,65535).astype(np.uint32)
Image.fromarray(np.stack([v>>8,v&255,np.zeros_like(v)],-1).astype(np.uint8)).save('canyon_h.png')
# baked normal (xz) + sun visibility, sun dir must match scale_pile.html
SUN=np.array([-.72,.42,.42]); SUN/=np.linalg.norm(SUN)
@nb.njit(cache=True,parallel=True)
def shadow(h,dx,sx,sy,sz):
    n=h.shape[0]; o=np.ones_like(h); m=max(abs(sx),abs(sz)); ux=sx/m; uz=sz/m; uy=sy/m*dx
    for i in nb.prange(n):
        for j in range(n):
            x=float(j); zz=float(i); y=h[i,j]+3.; v=1.
            for k in range(1,360):
                x+=ux; zz+=uz; y+=uy
                if x<0 or zz<0 or x>=n-1 or zz>=n-1 or y>1700: break
                a=int(x); b=int(zz); fx=x-a; fz=zz-b
                g=(h[b,a]*(1-fx)+h[b,a+1]*fx)*(1-fz)+(h[b+1,a]*(1-fx)+h[b+1,a+1]*fx)*fz
                q=.5+(y-g)/(k*dx*.05)
                if q<v: v=q
                if v<=0: v=0.; break
            o[i,j]=v
    return o
S=gaussian_filter(shadow(h,dx,*SUN),.7)
N=np.stack([-gx,np.ones_like(gx),-gy],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
Image.fromarray(np.clip(np.stack([N[...,0]*127.5+127.5,N[...,2]*127.5+127.5,np.clip(S,0,1)*255],-1),0,255).astype(np.uint8)).save('canyon_n.png')
np.save('/tmp/claude-0/h.npy',h)
# where the ball of people (r = 499 m) rests
r=499.; best=[]
k=int(r/dx); Y,X=np.mgrid[-k:k+1,-k:k+1]*dx; D=np.sqrt(np.maximum(r*r-X*X-Y*Y,-1)); ok=X*X+Y*Y<r*r
for i in range(int(n*.42),int(n*.62),8):
    for j in range(k,n-k,6):
        if h[i,j]>200: continue
        w=h[i-k:i+k+1,j-k:j+k+1]; best.append(((w+D)[ok].max(),j*dx/1000-16,i*dx/1000-16))
print(sorted(best)[:5])
# preview hillshade
l=SUN; nn=np.stack([-gx,np.ones_like(gx),-gy],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True); sh=np.clip((nn*(l*[1,1,1]/np.linalg.norm(l))).sum(-1),0,1)
Image.fromarray(np.clip(c*(.35+1.3*sh*S)[...,None],0,255).astype(np.uint8)).resize((1000,1000)).save('/tmp/claude-0/prev.jpg')
