"""Monta video 9:16 a partir de takes reais (pastas de frames 576x1024), com transicoes, textos, tela final e musica.
uso: python3 tour.py config.json
"""
import json, sys, os, subprocess, numpy as np, cv2
sys.path.insert(0, '/home/claude/cortes-midia/automacao')
from PIL import Image, ImageDraw, ImageFont
from musica import gerar as _gerar1, salvar
import musica2
def gerar(d,e='tropical',seed=1):
    return musica2.gerar(d,e,seed) if e in musica2.STYLES else _gerar1(d,e,seed)
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FR='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FI='/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf'
cfg=json.load(open(sys.argv[1])); base=cfg['base']
W,H=1080,1920; FPS=30; XF=int(cfg.get('xf',0.33)*FPS); FINAL=3.6
def grade(img,warm=0.0):
    img=cv2.convertScaleAbs(img,alpha=cfg.get('contraste',1.06),beta=cfg.get('brilho',8))
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV).astype(np.float32); hsv[...,1]*=cfg.get('sat',1.12); hsv[...,1]=np.clip(hsv[...,1],0,255)
    img=cv2.cvtColor(hsv.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)
    if warm: img[...,2]*=1+warm; img[...,0]*=1-warm
    return np.clip(img,0,255)
def up(img):
    big=img if img.shape[1]==W and img.shape[0]==H else cv2.resize(img,(W,H),interpolation=cv2.INTER_CUBIC)
    if img.shape[1]>=W: bl=cv2.GaussianBlur(big,(0,0),1.2); return cv2.addWeighted(big,1.2,bl,-0.2,0)
    bl=cv2.GaussianBlur(big,(0,0),1.6); return cv2.addWeighted(big,1.45,bl,-0.45,0)
def text_layer(lines, y, sizes, colors=None, bold=None):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for i,(t,sz) in enumerate(zip(lines,sizes)):
        f=ImageFont.truetype(FB if (bold is None or bold[i]) else FR,sz)
        w=d.textlength(t,font=f); x=(W-w)/2; c=(colors[i] if colors else (255,255,255))
        for o in (4,3): d.text((x+o,y+o),t,font=f,fill=(0,0,0,150))
        d.text((x,y),t,font=f,fill=c+(255,)); y+=int(sz*1.18)
    a=np.asarray(im).astype(np.float32)/255; al=a[...,3]
    halo=np.clip(cv2.GaussianBlur(cv2.dilate(al,np.ones((25,25),np.uint8)),(0,0),22)*1.4,0,1)*0.5
    rgb=a[...,:3][...,::-1]*255; A=np.clip(al+halo*(1-al),0,1)
    C=np.where(A[...,None]>0,(rgb*al[...,None])/np.maximum(A[...,None],1e-4),0)
    return C,A[...,None]
cache={}
def src(c,i):
    k=(c,i)
    if k not in cache:
        if len(cache)>60: cache.clear()
        j=i; im=None
        while im is None and j>0:
            im=cv2.imread(cfg.get("fmt","{base}/c{c}/{i:04d}.png").format(base=base,c=c,i=j)); j-=1
        cache[k]=im
    return cache[k]
# constroi lista de frames de cada segmento (indices fracionarios -> nearest)
segs=cfg['segs']
def seg_frames(s):
    n=int((s['b']-s['a'])/s['speed'])+1
    return [min(s['b'],int(round(s['a']+k*s['speed']))) for k in range(n)]
plan=[seg_frames(s) for s in segs]
layers=[]
for i,s in enumerate(segs):
    if i==0:
        ls=cfg['gancho'].split('\n'); lines=ls+([cfg['gancho_sub']] if cfg.get('gancho_sub') else [])
        sizes=[84]*len(ls)+([40] if cfg.get('gancho_sub') else [])
        layers.append(text_layer(lines,330,sizes,[(255,255,255)]*len(ls)+[(190,235,255)],[True]*len(ls)+[False]))
    elif s.get('texto'):
        lines=[s['texto']]+([s['sub']] if s.get('sub') else [])
        layers.append(text_layer(lines,s.get('ty',1200),[66]+([38] if s.get('sub') else []),[(255,255,255),(215,235,255)],[True,False]))
    else: layers.append(None)
