"""grama_baixa.py (Cristiano 18/12): deixa a grama ALTA de um trecho de video baixinha e uniforme (igual a grama
recem-plantada das fotos), so onde JA EXISTE grama (mascara por cor verde no chao). A textura de grama baixa vem de
uma foto do proprio imovel e fica presa ao chao (homografia rastreada), sem "nadar" quando a camera se mexe.
Nao cria grama onde nao tem (terra, concreto e faixas ficam como estao).
Uso: python3 grama_baixa.py video.mp4 saida.mp4 foto_grama.jpg x0 y0 x1 y1 [--chao_y 1300]"""
import sys,cv2,numpy as np,subprocess
a=sys.argv; src,dst,texf=a[1],a[2],a[3]; x0,y0,x1,y1=map(int,a[4:8])
CY=int(a[a.index('--chao_y')+1]) if '--chao_y' in a else 1300
cap=cv2.VideoCapture(src); fps=cap.get(cv2.CAP_PROP_FPS) or 30; fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
h,w=fr[0].shape[:2]; gray=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in fr]
def verde(f):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    m=((hsv[...,0]>=28)&(hsv[...,0]<=92)&(hsv[...,1]>=55)&(hsv[...,2]>=50)).astype(np.uint8)
    m[:CY-150]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(m,8)
    for i in range(1,n):   # so gramado de verdade: encosta na parte de baixo do quadro (reflexo no vidro fica de fora)
        x_,y_,ww,hh,ar=st[i]
        if ar<3000 or (y_+hh<h-5 and ar<15000): m[l==i]=0
    return m
chao=np.zeros((h,w),np.uint8); chao[CY:]=255
H=[np.eye(3)]
for t in range(1,len(fr)):
    p=cv2.goodFeaturesToTrack(gray[t-1],900,0.01,7,mask=chao)
    Hn=H[-1]
    if p is not None and len(p)>=12:
        q,st,_=cv2.calcOpticalFlowPyrLK(gray[t-1],gray[t],p,None,winSize=(31,31),maxLevel=4); st=st.ravel()==1
        if st.sum()>=12:
            M,_=cv2.findHomography(p[st],q[st],cv2.RANSAC,3.0)
            if M is not None: Hn=M@H[-1]
    H.append(Hn)
src_t=cv2.imread(texf)[y0:y1,x0:x1].astype(np.float32)
# textura sem repeticao visivel: retalhos sorteados da foto real, sobrepostos com borda suave
rng=np.random.default_rng(3); TH,TW=1400,2400; P=min(140,src_t.shape[0]-2,src_t.shape[1]-2)
acc=np.zeros((TH,TW,3),np.float32); wsum=np.zeros((TH,TW,1),np.float32)
yy_,xx_=np.mgrid[0:P,0:P]; win=(np.sin(np.pi*(yy_+.5)/P)*np.sin(np.pi*(xx_+.5)/P))[...,None].astype(np.float32)
for _ in range(int(TH*TW/(P*P)*5)):
    sy=rng.integers(0,src_t.shape[0]-P); sx=rng.integers(0,src_t.shape[1]-P)
    ty=rng.integers(-P//2,TH-P//2); tx=rng.integers(-P//2,TW-P//2)
    patch=src_t[sy:sy+P,sx:sx+P]
    y_a,y_b=max(0,ty),min(TH,ty+P); x_a,x_b=max(0,tx),min(TW,tx+P)
    acc[y_a:y_b,x_a:x_b]+=patch[y_a-ty:y_b-ty,x_a-tx:x_b-tx]*win[y_a-ty:y_b-ty,x_a-tx:x_b-tx]
    wsum[y_a:y_b,x_a:x_b]+=win[y_a-ty:y_b-ty,x_a-tx:x_b-tx]
tex=np.clip(acc/np.maximum(wsum,1e-3),0,255).astype(np.uint8)
buraco=(wsum[...,0]<0.15).astype(np.uint8)*255   # canto sem retalho (ficava preto)
if buraco.any(): tex=cv2.inpaint(tex,cv2.dilate(buraco,np.ones((5,5),np.uint8)),9,cv2.INPAINT_TELEA)
# tira pontinhos escuros/claros soltos (folha, sujeira) da textura
lum=cv2.cvtColor(tex,cv2.COLOR_BGR2GRAY).astype(np.float32); med=cv2.medianBlur(tex,9)
fora=np.abs(lum-cv2.GaussianBlur(lum,(0,0),12))>38
tex[fora]=med[fora]
th,tw=tex.shape[:2]
# plano do chao no 1o quadro: perto embaixo, longe na linha do chao (perspectiva)
dst0=np.float32([[-0.9*w,CY-60],[1.9*w,CY-60],[3.2*w,h*1.6],[-2.2*w,h*1.6]])
Ht=cv2.getPerspectiveTransform(np.float32([[0,0],[tw,0],[tw,th],[0,th]]),dst0)
m0=verde(fr[0]).astype(bool); hs0=cv2.cvtColor(fr[0],cv2.COLOR_BGR2HSV).astype(np.float32)
alvo=[hs0[...,k][m0].mean() for k in range(3)]
MS=[verde(f).astype(np.float32) for f in fr]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(fps),'-i','-',
  '-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
for t,f in enumerate(fr):
    M=np.mean(MS[max(0,t-1):t+2],0); M=cv2.GaussianBlur(M,(0,0),2.0)
    G=cv2.warpPerspective(tex,H[t]@Ht,(w,h),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT)
    G=cv2.GaussianBlur(G,(0,0),0.4)
    hs=cv2.cvtColor(G,cv2.COLOR_BGR2HSV).astype(np.float32); sel=M>0.5
    if sel.any():
        for k in range(3):
            ch=hs[...,k]; mu=ch[sel].mean(); sd=ch[sel].std()+1e-3
            # PADRAO UNICO DE GRAMA (Cristiano 18/12: todas iguais): matiz 36, saturacao 98+-28 (igual as fotos do site);
            # brilho = do proprio video (luz da cena), com a mesma variacao (textura) da grama das fotos
            tgt={0:(36,3.5),1:(98,28),2:(alvo[2]*0.92,26)}[k]
            hs[...,k]=(ch-mu)/sd*tgt[1]+tgt[0]
    G=cv2.cvtColor(np.clip(hs,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    L=cv2.GaussianBlur(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),30)
    G=np.clip(G*np.clip(L/max(1,L[sel].mean() if sel.any() else 1),0.8,1.15)[...,None],0,255)
    out=f.astype(np.float32)*(1-M[...,None])+G*M[...,None]
    p.stdin.write(np.clip(out,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print('ok',dst,len(fr))
