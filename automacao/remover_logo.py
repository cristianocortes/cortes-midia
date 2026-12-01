"""Remove a marca d'agua (logo Imobiliaria Cortes no centro) das fotos do site.
Uso: python3 remover_logo.py pasta_imovel   (le pasta/orig/*.jpg, grava pasta/clean/NN.jpg em ate 4032px de largura)
Usa a mascara padrao (mascara_logo_4x3.png, desenhada em 2400x1800). A logo fica sempre centralizada
e proporcional a largura da foto. Revise o resultado em pasta/clean/_revisao.jpg.
"""
import sys, glob, os, numpy as np, cv2
AQUI=os.path.dirname(os.path.abspath(__file__))
M=(cv2.imread(os.path.join(AQUI,'mascara_logo_4x3.png'),0)>0).astype(np.uint8)
# regiao da mascara em coordenadas 2400x1800 (largura de referencia 2400)
X0,Y0=820,640; RW=2400
def limpar(img):
    h,w=img.shape[:2]
    alvo=min(w,4032); s=alvo/w
    if s<1: img=cv2.resize(img,(alvo,int(h*s)),interpolation=cv2.INTER_AREA); h,w=img.shape[:2]
    k=w/RW
    # centro da logo relativo ao centro da imagem (a logo e centralizada)
    mh,mw=M.shape; cx=(X0+mw/2-1200)*k + w/2; cy=(Y0+mh/2-900)*k + h/2
    m=cv2.resize(M,(int(mw*k),int(mh*k)),interpolation=cv2.INTER_NEAREST)
    m=cv2.dilate(m,np.ones((max(3,int(5*k)),)*2,np.uint8))
    x0=int(cx-m.shape[1]/2); y0=int(cy-m.shape[0]/2)
    crop=img[y0:y0+m.shape[0],x0:x0+m.shape[1]].copy()
    m=m[:crop.shape[0],:crop.shape[1]]
    # trabalha numa escala ~2400 para o FSR ficar rapido, depois volta
    f=min(1,1/k)
    cs=cv2.resize(crop,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); ms=(cv2.resize(m,(cs.shape[1],cs.shape[0]),interpolation=cv2.INTER_NEAREST)>0).astype(np.uint8)
    out=np.zeros_like(cs); cv2.xphoto.inpaint(cs,1-ms,out,cv2.xphoto.INPAINT_FSR_FAST)
    out=cv2.resize(out,(crop.shape[1],crop.shape[0]),interpolation=cv2.INTER_CUBIC)
    soft=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5*max(1,k))[...,None]
    res=(out*soft+crop*(1-soft)).astype(np.uint8)
    img[y0:y0+m.shape[0],x0:x0+m.shape[1]]=res
    return img
def mascara_auto(p):
    """Recalcula a mascara a partir das proprias fotos (precisa de 12+ fotos 4:3). Use se sobrar logo."""
    global M
    st=[]
    for f in sorted(glob.glob(p+'/orig/*.jpg')):
        im=cv2.imread(f)
        if im is None or abs(im.shape[1]/im.shape[0]-4/3)>0.02: continue
        im=cv2.resize(im,(2400,1800),interpolation=cv2.INTER_AREA); st.append(im[Y0:Y0+M.shape[0],X0:X0+M.shape[1]].astype(np.float32))
    if len(st)<12: print('poucas fotos 4:3 para mascara automatica; usando padrao'); return
    std=np.stack(st).std(0).mean(2); s8=np.clip(std,0,255).astype(np.uint8)
    bg=cv2.medianBlur(s8,61).astype(np.float32); m=((std/(bg+1e-3))<0.62).astype(np.uint8)*255
    n,lab,stt,_=cv2.connectedComponentsWithStats(m); keep=np.zeros_like(m)
    for i in range(1,n):
        x,y,w,h,a=stt[i]
        if a>40 and 60<x+w/2<M.shape[1]-40 and 80<y+h/2<M.shape[0]-80: keep[lab==i]=255
    keep=cv2.dilate(cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)),np.ones((5,5),np.uint8))
    M=(keep>0).astype(np.uint8); cv2.imwrite(p+'/mascara_usada.png',keep); print('mascara automatica ok')
if __name__=='__main__':
    p=sys.argv[1]; os.makedirs(p+'/clean',exist_ok=True); thumbs=[]
    if '--auto' in sys.argv: mascara_auto(p)
    for f in sorted(glob.glob(p+'/orig/*.jpg')):
        img=cv2.imread(f)
        if img is None: continue
        out=limpar(img); dst=p+'/clean/'+os.path.basename(f)
        cv2.imwrite(dst,out,[cv2.IMWRITE_JPEG_QUALITY,95])
        t=cv2.resize(out,(400,int(400*out.shape[0]/out.shape[1]))); cv2.putText(t,os.path.basename(f)[:2],(8,28),0,0.9,(0,0,255),2); thumbs.append(t)
        print(dst,flush=True)
    if thumbs:
        hmax=max(t.shape[0] for t in thumbs); thumbs=[cv2.copyMakeBorder(t,0,hmax-t.shape[0],0,6,cv2.BORDER_CONSTANT,value=(255,255,255)) for t in thumbs]
        while len(thumbs)%5: thumbs.append(np.full_like(thumbs[0],255))
        cv2.imwrite(p+'/clean/_revisao.jpg',np.vstack([np.hstack(thumbs[i:i+5]) for i in range(0,len(thumbs),5)]))
