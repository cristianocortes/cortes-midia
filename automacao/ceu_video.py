"""ceu_video.py (Cristiano 18/12): ceu azul sem nuvens num TRECHO DE VIDEO real (ex.: volta pela frente da casa).
Aplica o ceu_azul.processar em cada quadro, com a mesma linha de horizonte do 1o quadro (o azul nao pisca).
Texto antigo que estava so no ceu some junto com o ceu velho. Saida sem audio (musica do acervo depois).
Uso: python3 ceu_video.py video.mp4 inicio_s duracao_s saida.mp4 [--texto x0 y0 x1 y1]
  --texto: retangulo onde ha texto antigo queimado no ceu; o que nao for casa (parede azul, telha, beiral ligados a casa) vira ceu."""
import sys,os,cv2,subprocess,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ceu_azul import processar
a=sys.argv; src,ss,dur,dst=a[1],float(a[2]),float(a[3]),a[4]
TX=[int(x) for x in a[a.index('--texto')+1:a.index('--texto')+5]] if '--texto' in a else None
def forca_texto(f):
    x0,y0,x1,y1=TX; H,W=f.shape[:2]
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); h,s,v_=[hsv[...,i].astype(int) for i in range(3)]
    casa=(((h>=92)&(h<=122)&(s>=45))|((h>=5)&(h<=28)&(s>=25))).astype(np.uint8)   # parede azul e telha
    R=np.zeros((H,W),np.uint8); R[y0:y1,x0:x1]=1
    semente=casa.copy(); semente[:y1]=0
    cresce=(casa|((v_>205)&(s<35))).astype(np.uint8)   # casa + beiral branco colado nela
    g=semente
    for _ in range(80):
        n2=cv2.dilate(g,np.ones((3,3),np.uint8))&cresce
        if (n2==g).all(): break
        g=n2
    g=cv2.dilate(g,np.ones((5,5),np.uint8))
    return (R&(1-g)).astype(np.uint8)
cap=cv2.VideoCapture(src); fps=cap.get(cv2.CAP_PROP_FPS) or 30
cap.set(cv2.CAP_PROP_POS_MSEC,ss*1000); n=int(dur*fps)
W=int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)); H=int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-',
   '-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',dst],stdin=subprocess.PIPE)
hz=None; prev=None
for i in range(n):
    ok,f=cap.read()
    if not ok: break
    out,sky,h=processar(f,hz_fixo=hz,forcar=forca_texto(f) if TX else None)
    if out is None: out=f
    if hz is None: hz=h
    p.stdin.write(out.tobytes())
p.stdin.close(); p.wait(); print('ok',dst,i+1,'quadros')
