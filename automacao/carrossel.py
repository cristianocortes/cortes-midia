"""Carrossel vertical: Instagram 4:5 (1080x1350) e TikTok 9:16 (1080x1920).
Foto inteira no centro + fundo da propria foto desfocado; titulo curto em cada tela; tela final com contato.
Uso: python3 carrossel.py config.json
config: {"fotos":[{"arquivo":"clean/01.jpg","t1":"TITULO","t2":"","sub":"subtitulo"}...],
         "final":{"titulo":"...","local":"Bairro · Cidade-RJ","preco":"R$ ...","extra":"Documentação OK"},
         "saida":"out/nome"}   -> gera out/nome_ig_01.jpg... e out/nome_tt_01.jpg...
"""
import json, sys, os
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FR='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FI='/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf'
cfg=json.load(open(sys.argv[1]))
def bg(im,W,H):
    s=max(W/im.width,H/im.height); b=im.resize((int(im.width*s)+2,int(im.height*s)+2),Image.LANCZOS)
    l=(b.width-W)//2; t=(b.height-H)//2; b=b.crop((l,t,l+W,t+H)).filter(ImageFilter.GaussianBlur(40))
    return ImageEnhance.Brightness(b).enhance(0.55)
def ctext(d,y,txt,font,W,fill='white'):
    w=d.textlength(txt,font=font); d.text(((W-w)/2+3,y+3),txt,font=font,fill=(0,0,0,150)); d.text(((W-w)/2,y),txt,font=font,fill=fill)
def slide(sc,W,H,first,top):
    im=Image.open(sc['arquivo']).convert('RGB')
    im=ImageEnhance.Color(im).enhance(1.08); im=ImageEnhance.Contrast(im).enhance(1.04); im=ImageEnhance.Sharpness(im).enhance(1.15)
    c=bg(im,W,H); fh=int(im.height*W/im.width)
    if fh>H*0.72:  # foto vertical: limita altura
        fh=int(H*0.72); fw=int(im.width*fh/im.height)
    else: fw=W
    ph=im.resize((fw,fh),Image.LANCZOS); py=(H-fh)//2+(40 if H>1500 else 30); c.paste(ph,((W-fw)//2,py))
    d=ImageDraw.Draw(c,'RGBA'); big=ImageFont.truetype(FB,78 if first else 64); sm=ImageFont.truetype(FR,36)
    lines=[x for x in (sc.get('t1'),sc.get('t2')) if x]; lh=big.size+10
    block=len(lines)*lh+(sm.size+14 if sc.get('sub') else 0)
    y=max(top,(top+py-block)//2)
    for L in lines: ctext(d,y,L,big,W); y+=lh
    if sc.get('sub'): ctext(d,y+4,sc['sub'],sm,W,fill=(220,240,255))
    by=py+fh+(24 if H<1500 else 40); f2=ImageFont.truetype(FR,32)
    ctext(d,by,'Arrasta pro lado  →' if first else 'Imobiliária Côrtes',f2,W,fill=(180,235,255) if first else (200,215,235))
    return c
def final(f,W,H,top):
    c=Image.new('RGB',(W,H),(10,18,38)); d=ImageDraw.Draw(c)
    b=ImageFont.truetype(FB,72); m=ImageFont.truetype(FB,54); r=ImageFont.truetype(FR,40); it=ImageFont.truetype(FI,40)
    y=top+(60 if H<1500 else 140)
    ctext(d,y,'Imobiliária Côrtes',b,W); y+=110
    d.line([(W/2-180,y),(W/2+180,y)],fill=(0,210,255),width=4); y+=40
    ctext(d,y,'Realizando o seu sonho',it,W,fill=(200,230,255)); y+=120
    ctext(d,y,f['titulo'],m,W); y+=75
    ctext(d,y,f['local'],r,W,fill=(210,220,235)); y+=110
    if f.get('preco'): ctext(d,y,f['preco'],b,W,fill=(0,220,255)); y+=100
    if f.get('extra'): ctext(d,y,f['extra'],r,W); y+=120
    ctext(d,y,'WhatsApp (21) 97662-0027',m,W); y+=90
    ctext(d,y,'Cristiano Côrtes · CRECI 78491',r,W,fill=(210,220,235))
    return c
os.makedirs(os.path.dirname(cfg['saida']) or '.',exist_ok=True)
for fmt,(W,H,ts) in {'ig':(1080,1350,40),'tt':(1080,1920,250)}.items():
    n=len(cfg['fotos'])
    for i,sc in enumerate(cfg['fotos']): slide(sc,W,H,i==0,ts).save(f"{cfg['saida']}_{fmt}_{i+1:02d}.jpg",quality=92)
    final(cfg['final'],W,H,ts).save(f"{cfg['saida']}_{fmt}_{n+1:02d}.jpg",quality=92)
print('ok')
