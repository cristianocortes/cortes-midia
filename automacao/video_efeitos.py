"""video_efeitos.py: igual ao video_cheio.py + por foto: "seg" (duracao), "zoom" (0.04-0.15), "rev",
"video": trecho de video real (ss, seg, vel), "trans": fade|flash|punch|whip (chicote com desfoque)|zoom (zoom through com desfoque radial), "selo": "Bairro • Cidade-RJ" (fixo),
"contagem": true (3-2-1 no fim), "mov": pan|rampa|revela|inclina|mergulho (12/12), "trans": whip_v (chicote vertical, 12/12), final.pergunta/final.segue, "gancho_tam" (tamanho do gancho), "capa_no_gancho": true (gancho ja aparece no 1o frame = capa), "efeito": "bumerangue" (pan/zoom vai e volta), "mov": "caminhar" (14/12, avanca para frente, firme), "trans": "entra_esq"|"entra_dir" (14/12, imagem nova entra de um lado e depois do outro, empurrando a anterior; Cristiano gostou desse estilo), "trans": "corte" (14/12, corte seco num piscar de olhos: a imagem troca na hora; PADRAO pedido pelo Cristiano). EVITAR: piscar (palpebra), inclina, bumerangue, rampa = imagem "dancando", "segue_faixa" (14/12, faixa dourada pedindo para seguir), "serie": "CÔRTES BÚZIOS" (15/12, faixa da serie fixa abaixo do selo), "gancho_y": 1130 (16/12, altura do gancho, para nao tampar a casa na capa), por foto "texto_y"/"texto_tam"/"sub_tam" (16/12), "gancho_tams": [150,74] (15/12, tamanho por linha do gancho), "dupla": [foto_cima, foto_baixo] (23/12, duas fotos horizontais inteiras na mesma cena, uma anda p/ a direita e a outra p/ a esquerda). A MUSICA GERADA AQUI E SO PROVISORIA:
sempre trocar pela do acervo com mix_acervo.sh (Meta no IG/FB, TikTok no TT). Cristiano 06/12: nunca musica gerada.
Video vertical 9:16 em TELA CHEIA (sem faixa desfocada), textos, tela final e musica original.
Uso: python3 video_cheio.py config.json
Cada foto: {"arquivo":..., "lado": "esq"|"dir"|"centro"|"pan"|"x0.25", "texto":..., "sub":...}
 - esq/dir: recorte vertical na lateral da foto (fica FORA da logo do meio), com push-in lento
 - pan: percorre a foto inteira (so para foto SEM logo)
 - xF: recorte centrado em F (0..1) da largura
Fotos verticais preenchem a largura e sobem devagar.
"""
import json, sys, subprocess, os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from musica import gerar as _gerar1, salvar
import musica2
def gerar(d,e='tropical',seed=1):
    return musica2.gerar(d,e,seed) if e in musica2.STYLES else _gerar1(d,e,seed)
from musica import SR
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FR='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FI='/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf'
for f in (FR,FI):
    if not os.path.exists(f):
        import glob; FR=FI=sorted(glob.glob('/usr/share/fonts/opentype/inter/Inter-*.otf'))[0]
cfg=json.load(open(sys.argv[1]))
W,H=cfg.get('resolucao',[1080,1920]); FPS=cfg.get('fps',30)
SEG=cfg.get('seg_por_foto',2.6); XF=0.35; FINAL=3.6
S=W/1080
def grade(img):
    img=cv2.convertScaleAbs(img,alpha=1.05,beta=6)
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).astype(np.float32); hsv[...,1]*=1.12; hsv[...,1]=np.clip(hsv[...,1],0,255)
    img=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR)
    bl=cv2.GaussianBlur(img,(0,0),1.2); return cv2.addWeighted(img,1.35,bl,-0.35,0)