fc=cfg['final']
fin=Image.new('RGB',(W,H),(14,20,40)); d=ImageDraw.Draw(fin)
def ct(y,t,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
logo=Image.open('/home/claude/cortes-midia/automacao/logo_cortes.png').convert('RGBA'); lw=620; logo=logo.resize((lw,int(logo.height*lw/logo.width)))
fin.paste(logo,((W-lw)//2,250),logo)
y=250+logo.height+30
d.line([(W/2-220,y),(W/2+220,y)],fill=(0,215,255),width=5); y+=40
ct(y,'Realizando o seu sonho',ImageFont.truetype(FI,48),(200,230,255)); y+=120
ct(y,fc['titulo'],ImageFont.truetype(FB,60),(255,255,255)); y+=85
ct(y,fc['local'],ImageFont.truetype(FR,44),(210,220,235)); y+=115
ct(y,fc['preco'],ImageFont.truetype(FB,90),(0,220,255)); y+=120
if fc.get('extra'): ct(y,fc['extra'],ImageFont.truetype(FR,42),(255,255,255)); y+=100
ct(y,'WhatsApp (21) 97662-0027',ImageFont.truetype(FB,56),(255,255,255)); y+=80
ct(y,'Cristiano Côrtes · CRECI 78491',ImageFont.truetype(FR,40),(210,220,235)); y+=60
if fc.get('codigo'): ct(y,'cód. '+fc['codigo'],ImageFont.truetype(FR,36),(170,190,215))
fin=cv2.cvtColor(np.asarray(fin),cv2.COLOR_RGB2BGR).astype(np.float32)
warm=cfg.get('warm',0.0)
yy,xx=np.mgrid[0:H,0:W]; VIN=(1-0.35*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2).astype(np.float32)[...,None]; del yy,xx
def render(i,k):
    s=segs[i]; fr_idx=plan[i][min(k,len(plan[i])-1)]
    img=grade(src(s['c'],fr_idx),warm)
    z0,z1=s.get('zoom',[1.0,1.0]); t=k/max(1,len(plan[i])-1); z=z0+(z1-z0)*t
    if z!=1.0:
        h,w=img.shape[:2]; cw,ch=int(w/z),int(h/z); x=(w-cw)//2; y=(h-ch)//2; img=cv2.resize(img[y:y+ch,x:x+cw],(w,h))
    fr=up(img)
    if cfg.get('vinheta'): fr=fr*VIN
    L=layers[i]
    if L is not None:
        rgb,a=L; n=len(plan[i])
        if i==0: op=min(1,k/8)*(1 if k<n-12 else max(0,(n-k)/12))
        else: op=min(1,max(0,(k-6)/9))*(1 if k<n-6 else max(0,(n-k)/6))
        if op>0: fr=fr*(1-a*op)+rgb*(a*op)
    if s.get('escurece_fim'):
        n=len(plan[i]); r=max(0,(k-(n-s['escurece_fim']))/s['escurece_fim'])
        fr=fr*(1-0.75*r)
    if s.get('barras') and k<s['barras']:
        bh=int(H*(1-9/16*2.35/ (16/9))*0.0)+190; fr[:bh]=0; fr[-bh:]=0
    return np.clip(fr,0,255)
def blur_h(img,amt):
    k=max(3,int(amt)|1); ker=np.zeros((1,k),np.float32); ker[0,:]=1/k; return cv2.filter2D(img,-1,ker)
def trans(kind,a,b,al):
    if kind=='fade': return a*(1-al)+b*al
    if kind=='black': return a*max(0,1-2*al) if al<0.5 else b*min(1,2*al-1)
    if kind=='flash':
        base=a if al<0.5 else b; wv=1-abs(al-0.5)*2; return base*(1-wv)+255*wv
    if kind=='whip':
        sh=int(al*W); m=np.concatenate([a[:,sh:],b[:,:sh]],1) if sh>0 else a
        return blur_h(m,60*np.sin(np.pi*al)+3)
    if kind=='zoom':
        z=1+0.5*al if al<0.5 else 1+0.5*(1-al); base=a if al<0.5 else b
        cw,ch=int(W/z),int(H/z); x=(W-cw)//2; y=(H-ch)//2
        r=cv2.resize(base[y:y+ch,x:x+cw],(W,H)); return cv2.GaussianBlur(r,(0,0),1+4*np.sin(np.pi*al))
    if kind=='spin':
        ang=(al*2-1)*25*(1-abs(al*2-1)) ; base=a if al<0.5 else b; z=1+0.35*np.sin(np.pi*al)
        M=cv2.getRotationMatrix2D((W/2,H/2),ang,z); r=cv2.warpAffine(base,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        return cv2.GaussianBlur(r,(0,0),0.5+5*np.sin(np.pi*al))
    if kind=='glitch':
        base=a if al<0.5 else b; o=int(28*np.sin(np.pi*al)); r=base.copy()
        r[...,2]=np.roll(base[...,2],o,1); r[...,0]=np.roll(base[...,0],-o,1)
        for _ in range(4):
            y=np.random.randint(0,H-80); hh=np.random.randint(20,80); r[y:y+hh]=np.roll(r[y:y+hh],np.random.randint(-60,60),1)
        return r
    if kind=='leak':
        m=a*(1-al)+b*al; wv=np.sin(np.pi*al)
        yy,xx=np.mgrid[0:H:8,0:W:8]; g=np.exp(-(((xx-W*(0.2+0.6*al))/(W*0.45))**2+((yy-H*0.3)/(H*0.5))**2))
        g=cv2.resize(g.astype(np.float32),(W,H))[...,None]; leak=np.array([90,170,255],np.float32)
        return np.clip(m+g*leak*wv*0.9,0,255)
    if kind=='slide':
        sh=int((1-(1-al)**2)*H); return np.concatenate([a[sh:],b[:sh]],0) if sh>0 else a
    return b
total=sum(len(p) for p in plan)+int(FINAL*FPS)
musica=sys.argv[1]+'.wav'; salvar(musica,gerar(total/FPS+0.5,cfg.get('estilo','tropical'),cfg.get('seed',1)))
out=cfg['saida']
pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',musica,
     '-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
for i in range(len(segs)):
    n=len(plan[i]); kind=segs[i].get('trans','fade')
    for k in range(n):
        fr=render(i,k)
        if i>0 and k<XF:
            fr=trans(kind,render(i-1,len(plan[i-1])-1),fr,(k+1)/(XF+1))
        pr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
last=render(len(segs)-1,len(plan[-1])-1)
for k in range(int(FINAL*FPS)):
    fr=trans('fade',last,fin,min(1,(k+1)/(XF+1))) if k<XF else fin
    pr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
pr.stdin.close(); pr.wait(); os.remove(musica)
print('ok',out,round(total/FPS,1),'s')
