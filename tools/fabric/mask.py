import numpy as np, cv2, sys
SRC='/root/.claude/uploads/71d7f306-bcaf-5b60-8751-cfa513d9da83/df1fd158-image.png'
bgr=cv2.imread(SRC); a=bgr.astype(np.float32); H,W=a.shape[:2]
L=a.mean(2); sat=a.max(2)-a.min(2)
polys={
 'FL':[(482,740),(500,728),(585,724),(670,728),(690,740),(692,800),(688,870),(670,888),(585,893),(500,888),(482,870)],
 'FR':[(744,740),(762,728),(850,724),(940,728),(962,740),(964,800),(958,870),(940,888),(850,893),(762,888),(744,870)],
 'L':[(276,700),(290,690),(330,690),(380,700),(440,740),(462,790),(462,830),(440,845),(330,845),(305,843),(290,812),(280,780)],
 'R':[(1165,700),(1150,690),(1110,690),(1060,700),(1005,735),(983,795),(980,830),(1000,845),(1110,845),(1135,843),(1150,812),(1160,780)],
 'BL':[(565,668),(575,660),(640,660),(650,668),(650,682),(565,682)],
 'BR':[(775,668),(785,660),(865,660),(878,668),(878,682),(775,682)],
}
P=np.zeros((H,W),np.uint8)
for v in polys.values(): cv2.fillPoly(P,[np.array(v,np.int32)],1)


g=cv2.GaussianBlur(L,(0,0),1.2); hp=np.abs(L-g); energy=cv2.GaussianBlur(hp,(0,0),4)
np.save('energy.npy',energy)
m=((P>0)&(L>60)&(sat<30)&(energy>1.3)).astype(np.uint8)
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
inv=(1-m).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(inv,8)
for i in range(1,n):
    if st[i,4]<80: m[lab==i]=1
m&=P; m[L<55]=0
inner=np.zeros((H,W),np.uint8); cv2.fillPoly(inner,[np.array([(995,742),(1010,728),(1045,720),(1072,722),(1070,760),(1040,775),(1000,778)],np.int32)],1)
m[(inner>0)&(L>38)&(sat<30)]=1
cut=np.zeros((H,W),np.uint8); cv2.fillPoly(cut,[np.array([(1149,768),(1175,768),(1175,815),(1141,815),(1141,800)],np.int32)],1)
m[cut>0]=0
np.save('mask.npy',m)
if len(sys.argv)>1:
    ov=a.copy(); ov[m>0]=ov[m>0]*0.45+np.array([0,0,255])*0.55
    cv2.imwrite('ov.png',cv2.resize(ov[640:1010,260:1180],None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST).astype(np.uint8))
    e=np.clip(energy*30,0,255).astype(np.uint8); cv2.imwrite('en.png',cv2.resize(e[640:1010,260:1180],None,fx=2,fy=2))
