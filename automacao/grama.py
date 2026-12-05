"""Troca terra por grama num trecho de video, rastreando o plano do chao (homografia).
uso: python3 grama.py frames_dir saida_dir poligonos.json [prev]
poligonos.json: {"ref":1, "polys":[[[x,y],...],...], "chao":[[x,y],...] (regiao do chao p/ rastrear), "textura":"img", "tex_crop":[x0,y0,x1,y1],
 "persp":[[x,y]x4] quad no frame ref onde a textura (retangulo) e projetada}
"""
import cv2, numpy as np, json, sys, os, glob
fd,od,cf=sys.argv[1:4]; os.makedirs(od,exist_ok=True)
C=json.load(open(cf)); fs=sorted(glob.glob(fd+'/*.png'))
ref=C.get('ref',1)-1
frames=[cv2.imread(f) for f in fs]; h,w=frames[0].shape[:2]
gray=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in frames]
def polymask(polys,shape):
    m=np.zeros(shape[:2],np.uint8)
    for p in polys: cv2.fillPoly(m,[np.array(p,np.int32)],255)
    return m
chao=polymask([C['chao']],(h,w))
# homografias ref->t encadeadas (para frente e para tras)
H=[None]*len(frames); H[ref]=np.eye(3)
def track(a,b,Ha):
    m=cv2.warpPerspective(chao,Ha,(w,h))
    m=cv2.erode(m,np.ones((15,15),np.uint8))
    p=cv2.goodFeaturesToTrack(gray[a],800,0.01,6,mask=m)
    if p is None or len(p)<12: return Ha
    q,st,_=cv2.calcOpticalFlowPyrLK(gray[a],gray[b],p,None,winSize=(31,31),maxLevel=4)
    st=st.ravel()==1
    if st.sum()<12: return Ha
    Hab,inl=cv2.findHomography(p[st],q[st],cv2.RANSAC,2.5)
    if Hab is None: return Ha
    return Hab@Ha
for t in range(ref+1,len(frames)): H[t]=track(t-1,t,H[t-1])
for t in range(ref-1,-1,-1): H[t]=track(t+1,t,H[t+1])
np.save(od+"/H.npy",np.array(H))
# textura de grama no plano do frame ref
tex=cv2.imread(C['textura']); x0,y0,x1,y1=C['tex_crop']; tex=tex[y0:y1,x0:x1]
tex=np.concatenate([tex,tex[:,::-1]],1); tex=np.concatenate([tex,tex[::-1]],0)
tex=np.tile(tex,(C.get('tile',[2,2])[1],C.get('tile',[2,2])[0],1))
th,tw=tex.shape[:2]
src=np.float32([[0,0],[tw,0],[tw,th],[0,th]]); dst=np.float32(C['persp'])
Ht=cv2.getPerspectiveTransform(src,dst)
P=600
Tp=np.array([[1,0,P],[0,1,P],[0,0,1]],np.float64)
masks=np.zeros((h+2*P,w+2*P),np.uint8)
for pp in C['polys']: cv2.fillPoly(masks,[np.array(pp,np.int32)+P],255)
# referencia de cor: grama nublada (escurece/dessatura)
g=C.get('cor',{"sat":0.8,"val":0.82})
for t,f in enumerate(frames):
    G=cv2.warpPerspective(tex,H[t]@Ht,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
    M=cv2.warpPerspective(masks,H[t]@np.linalg.inv(Tp),(w,h)).astype(np.float32)/255
    M=cv2.GaussianBlur(M,(0,0),C.get('feather',2.5))
    G=cv2.GaussianBlur(G,(0,0),C.get('blur',0.9))
    hsv=cv2.cvtColor(G,cv2.COLOR_BGR2HSV).astype(np.float32)
    sel=M>0.5
    if sel.any():
        for k,(mu,sd) in ((1,g['sat']),(2,g['val'])):
            ch=hsv[...,k]; m0=ch[sel].mean(); s0=ch[sel].std()+1e-3
            hsv[...,k]=(ch-m0)/s0*sd+mu
        hsv[...,0]=hsv[...,0]-hsv[...,0][sel].mean()+g.get('hue',40)
    G=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    # oclusao de contato: escurece perto da borda da mascara
    Mh=(M>0.5).astype(np.uint8)
    d=cv2.distanceTransform(Mh,cv2.DIST_L2,5)
    ao=np.clip(0.72+0.28*d/C.get('ao',10),0.72,1.0)[...,None]
    G=G*ao
    L=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),25)
    sh=np.clip(L/ (L[M>0.5].mean() if (M>0.5).any() else 1),0.85,1.1)[...,None]
    G=np.clip(G*sh,0,255)
    out=f.astype(np.float32)*(1-M[...,None])+G*M[...,None]
    cv2.imwrite(f'{od}/{t+1:04d}.png',out.astype(np.uint8))
    if len(sys.argv)>4 and t%20==0:
        v=f.copy(); cv2.polylines(v,[cv2.perspectiveTransform(np.float32(p)[None],H[t])[0].astype(np.int32) for p in C['polys']],True,(0,0,255),2); cv2.imwrite(f'{od}/dbg_{t+1:04d}.jpg',v)
print('ok',len(frames))
