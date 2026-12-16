import sys,cv2,numpy as np
src,dst=sys.argv[1:3]; img=cv2.imread(src); h,w=img.shape[:2]
if h<1400: img=cv2.resize(img,None,fx=1958/h,fy=1958/h,interpolation=cv2.INTER_LANCZOS4)
lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32); L=lab[...,0]/255
base=cv2.ximgproc.guidedFilter(L,L,40,0.01) if hasattr(cv2,'ximgproc') else cv2.bilateralFilter(L,0,0.15,18)
det=L-base
m=np.clip((0.55-base)/0.55,0,1)                    # sombras
nb=base+1.0*m*(1-m*0.45)*(0.55-base*0.35)*0.85
hi=np.clip((base-0.80)/0.2,0,1); nb=nb-0.08*hi      # segura o ceu
L2=np.clip(nb+det*(1.12+0.35*m),0,1)
lab[...,0]=L2*255
lab[...,1]=(lab[...,1]-128)*1.10+128; lab[...,2]=(lab[...,2]-128)*1.12+128+0.8
o=cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
o=cv2.fastNlMeansDenoisingColored(o,None,3,3,5,15)
b=cv2.GaussianBlur(o,(0,0),1.6); o=cv2.addWeighted(o,1.45,b,-0.45,0)
cv2.imwrite(dst,o,[1,95])
