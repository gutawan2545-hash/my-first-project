import numpy as np, cv2
SRC='/root/.claude/uploads/71d7f306-bcaf-5b60-8751-cfa513d9da83/df1fd158-image.png'
S=2
img=cv2.imread(SRC).astype(np.float32)
m=np.load('mask.npy').astype(np.float32)
H,W=img.shape[:2]; h,w=H*S,W*S
up=cv2.resize(img,(w,h),interpolation=cv2.INTER_LANCZOS4)
mu=cv2.resize(m,(w,h),interpolation=cv2.INTER_LINEAR)
mu=cv2.erode((mu>0.5).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32)
mu=cv2.GaussianBlur(mu,(0,0),1.2)
# 1) remove AI squiggle pattern: median + bilateral, keep form shading
u8=np.clip(up,0,255).astype(np.uint8)
base=cv2.medianBlur(u8,9)
base=cv2.bilateralFilter(base,9,18,5).astype(np.float32)
base=cv2.GaussianBlur(base,(0,0),1.0)
# 2) procedural woven/boucle fabric
rng=np.random.default_rng(7)
def nz(sx,sy):
    n=rng.standard_normal((h,w)).astype(np.float32)
    n=cv2.GaussianBlur(n,(0,0),sigmaX=sx,sigmaY=sy); return (n-n.mean())/n.std()
warp=nz(0.7,4.0); weft=nz(4.0,0.7)
# weave: alternate dominance in a fine checker to mimic over/under
yy,xx=np.mgrid[0:h,0:w]
chk=((xx//3+yy//3)%2).astype(np.float32); chk=cv2.GaussianBlur(chk,(0,0),0.8)
weave=warp*chk+weft*(1-chk)
grain=nz(0.6,0.6)
# boucle nubs: sparse small loops
seeds=(rng.random((h,w))>0.985).astype(np.float32)
nubs=cv2.GaussianBlur(seeds,(0,0),1.3); nubs=(nubs-nubs.mean())/nubs.std()
slub=nz(12,1.2)*0.5   # long thread thickness variation
T=0.55*weave+0.35*grain+0.45*nubs+0.25*slub
T=T/T.std()
# shading-aware amplitude: a bit stronger in midtones, weaker in deep shadow
Lb=base.mean(2,keepdims=True)/255.
amp=0.047*np.clip(0.6+0.8*(Lb-0.25),0.45,1.1)
fab=base*(1+amp*T[...,None])
# micro self-shadowing: darken under nubs slightly offset (light from left window)
sh=np.roll(nubs,(1,-1),(0,1)); fab-=base*0.012*np.clip(sh,0,None)[...,None]
out=up*(1-mu[...,None])+fab*mu[...,None]
out=np.clip(out,0,255).astype(np.uint8)
cv2.imwrite('/home/user/my-first-project/dining_fabric_2x.png',out)
cv2.imwrite('z_before.png',up[1500:1780,980:1360].clip(0,255).astype(np.uint8))
cv2.imwrite('z_after.png',out[1500:1780,980:1360])
cv2.imwrite('z_chair.png',cv2.resize(out[1440:1800,940:1400],None,fx=1,fy=1))
print(out.shape)
