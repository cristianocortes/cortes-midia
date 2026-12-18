"""ceu_azul.py (Cristiano 17/12): troca o CEU nublado/com nuvens das fotos externas por ceu azul limpo.
So o ceu muda: casa, telhado, arvores, muros e chao ficam como na foto (nenhum objeto e gerado ou mexido).
Uso: python3 ceu_azul.py foto.jpg saida.jpg [--revisao rev.jpg] [--sat 1.0]
Como funciona: o ceu = regiao clara e lisa (nuvem/branco) ou azul de ceu, ligada a borda de cima da foto
(telhado e parede azul da casa tem textura/linhas e ficam de fora); ganha um gradiente azul (escuro em cima,
claro no horizonte) com bordas suaves; nas frestas das arvores so entram buracos claros acima da linha do ceu.
Gera rev.jpg com a mascara (vermelho) para conferir: se pegar telhado/parede, nao usar a foto."""
import sys,cv2,numpy as np
def processar(im,sat=1.0,hz_fixo=None,forcar=None):
    H,W=im.shape[:2]; k=W/1600
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV).astype(np.float32); h,s,v=hsv[...,0],hsv[...,1],hsv[...,2]
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    gr=cv2.GaussianBlur(np.abs(cv2.Sobel(g,cv2.CV_32F,1,0))+np.abs(cv2.Sobel(g,cv2.CV_32F,0,1)),(0,0),3*k)
    liso=gr<14
    nuvem=(s<70)&(v>150)
    azul=(h>=90)&(h<=125)&(s>=35)&(v>=140)
    cand=((nuvem|azul)&liso).astype(np.uint8)
    cand=cv2.morphologyEx(cand,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(cand,8)
    topo=set(np.unique(lab[0:max(2,int(4*k)),:]))-{0}
    sky=np.isin(lab,list(topo)).astype(np.uint8)
    # linha do ceu por coluna (mais baixa por coluna, suavizada) para aceitar frestas entre folhas acima dela
    cols=np.where(sky.any(0),H-1-np.argmax(sky[::-1],0),0).astype(np.float32)
    lim=cv2.GaussianBlur(cols.reshape(1,-1),(0,0),40*k).ravel()
    yy=np.arange(H)[:,None]
    for i in range(1,n):
        if i in topo: continue
        x,y,w,hh,ar=st[i]
        if ar<(1500*k*k) and (y+hh)<lim[x:x+w].mean()*0.95: sky[lab==i]=1
    if forcar is not None: sky=(sky|forcar).astype(np.uint8)   # (ceu_video) texto antigo sobre o ceu
    sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    # pedacos de nuvem com borda/textura: buraco cercado de ceu, ou mancha clara/azul inteira ACIMA do fim do ceu na propria coluna
    inv=(1-sky).astype(np.uint8); n2,l2,st2,_=cv2.connectedComponentsWithStats(inv,8)
    for i in range(1,n2):
        x,y,w,hh,ar=st2[i]
        if x>0 and y>0 and x+w<W and y+hh<H: sky[l2==i]=1          # buraco fechado dentro do ceu
    cl=((nuvem|azul)&(sky==0)).astype(np.uint8); n3,l3,st3,_=cv2.connectedComponentsWithStats(cl,8)
    fim=np.where(sky.any(0),H-1-np.argmax(sky[::-1],0),-1)
    for i in range(1,n3):
        x,y,w,hh,ar=st3[i]
        if y+hh>=fim[x:x+w].max(): continue
        ys,xs=np.nonzero(l3[y:y+hh,x:x+w]==i)
        if np.all(ys+y<fim[xs+x]-2*k): sky[y+ys,x+xs]=1
    sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    # cresce o ceu para as bordas claras de nuvem/azul desbotado (sem textura forte de telhado)
    cresce=(((s<80)&(v>165))|((h>=88)&(h<=128)&(s>=15)&(v>=120)))&(gr<32)
    for _ in range(int(30*k)):
        nv=cv2.dilate(sky,np.ones((3,3),np.uint8))&cresce.astype(np.uint8)|sky
        if (nv!=sky).sum()==0: break
        sky=nv
    # contorno branco fino (realce do celular) entre ceu e objeto escuro: vira ceu; branco grosso (beiral, telhado) fica
    claro=((v>150)&(s<90)&(sky==0)).astype(np.uint8); kk=max(5,int(7*k))|1
    grosso=cv2.dilate(cv2.erode(claro,np.ones((kk,kk),np.uint8)),np.ones((kk+2,kk+2),np.uint8))
    anel=(cv2.dilate(sky,np.ones((int(13*k)|1,)*2,np.uint8))>0)&(sky==0)
    sky[anel&(claro>0)&(grosso==0)]=1
    if sky.sum()<0.02*H*W: return None,sky,None
    alpha=cv2.GaussianBlur(sky.astype(np.float32),(0,0),1.0*k)
    # gradiente: azul forte em cima -> azul claro no horizonte (linha mais baixa do ceu)
    hz=hz_fixo or max(1,np.percentile(cols[cols>0],70))
    t=np.clip(yy/hz,0,1).astype(np.float32)
    top=np.array([196,128,52],np.float32); bot=np.array([240,206,150],np.float32)   # BGR
    grad=(top*(1-t[...,None]**1.4)+bot*(t[...,None]**1.4))
    grad=grad*np.ones((1,W,1),np.float32)
    gm=grad.mean(2,keepdims=True); grad=gm+(grad-gm)*sat
    grad+=np.random.default_rng(1).normal(0,1.2,grad.shape).astype(np.float32)   # sem faixas (banding)
    # borda: tira o brilho branco do ceu antigo que vaza nas folhas (descontaminacao simples)
    # franja das arvores: pixels claros entre as folhas, colados no ceu, viram ceu na proporcao do brilho (so perto de folhagem)
    folha=((h>=25)&(h<=95)&(s>=45)&(v<200)).astype(np.float32)
    arvore=cv2.GaussianBlur(folha,(0,0),8*k)>0.12
    franja=(cv2.dilate(sky,np.ones((int(15*k),)*2,np.uint8))>0)&(sky==0)&arvore
    fa=np.clip((v-120)/90,0,1)*(s<110)*franja
    alpha=np.maximum(alpha,cv2.GaussianBlur(fa.astype(np.float32),(0,0),0.8*k))
    # borda (matte simples): perto do ceu, cada pixel e mistura de ceu antigo (claro) e objeto (escuro);
    # estima a fracao de ceu pela luminancia e troca so essa fracao pelo azul novo (some o contorno branco)
    L=g; skf=sky.astype(np.float32); sg=6*k
    Bl=cv2.GaussianBlur(L*skf,(0,0),sg)/np.maximum(cv2.GaussianBlur(skf,(0,0),sg),1e-3)
    dist=cv2.distanceTransform((1-sky).astype(np.uint8),cv2.DIST_L2,3)
    nuc=((sky==0)&(dist>8*k)).astype(np.float32)
    Fl=cv2.erode(L,np.ones((int(9*k)|1,)*2,np.uint8))
    imf=im.astype(np.float32)
    Fc=cv2.GaussianBlur(imf*nuc[...,None],(0,0),sg)/np.maximum(cv2.GaussianBlur(nuc,(0,0),sg),1e-3)[...,None]
    temF=cv2.GaussianBlur(nuc,(0,0),sg)>0.05
    banda=(sky==0)&(dist<=8*k)&((Bl-Fl)>45)
    am=np.where(banda,np.clip((L-Fl)/np.maximum(Bl-Fl,1),0,1),0).astype(np.float32)
    am=np.where(dist<=8*k,am*np.clip(1-(dist-1)/(8*k),0,1)**0.5,0)
    cor=np.where(temF[...,None],np.minimum(imf,Fc+25),imf)       # tira o branco da borda puxando para a cor do objeto
    base=imf*(1-am[...,None])+cor*am[...,None]
    alpha=np.maximum(alpha,am*0.9)
    out=base*(1-alpha[...,None])+grad*alpha[...,None]
    return np.clip(out,0,255).astype(np.uint8),sky,hz
if __name__=='__main__':
    a=sys.argv; src,dst=a[1],a[2]
    rev=a[a.index('--revisao')+1] if '--revisao' in a else None
    sat=float(a[a.index('--sat')+1]) if '--sat' in a else 1.0
    im=cv2.imread(src); H,W=im.shape[:2]
    out,sky,_=processar(im,sat)
    if out is None: sys.exit('quase sem ceu: foto ignorada')
    cv2.imwrite(dst,out,[cv2.IMWRITE_JPEG_QUALITY,95])
    if rev:
        r=im.copy(); r[sky>0]=(0.5*r[sky>0]+[0,0,127]).astype(np.uint8); s_=900/W
        cv2.imwrite(rev,cv2.resize(np.hstack([im,r,out]),None,fx=s_,fy=s_))
    print('ok',dst,'ceu %.0f%%'%(100*sky.mean()))
