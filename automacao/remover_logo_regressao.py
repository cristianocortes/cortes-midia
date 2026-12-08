# remove marca d'agua semi-transparente fixa: mascara precisa (mediana do passa-alta entre fotos) +
# regressao por pixel I_k = s*B_k + c (s=1-alfa, c=alfa*cor), com B_k estimado por inpaint. Depois B = (I-c)/s.
import cv2,numpy as np,glob,sys,os
src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
fs=sorted(glob.glob(src+'/*.jpg')); ims=np.stack([cv2.imread(f).astype(np.float32) for f in fs])
N,H,W,_=ims.shape
D=np.stack([im-cv2.medianBlur(im.astype(np.uint8),31).astype(np.float32) for im in ims])
sig=np.abs(np.median(D,0)).max(-1)
cm=np.zeros((H,W),np.uint8); cm[int(H*.3):int(H*.72),int(W*.36):int(W*.66)]=1
m=((sig>9)*cm).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(m)
k=np.zeros_like(m)
for i in range(1,n):
    if st[i,4]>=8: k[lab==i]=1
mask=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
mask=cv2.dilate(mask,np.ones((5,5),np.uint8))
cv2.imwrite(dst+'/_mask.png',mask*255)
big=cv2.dilate(mask,np.ones((7,7),np.uint8))
B=np.stack([cv2.inpaint(im.astype(np.uint8),big*255,5,cv2.INPAINT_TELEA).astype(np.float32) for im in ims])
ys,xs=np.where(big>0); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
I=ims[:,y0:y1,x0:x1]; Bc=B[:,y0:y1,x0:x1]
Bm=Bc.mean(0); Im=I.mean(0)
cov=((Bc-Bm)*(I-Im)).sum((0,3)); var=((Bc-Bm)**2).sum((0,3))
s=np.clip(cov/np.maximum(var,1),0.25,1.0)
s=cv2.medianBlur((s*255).astype(np.uint8),5).astype(np.float32)/255
c=Im-s[...,None]*Bm
c=np.stack([cv2.medianBlur(np.clip(c[...,j],0,255).astype(np.uint8),5).astype(np.float32) for j in range(3)],-1)
mk=big[y0:y1,x0:x1].astype(np.float32); mk=cv2.GaussianBlur(mk,(5,5),1.5)[...,None]
cv2.imwrite(dst+'/_s.png',(s*255).astype(np.uint8))
for kk,f in enumerate(fs):
    im=ims[kk].copy(); cur=im[y0:y1,x0:x1]
    rec=(cur-c)/s[...,None]
    rec=rec*mk+cur*(1-mk)
    im[y0:y1,x0:x1]=np.clip(rec,0,255)
    cv2.imwrite(dst+'/'+os.path.basename(f),im.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
print('ok',(y0,y1,x0,x1))