def text_layer(lines, y, sizes, colors=None, shadow=True, bold=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,(t,sz) in enumerate(zip(lines,sizes)):
        f=ImageFont.truetype(FB if (bold is None or bold[i]) else FR,int(sz*S))
        w=d.textlength(t,font=f); x=(W-w)/2
        c=(colors[i] if colors else (255,255,255))
        if shadow:
            for o in (4,3): d.text((x+o*S,y+o*S),t,font=f,fill=(0,0,0,140))
        d.text((x,y),t,font=f,fill=c+(255,)); y+=int(sz*S*1.18)
    a=np.asarray(im).astype(np.float32)/255
    al=a[...,3]
    halo=cv2.GaussianBlur(cv2.dilate(al,np.ones((int(25*S),int(25*S)),np.uint8)),(0,0),22*S)
    halo=np.clip(halo*1.4,0,1)*0.5
    rgb=a[...,:3][...,::-1]*255
    # combine: darken halo then text on top -> encode as premultiplied layer
    A=np.clip(al+halo*(1-al),0,1)
    C=np.where(A[...,None]>0, (rgb*al[...,None])/np.maximum(A[...,None],1e-4), 0)
    return C, A[...,None]
def prep(sc):
    if sc.get('video'):   # TRECHO DE VIDEO REAL (Cristiano): {"video": arq, "ss": inicio, "seg": dur, "vel": 1.0}
        cap=cv2.VideoCapture(sc['video']); fps=cap.get(cv2.CAP_PROP_FPS) or 30
        # 21/12 (Cristiano): SPEED RAMP "acelera rapidao e depois joga lento" nas cenas andando pra frente/campo:
        # "rampa": [rapido, lento] (ex. [2.6, 0.45]) -> a cena comeca acelerada e cai em camera lenta no trecho que chama atencao
        # ("rampa_corte": fracao da cena em que vira lento, padrao 0.45). Lento com mistura de quadros (sem travadinha).
        RP=sc.get('rampa'); NOUT=int((sc.get('seg',SEG)+XF)*FPS)+1
        if RP:
            a_=sc.get('rampa_corte',0.45); u=np.arange(NOUT)/max(1,int(sc.get('seg',SEG)*FPS))
            v=RP[1]+(RP[0]-RP[1])*(1-np.clip((u-a_+0.08)/0.16,0,1)**2*(3-2*np.clip((u-a_+0.08)/0.16,0,1)))
            tsrc=np.concatenate([[0],np.cumsum(v[:-1])])*fps/FPS
        cap.set(cv2.CAP_PROP_POS_MSEC,sc.get('ss',0)*1000); n=(int(tsrc[-1])+2) if RP else int((sc.get('seg',SEG)+XF)*sc.get('vel',1.0)*fps)+1; fr=[]
        _need=set(int(x) for x in tsrc)|set(int(x)+1 for x in tsrc) if RP else None   # 22/12: so processa/guarda os quadros usados (menos memoria com video 60 fps)
        for _k in range(n):
            ok,im=cap.read()
            if not ok: break
            if _need is not None and _k not in _need: fr.append(None); continue
            h,w=im.shape[:2]; s_=max(W/w,H/h); im=cv2.resize(im,(int(w*s_+.5),int(h*s_+.5)),interpolation=cv2.INTER_CUBIC)
            y=(im.shape[0]-H)//2; x=(im.shape[1]-W)//2; im=im[y:y+H,x:x+W]
            bl=cv2.GaussianBlur(im,(0,0),1.6); im=cv2.addWeighted(im,1.4,bl,-0.4,0); fr.append(grade(im))
        if RP and fr:
            out=[]
            for ts in tsrc:
                i0=min(int(ts),len(fr)-1); i1=min(i0+1,len(fr)-1); f_=ts-int(ts)
                a_,b_=fr[i0],fr[i1] if fr[i1] is not None else fr[i0]
                if a_ is None: a_=next(x for x in reversed(fr[:i0]) if x is not None)
                out.append(a_ if f_<0.05 or i0==i1 or b_ is None else cv2.addWeighted(a_,1-f_,b_,f_,0))
            fr=out; del out
        fr=[cv2.imencode('.jpg',x,[cv2.IMWRITE_JPEG_QUALITY,96])[1] for x in fr if x is not None]   # 22/12: quadros guardados em JPEG q96 (video 60 fps com 9 cenas estourava a memoria)
        return ('vid',fr)
    if sc.get('dupla'):   # 23/12 (Cristiano): DUAS FOTOS HORIZONTAIS na mesma cena, uma em cima e outra embaixo,
        # cada uma INTEIRA percorrida de ponta a ponta ao mesmo tempo: a de cima anda para um lado e a de baixo para o outro.
        # "dupla": [foto_cima, foto_baixo]; "rev" inverte os sentidos; "zoom" (padrao 0 = foto inteira). So fotos horizontais.
        hh=H//2; bigs=[]
        for f_ in sc['dupla'][:2]:
            im=grade(cv2.imread(f_)); h,w=im.shape[:2]; s_=max(hh/h,W/w)*1.02
            bigs.append(cv2.resize(im,(int(w*s_+.5),int(h*s_+.5)),interpolation=cv2.INTER_AREA if s_<1 else cv2.INTER_CUBIC))
        return ('dupla',bigs)
    img=cv2.imread(sc['arquivo']); img=grade(img); h,w=img.shape[:2]
    lado=sc.get('lado','pan')
    if h>=w*0.9:   # foto vertical/quadrada: preenche a largura
        s=max(W/w,H/h)*1.04; big=cv2.resize(img,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
        return ('vert',big)
    s=H/h*1.02; big=cv2.resize(img,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    return (lado,big)
def ease(t): return t*t*(3-2*t)
MOV=None
FOCO=0.5
def frame_of(p,t,rev,zz=None):
    kind,big=p
    if kind=='vid': return cv2.imdecode(big[min(len(big)-1,int(t*(len(big)-1)))],cv2.IMREAD_COLOR)
    if kind=='dupla':
        hh=H//2; out_=np.zeros((H,W,3),np.uint8); e=ease(t); z=1+(zz if zz is not None else 0.0)*e
        for j,b_ in enumerate(big):
            bh,bw=b_.shape[:2]; cw=min(bw,int(W/z)); ch=min(bh,int(hh/z)); maxx=bw-cw
            para_dir=(j==0)!=bool(rev); x=int((e if para_dir else 1-e)*maxx); y=(bh-ch)//2
            out_[j*hh:(j+1)*hh]=cv2.resize(b_[y:y+ch,x:x+cw],(W,hh),interpolation=cv2.INTER_LINEAR)
        out_[hh-3:hh+3]=255   # linha branca fina separando as duas fotos
        return out_
    bh,bw=big.shape[:2]
    if kind=='vert':
        z=1+((0.14 if MOV=='caminhar' else 0.10 if MOV=='fixo' else zz if zz is not None else 0.05))*ease(t); cw=int(W/z*bw/W) if False else int(min(bw,W)/z); ch=int(cw*H/W)
        ch=min(ch,bh); cw=int(ch*W/H)
        x=(bw-cw)//2; maxy=bh-ch; y=int((1-ease(t))*maxy*0.5+maxy*0.25)
        if MOV=='fixo': y=maxy//2
        return cv2.resize(big[y:y+ch,x:x+cw],(W,H),interpolation=cv2.INTER_LINEAR)
    if kind=='pan':
        # MOVIMENTOS (Cristiano 12/12: variar zoom/movimento, sempre com o ambiente inteiro):
        # "mov": "pan" (padrao) | "rampa" (lento-rapido-lento, speed ramp) | "revela" (comeca perto 1,22x e abre ate a foto inteira enquanto percorre)
        #        | "inclina" (leve giro de 2,5 graus que se endireita, estilo comercial) | "mergulho" (push-in forte ate 1,16x)
        mov=MOV or 'pan'; e=ease(t)
        if mov=='rampa': e=ease(ease(t))
        if mov=='rodar': e=t   # 14/12 (ref. reel delane.architecture): camera girando em velocidade CONSTANTE pela foto inteira; alternar 'rev' a cada cena (gira p/ um lado, depois p/ o outro) e CORTE SECO entre cenas
        if mov=='revela': z=1.22-0.22*ease(t)
        elif mov=='mergulho': z=1+0.16*ease(t)
        elif mov=='rodar': z=1+(zz if zz is not None else 0.0)*t   # zoom 0 = so gira (mais lento); zoom 0.08-0.12 = gira avancando para frente
        elif mov=='inclina': z=1.09
        elif mov=='fixo': z=1+0.10*t   # 14/12 (v3): imagem PARADA, so avanca para frente (zoom firme), recorte no ponto 'foco' (0..1)
        elif mov=='caminhar': z=1+0.16*t   # 14/12 (v2): andando para frente, avanco continuo e firme (sem balanco/giro: Cristiano nao quer imagem 'dancando')
        else: z=1+(zz if zz is not None else 0.04)*e
        cw=int(W/z); ch=int(H/z); maxx=bw-cw; x=int((1-e if rev else e)*maxx); y=(bh-ch)//2
        if mov=='fixo': x=int(min(max(0,FOCO*bw-cw/2),maxx))
        if mov=='revela': y=int((bh-ch)*(0.5+0.3*(1-ease(t))*(1 if rev else -1)))
        out_=cv2.resize(big[y:y+ch,x:x+cw],(W,H),interpolation=cv2.INTER_LINEAR)
        if mov=='inclina':
            ang=(2.5 if rev else -2.5)*(1-ease(t)); M=cv2.getRotationMatrix2D((W/2,H/2),ang,1.0)
            out_=cv2.warpAffine(out_,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        return out_
    # recorte lateral (fora da logo do meio): zoom 1.15 -> 1.22 ancorado na borda externa.
    # Com zoom >= 1.15 a janela 9:16 cobre no maximo 36,7% da largura de uma foto 4:3; a logo comeca em 38,6%.
    z0=bh/H  # big foi escalada para altura H*1.02
    z=1.15+0.07*ease(t); cw=int(W/z*z0); ch=int(H/z*z0); y=(bh-ch)//2
    if kind=='esq': x=0
    elif kind=='dir': x=bw-cw
    else:
        f=0.5 if kind=='centro' else float(kind[1:]); x=int(min(max(0,f*bw-cw/2),bw-cw))
    return cv2.resize(big[y:y+ch,x:x+cw],(W,H),interpolation=cv2.INTER_LINEAR)
cenas=cfg['fotos']; prepped=[prep(c) for c in cenas]
layers=[]
for i,c in enumerate(cenas):
    if i==0:
        ls=cfg['gancho'].split('\n'); sizes=[cfg.get('gancho_tam',86)]*len(ls)
        if cfg.get('gancho_tams'): sizes=list(cfg['gancho_tams'])[:len(ls)]+[cfg.get('gancho_tam',86)]*max(0,len(ls)-len(cfg['gancho_tams']))   # 15/12: tamanho por linha (preco bem grande nos 2 primeiros s)
        lines=ls+([cfg['gancho_sub']] if cfg.get('gancho_sub') else [])
        sizes=sizes+([cfg.get('gancho_sub_tam',40)] if cfg.get('gancho_sub') else [])
        cols=[(255,255,255)]*len(ls)+[(190,235,255)]
        bold=[True]*len(ls)+[False]
        layers.append(text_layer(lines,int(cfg.get('gancho_y',500 if cfg.get('serie') else 420 if cfg.get('selo') else 300)*S),sizes,cols,bold=bold))
    elif c.get('texto'):
        lines=[c['texto']]+([c['sub']] if c.get('sub') else []); sizes=[c.get('texto_tam',64)]+([c.get('sub_tam',38)] if c.get('sub') else [])
        layers.append(text_layer(lines,int(c.get('texto_y',1180)*S),sizes,[(255,255,255),(215,235,255)],bold=[True,False]))
    else: layers.append(None)
# SELO DE LOCALIZACAO FIXO (Cristiano 05/12): do 1o frame ao fim, parado por cima de tudo (nao sofre o chicote)
SELO=None
if cfg.get('selo'):
    _im=Image.new('RGBA',(W,H),(0,0,0,0)); _d=ImageDraw.Draw(_im); _f=ImageFont.truetype(FB,int(40*S))
    _t=cfg['selo']; _w=_d.textlength(_t,font=_f); _pw=int(30*S); _x=(W-_w-_pw-12*S)/2; _y=int(300*S)
    _d.rounded_rectangle([_x-26*S,_y-14*S,_x+_pw+12*S+_w+26*S,_y+62*S],radius=int(32*S),fill=(0,0,0,120))
    _cx=_x+_pw/2; _d.ellipse([_cx-13*S,_y+2*S,_cx+13*S,_y+28*S],fill=(255,80,80,255))
    _d.polygon([(_cx-11*S,_y+20*S),(_cx+11*S,_y+20*S),(_cx,_y+44*S)],fill=(255,80,80,255))
    _d.ellipse([_cx-5*S,_y+10*S,_cx+5*S,_y+20*S],fill=(255,255,255,255))
    _d.text((_x+_pw+12*S,_y),_t,font=_f,fill=(255,255,255,255))
    _a=np.asarray(_im).astype(np.float32)/255; SELO=(_a[...,:3][...,::-1]*255,_a[...,3:4])
# SERIE (Cristiano 15/12: "CORTES BUZIOS" / "CORTES CABO FRIO"): faixa dourada fixa logo abaixo do selo, do 1o frame ao fim, para o seguidor reconhecer a serie na hora
if cfg.get('serie'):
    _im=Image.new('RGBA',(W,H),(0,0,0,0)); _d=ImageDraw.Draw(_im); _f=ImageFont.truetype(FB,int(34*S))
    _t=cfg['serie']; _w=_d.textlength(_t,font=_f); _x=(W-_w)/2; _y=int(392*S)
    _d.rounded_rectangle([_x-24*S,_y-10*S,_x+_w+24*S,_y+50*S],radius=int(12*S),fill=(229,190,110,235))
    _d.text((_x,_y),_t,font=_f,fill=(10,16,36,255))
    _a=np.asarray(_im).astype(np.float32)/255; _sc,_sa=_a[...,:3][...,::-1]*255,_a[...,3:4]
    if SELO is None: SELO=(_sc,_sa)
    else:
        _A=SELO[1]+_sa*(1-SELO[1]); _C=np.where(_A>0,(SELO[0]*SELO[1]*(1-_sa)+_sc*_sa)/np.maximum(_A,1e-4),0); SELO=(_C,_A)
def selo(fr):
    if SELO is None: return fr
    return fr*(1-SELO[1])+SELO[0]*SELO[1]
# FAIXA PARA SEGUIR (Cristiano 14/12: pouca gente seguindo): "segue_faixa": {"texto": "...", "cena": N}
SEGUE=None
if cfg.get('segue_faixa'):
    _im=Image.new('RGBA',(W,H),(0,0,0,0)); _d=ImageDraw.Draw(_im); _f=ImageFont.truetype(FB,int(40*S)); _f2=ImageFont.truetype(FR,int(34*S))
    _l=cfg['segue_faixa']['texto'].split('\n'); _ws=[_d.textlength(_l[0],font=_f)]+[_d.textlength(x,font=_f2) for x in _l[1:]]
    _bw=max(_ws)+80*S; _bh=(70+46*(len(_l)-1))*S; _x0=(W-_bw)/2; _y0=int(1320*S)
    _d.rounded_rectangle([_x0,_y0,_x0+_bw,_y0+_bh],radius=int(30*S),fill=(229,190,110,235))
    _d.text(((W-_ws[0])/2,_y0+14*S),_l[0],font=_f,fill=(10,16,36,255))
    for j,x in enumerate(_l[1:]): _d.text(((W-_ws[j+1])/2,_y0+(64+46*j)*S),x,font=_f2,fill=(10,16,36,255))
    _a=np.asarray(_im).astype(np.float32)/255; SEGUE=(_a[...,:3][...,::-1]*255,_a[...,3:4],cfg['segue_faixa'].get('cena',3))
# CONTAGEM REGRESSIVA 3-2-1 no fim da ultima cena ("contagem": true)
CONT={n_:text_layer([str(n_)],int(760*S),[240]) for n_ in (1,2,3)} if cfg.get('contagem') else {}
# final card
fc=cfg['final']
fin=Image.new('RGB',(W,H),(14,20,40)); d=ImageDraw.Draw(fin)
def ct(y,t,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
y=int((400 if fc.get('pergunta') else 560)*S)
_g=0.79 if fc.get('proprietario') else 1   # com a linha do proprietario, tudo sobe para ficar fora dos 25% de baixo
_LD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo_cortes_dourada.png')
if os.path.exists(_LD):   # LOGO OFICIAL NOVA (Cristiano 12/12/2026): icone azul + nome dourado na tela final
    fin=Image.new('RGB',(W,H),(6,10,24)); d=ImageDraw.Draw(fin)
    _L=Image.open(_LD).convert('RGBA'); _lw=int((360 if fc.get('proprietario') else 440 if cfg.get('serie') else 520)*S); _L=_L.resize((_lw,int(_L.size[1]*_lw/_L.size[0])),Image.LANCZOS)
    y=int((465 if cfg.get('serie') else 385 if fc.get('pergunta') else 430)*S); fin.paste(_L,(int((W-_lw)/2),y),_L); y+=_L.size[1]+int(30*S)
    ct(y,'Realizando o seu sonho',ImageFont.truetype(FI,int(42*S)),(229,190,110)); y+=int(90*S*_g)
else:
    ct(y,'Imobiliária Côrtes',ImageFont.truetype(FB,int(92*S)),(255,255,255)); y+=int(130*S*_g)
    d.line([(W/2-220*S,y),(W/2+220*S,y)],fill=(0,215,255),width=int(5*S)); y+=int(45*S*_g)
    ct(y,'Realizando o seu sonho',ImageFont.truetype(FI,int(48*S)),(200,230,255)); y+=int(140*S*_g)
ct(y,fc['titulo'],ImageFont.truetype(FB,int(60*S)),(255,255,255)); y+=int(85*S*_g)
ct(y,fc['local'],ImageFont.truetype(FR,int(44*S)),(210,220,235)); y+=int(120*S*_g)
if fc.get('preco'): ct(y,fc['preco'],ImageFont.truetype(FB,int(fc.get('preco_tam',84)*S)),(240,201,119)); y+=int(115*S*_g)
if fc.get('extra'): ct(y,fc['extra'],ImageFont.truetype(FR,int(42*S)),(255,255,255)); y+=int(110*S*_g)
ct(y,'WhatsApp (21) 97662-0027',ImageFont.truetype(FB,int(56*S)),(255,255,255)); y+=int(80*S*_g)
ct(y,'Cristiano Côrtes · CRECI 78491',ImageFont.truetype(FR,int(40*S)),(210,220,235)); y+=int(85*S*_g)
if fc.get('pergunta'): ct(y,fc['pergunta'],ImageFont.truetype(FB,int(50*S)),(255,214,90)); y+=int(72*S*_g)
if fc.get('segue'): ct(y,fc['segue'],ImageFont.truetype(FR,int(34*S)),(200,230,255)); y+=int(64*S*_g)
if fc.get('proprietario'):   # captacao (Cristiano 16/12): "pergunta\nchamada", BRANCO em negrito (escolha final dele)
    _pl=fc['proprietario'].split('\n'); y+=int(8*S*_g)
    for _i,_t in enumerate(_pl):
        _tm=(36 if _i==len(_pl)-1 and _i else 42)*S; _ft=ImageFont.truetype(FB,int(_tm))
        while d.textlength(_t,font=_ft)>W*0.86: _tm-=1; _ft=ImageFont.truetype(FB,int(_tm))
        ct(y,_t,_ft,tuple(fc.get('proprietario_cor',(255,255,255)))); y+=int(_tm*1.25)
fin=cv2.cvtColor(np.asarray(fin),cv2.COLOR_RGB2BGR)
n=len(cenas); SEGS=[c.get('seg',SEG) for c in cenas]
# SINCRONIA COM A MUSICA: com "bpm" no config, cada cena dura um numero par de batidas (cortes caem na batida).
# Use o BPM do acervo_*.json e rode mix_acervo.sh com o 5o argumento = duracao da 1a cena (drop cai no 1o corte).
if cfg.get('bpm'):
    bt=60.0/cfg['bpm']; SEGS=[max(2,round(s/(2*bt)))*2*bt for s in SEGS]
    print('cenas sincronizadas (s):',[round(s,2) for s in SEGS],'| 1o corte em',round(SEGS[0],2),'s')
total=sum(SEGS)+FINAL
seg_f=int(SEG*FPS); xf_f=int(XF*FPS); fin_f=int(FINAL*FPS)
musica=cfg.get('musica_wav') or sys.argv[1]+'.wav'
salvar(musica,gerar(total,cfg.get('estilo','tropical'),cfg.get('seed',1)))
out=cfg['saida']
cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',musica,
     '-c:v','libx264','-preset',cfg.get('preset','medium'),'-crf',str(cfg.get('crf',18)),'-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out]
pr=subprocess.Popen(cmd,stdin=subprocess.PIPE)
_lg=cv2.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo_cortes.png'),cv2.IMREAD_UNCHANGED)
_lw=int(170*S); _lg=cv2.resize(_lg,(_lw,int(_lg.shape[0]*_lw/_lg.shape[1])),interpolation=cv2.INTER_AREA)
_la=(_lg[...,3:4].astype(np.float32)/255)*0.6; _lc=_lg[...,:3].astype(np.float32)
_lx=W-_lw-int(40*S); _ly=int(150*S)
def marca(fr):
    if not cfg.get('marca',False): return fr  # Cristiano 02/12: sem logomarca sobre as fotos
    r=fr[_ly:_ly+_lc.shape[0],_lx:_lx+_lw]; fr[_ly:_ly+_lc.shape[0],_lx:_lx+_lw]=r*(1-_la)+_lc*_la; return fr
def scene_frame(i,k):
    sf=int(SEGS[i]*FPS); t=k/(sf+xf_f); c=cenas[i]
    if c.get('efeito')=='bumerangue': t=1-abs(2*min(t,1)-1)   # vai e volta (pan/zoom)
    global MOV,FOCO; MOV=c.get('mov'); FOCO=c.get('foco',0.5)
    fr=frame_of(prepped[i],min(t,1),c.get('rev',i%2==1),c.get('zoom')).astype(np.float32)
    L=layers[i]
    if L is not None:
        rgb,a=L
        if i==0: op=(1 if cfg.get('capa_no_gancho') else min(1,k/(0.25*FPS))) * (1 if k<2.6*FPS else max(0,1-(k-2.6*FPS)/(0.3*FPS)))
        else: op=min(1,max(0,(k-0.25*FPS)/(0.3*FPS)))
        if op>0:
            # dark gradient behind text for legibility
            fr=fr*(1-a*op)+rgb*(a*op)
    if SEGUE is not None and i==SEGUE[2]:
        op=min(1,max(0,(k-0.2*FPS)/(0.25*FPS)))
        if op>0: fr=fr*(1-SEGUE[1]*op)+SEGUE[0]*SEGUE[1]*op
    return marca(fr)
ZF,ZA,ZB=(12,0.6,0.10) if cfg.get('zoom_forte') else (20,0.3,0.05)
def zoomblur(img,z,amt):
    # amplia o quadro (z) e soma copias em escalas crescentes = desfoque radial de zoom (amt = intensidade)
    hh,ww=img.shape[:2]; acc=np.zeros_like(img); m=5
    for j in range(m):
        zz=z*(1+amt*j/(m-1)); cw,ch=int(ww/zz),int(hh/zz); x0,y0=(ww-cw)//2,(hh-ch)//2
        acc+=cv2.resize(img[y0:y0+ch,x0:x0+cw],(ww,hh),interpolation=cv2.INTER_LINEAR)
    return acc/m
total_frames=0
for i in range(n):
    sf=int(SEGS[i]*FPS)
    for k in range(sf):
        fr=scene_frame(i,k)
        tr=cenas[i].get('trans','fade')
        if i>0 and tr=='fade' and k<xf_f:
            prev=scene_frame(i-1,int(SEGS[i-1]*FPS)+k); al=k/xf_f; fr=prev*(1-al)+fr*al
        if i>0 and tr=='whip' and k<9:   # CHICOTE COM DESFOQUE (0,3 s): passagem lateral com borrao horizontal
            prev=scene_frame(i-1,int(SEGS[i-1]*FPS)+k); al=ease(k/9); off=int(al*W)
            comp=np.empty_like(fr); comp[:,:W-off]=prev[:,off:]; comp[:,W-off:]=fr[:,:off]
            kx=int(1+110*S*np.sin(np.pi*(k+0.5)/9)); fr=cv2.blur(comp,(kx,1))
        if i==n-1 and CONT:
            rem=sf-k
            if rem<=int(1.5*FPS):
                dg=min(3,max(1,int(np.ceil(rem/(0.5*FPS))))); rgb_,a_=CONT[dg]; fr=fr*(1-a_)+rgb_*a_
        if i>0 and tr=='whip_v' and k<9:   # CHICOTE VERTICAL (12/12): a cena nova sobe por baixo com borrao vertical
            prev=scene_frame(i-1,int(SEGS[i-1]*FPS)+k); al=ease(k/9); off=int(al*H)
            comp=np.empty_like(fr); comp[:H-off]=prev[off:]; comp[H-off:]=fr[:off]
            ky=int(1+150*S*np.sin(np.pi*(k+0.5)/9)); fr=cv2.blur(comp,(1,ky))
        if i>0 and tr=='piscar' and k<12:   # 14/12 PISCAR DE OLHO (estilo TV): palpebras fecham na cena anterior e abrem na nova
            if k<6: src=scene_frame(i-1,int(SEGS[i-1]*FPS)+k); op=1-ease((k+1)/6)
            else: src=fr; op=ease((k-5)/6)
            yy,xx=np.ogrid[:H,:W]; hh_=max(1.0,op*H*0.62); ww_=W*0.78
            m=((xx-W/2)/ww_)**2+((yy-H/2)/hh_)**2; m=np.clip((1.0-m)*6,0,1).astype(np.float32)[...,None]
            bl=cv2.GaussianBlur(src,(0,0),max(0.1,6*(1-op))); fr=bl*m
        if i>0 and tr in ('entra_esq','entra_dir') and k<9:   # 14/12 (Cristiano): imagem nova ENTRA pela esquerda/direita empurrando a anterior, rapida e limpa (sem borrao); alternar os lados
            prev=scene_frame(i-1,int(SEGS[i-1]*FPS)+k); off=int(ease((k+1)/9)*W); comp=np.empty_like(fr)
            if tr=='entra_esq': comp[:,off:]=prev[:,:W-off]; comp[:,:off]=fr[:,W-off:]
            else: comp[:,:W-off]=prev[:,off:]; comp[:,W-off:]=fr[:,:off]
            fr=comp
        if i>0 and tr=='flash' and k<6:
            fr=fr*(k/6)+255*(1-k/6)
        if i>0 and tr=='punch' and k<8:
            z=1.12-0.12*(k/8); hh,ww=fr.shape[:2]; cw,ch=int(ww/z),int(hh/z); x0,y0=(ww-cw)//2,(hh-ch)//2
            fr=cv2.resize(fr[y0:y0+ch,x0:x0+cw],(ww,hh)); fr=cv2.GaussianBlur(fr,(0,0),max(0.1,3*(1-k/8)))
        if i>0 and tr=='zoom' and k<ZF:   # ZOOM THROUGH (Cristiano 08/12): mergulha na cena anterior com desfoque radial e sai na nova
            # suave por padrao (Cristiano: 'giro muito rapido'): 0,7 s e zoom ate 1,3x; "zoom_forte": true no config = 0,4 s e 1,6x
            h_=ZF//2
            if k<h_: src=scene_frame(i-1,int(SEGS[i-1]*FPS)+k); z=1+ZA*ease(k/h_)
            else: src=fr; z=1+ZA-ZA*ease((k-h_)/h_)
            fr=zoomblur(src,z,ZB*(1-abs(k-h_+0.5)/(h_+0.5)))
        pr.stdin.write(np.clip(selo(fr),0,255).astype(np.uint8).tobytes()); total_frames+=1
for k in range(fin_f):
    if k<xf_f:
        prev=scene_frame(n-1,int(SEGS[-1]*FPS)+k); al=k/xf_f; fr=prev*(1-al)+fin*al
    else: fr=fin
    pr.stdin.write(np.clip(selo(fr),0,255).astype(np.uint8).tobytes()); total_frames+=1
pr.stdin.close(); pr.wait()
print('ok',out,total_frames/FPS,'s', os.path.getsize(out)//1024//1024,'MB')
