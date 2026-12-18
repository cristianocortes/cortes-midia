"""ceu_video.py (Cristiano 18/12): ceu azul sem nuvens num TRECHO DE VIDEO real (ex.: volta pela frente da casa).
v2 (18/12, depois do Cristiano reclamar do telhado "comido"): o ceu e achado COLUNA POR COLUNA, de cima para baixo,
ate a primeira borda forte (telhado, beiral, arvore). Nada abaixo dessa borda e mexido, entao beiral branco e telhado
ficam inteiros. Texto antigo queimado no ceu (--texto x0 y0 x1 y1): pixels do retangulo que batem com a mediana do
trecho (texto parado; a casa se mexe) viram ceu antes da busca da borda.
Uso: python3 ceu_video.py video.mp4 inicio_s duracao_s saida.mp4 [--texto x0 y0 x1 y1] [--revisao pasta]"""
import sys,os,cv2,subprocess,numpy as np
a=sys.argv; src,ss,dur,dst=a[1],float(a[2]),float(a[3]),a[4]
TX=[int(x) for x in a[a.index('--texto')+1:a.index('--texto')+5]] if '--texto' in a else None
REV=a[a.index('--revisao')+1] if '--revisao' in a else None
cap=cv2.VideoCapture(src); fps=cap.get(cv2.CAP_PROP_FPS) or 30
cap.set(cv2.CAP_PROP_POS_MSEC,ss*1000); n=int(dur*fps)
fr=[]
for i in range(n):
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
H,W=fr[0].shape[:2]
med=fr[min(30,len(fr)-1)].astype(np.int16) if TX else None   # 1o quadro: o texto esta todo no ceu (telhado abaixo do retangulo)
if TX:
    ms=cv2.cvtColor(med.astype(np.uint8),cv2.COLOR_BGR2HSV)[...,1]
yy=np.arange(H)[:,None].astype(np.float32)
def ceu_coluna(f):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
    gs=cv2.GaussianBlur(g,(0,0),1.2)
    gr=np.abs(cv2.Sobel(gs,cv2.CV_32F,0,1,ksize=3))+0.5*np.abs(cv2.Sobel(gs,cv2.CV_32F,1,0,ksize=3))
    forte=gr>40
    if TX:   # no retangulo do texto antigo, borda de pixel PARADO (texto) nao conta; borda da casa (que se mexe) conta
        x0,y0,x1,y1=TX
        parado=(np.abs(f.astype(np.int16)-med).max(2)<22)
        R=np.zeros((H,W),bool); R[y0:y1,x0:x1]=True
        forte=forte&~(R&parado)
    # coluna: primeira borda forte de cima para baixo (ignora 1 px isolado)
    forte=forte&np.roll(forte,1,0)|forte&np.roll(forte,-1,0)
    lim=np.where(forte.any(0),np.argmax(forte,0),H).astype(np.float32)
    lim=cv2.medianBlur(lim.reshape(1,-1).astype(np.float32),5).ravel() if False else np.median(np.stack([np.roll(lim,k) for k in range(-5,6)]),0)
    lim=np.maximum(lim-2,0)           # 2 px de folga: nunca encosta no beiral
    return lim
hz=None
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-',
   '-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
top=np.array([196,128,52],np.float32); bot=np.array([240,206,150],np.float32)
noise=np.random.default_rng(1).normal(0,1.2,(H,W,3)).astype(np.float32)
for i,f in enumerate(fr):
    lim=ceu_coluna(f)
    if hz is None: hz=float(np.percentile(lim,70))
    t=np.clip(yy/hz,0,1)
    grad=top*(1-t[...,None]**1.4)+bot*(t[...,None]**1.4)+noise
    alpha=np.clip((lim[None,:]-yy)/1.5+0.5,0,1)   # ceu acima do limite, borda de ~1,5 px
    out=f.astype(np.float32)*(1-alpha[...,None])+grad*alpha[...,None]
    o=np.clip(out,0,255).astype(np.uint8); p.stdin.write(o.tobytes())
    if REV and i in (0,len(fr)//2,len(fr)-1): cv2.imwrite(f'{REV}/q{i:03d}.png',o)
p.stdin.close(); p.wait(); print('ok',dst,len(fr),'quadros')
