# estabilizar.py (21/12/2026, Cristiano: "100% estabilizado"): python3 estabilizar.py entrada.mp4 saida.mp4 [y0 y1 sigma zoom]
# rastreia pontos so na faixa y0-y1 da imagem (rio: 0 0.35 = margem/pedras, ignora a agua; caminhada: 0.05 0.6), suaviza a trajetoria e aplica com zoom fixo.
# Videos do iPhone ja vem estabilizados: medir antes/depois e usar o melhor. vidstab do ffmpeg PIOROU o video do rio (agua engana o detector).
# estabilizacao forte: rastreia pontos (opcionalmente so numa faixa da imagem), suaviza a trajetoria (gauss) e aplica com zoom fixo
import cv2,numpy as np,sys,subprocess
src,dst=sys.argv[1],sys.argv[2]; y0=float(sys.argv[3]) if len(sys.argv)>3 else 0; y1=float(sys.argv[4]) if len(sys.argv)>4 else 1
sig=float(sys.argv[5]) if len(sys.argv)>5 else 25; Z=float(sys.argv[6]) if len(sys.argv)>6 and float(sys.argv[6])>0 else 1.12   # zoom 0 = automatico (22/12)
def frames():
    cap=cv2.VideoCapture(src)
    while True:
        ok,im=cap.read()
        if not ok:break
        yield im
it=frames(); f0=next(it); H,W=f0.shape[:2]; s=0.5
def gray(im): return cv2.cvtColor(cv2.resize(im,None,fx=s,fy=s),cv2.COLOR_BGR2GRAY)
mask=np.zeros((int(H*s),int(W*s)),np.uint8); mask[int(H*s*y0):int(H*s*y1)]=255
tr=[[0,0,0]]; pg=gray(f0)
for im in it:
    g=gray(im); p0=cv2.goodFeaturesToTrack(pg,300,0.01,8,mask=mask); m=None
    if p0 is not None and len(p0)>8:
        p1,st,_=cv2.calcOpticalFlowPyrLK(pg,g,p0,None); ok=st.ravel()==1
        if ok.sum()>8: m,_=cv2.estimateAffinePartial2D(p0[ok],p1[ok],method=cv2.RANSAC)
    if m is None: dx=dy=da=0
    else: dx,dy,da=m[0,2]/s,m[1,2]/s,np.arctan2(m[1,0],m[0,0])
    tr.append([dx,dy,da]); pg=g
tr=np.cumsum(np.array(tr),axis=0)
k=int(sig*3); x=np.arange(-k,k+1); w=np.exp(-x**2/(2*sig**2)); w/=w.sum()
pad=np.pad(tr,((k,k),(0,0)),mode='edge'); sm=np.stack([np.convolve(pad[:,j],w,'valid') for j in range(3)],1)
d=sm-tr
# 22/12 (Cristiano: "janela aparecendo que nao faz parte do video"): NUNCA deixar borda vazia/espelhada.
# Escolhe o menor zoom (ate 1.20) que cobre a correcao e, onde ainda faltar, reduz a correcao daquele quadro.
def _M(dx,dy,da,z):
    M=cv2.getRotationMatrix2D((W/2,H/2),np.degrees(da),z); M[0,2]+=dx*z; M[1,2]+=dy*z; return M
_C=np.array([[0,0],[W-1,0],[0,H-1],[W-1,H-1]],np.float32)
def _cobre(dx,dy,da,z):
    Mi=cv2.invertAffineTransform(_M(dx,dy,da,z)); q=_C@Mi[:,:2].T+Mi[:,2]
    return (q[:,0]>=0).all() and (q[:,0]<=W-1).all() and (q[:,1]>=0).all() and (q[:,1]<=H-1).all()
if len(sys.argv)<=6 or float(sys.argv[6])==0:
    for Z in np.arange(1.04,1.201,0.01):
        if np.mean([_cobre(*r,Z) for r in d])>=0.995: break
for i,r in enumerate(d):
    f=1.0
    while f>0 and not _cobre(*(r*f),Z): f-=0.05
    d[i]=r*max(f,0)
print('zoom',round(float(Z),2))
_fps=cv2.VideoCapture(src).get(cv2.CAP_PROP_FPS) or 30   # 22/12: mantem o fps original (DJI 60 fps = camera lenta mais suave no speed ramp)
p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',f'{_fps:.3f}','-i','-','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
for im,(dx,dy,da) in zip(frames(),d):
    p.stdin.write(cv2.warpAffine(im,_M(dx,dy,da,Z),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).tobytes())
p.stdin.close(); p.wait(); print('ok',dst,len(d))
