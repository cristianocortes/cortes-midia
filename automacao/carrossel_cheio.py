"""Carrossel Instagram/Facebook 4:5 (1080x1350) em TELA CHEIA: a foto preenche a tela toda (sem faixa desfocada).
Uso: python3 carrossel_cheio.py config.json
config: {"fotos":[{"arquivo":"orig/01.jpg","t1":"TITULO","sub":"subtitulo","x":0.5}...],
         "final":{"titulo":"...","local":"Bairro · Cidade-RJ","preco":"R$ ...","extra":"..."},
         "saida":"out/nome"}  -> out/nome_01.jpg ... (ultima = tela final com contato)
 x = centro do recorte na largura da foto (0..1). Para foto COM logo no meio use x<=0.21 ou x>=0.79.
"""
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FR='/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FI='/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf'
W,H=1080,1350
cfg=json.load(open(sys.argv[1]))
def ctext(d,y,txt,font,fill='white'):
    w=d.textlength(txt,font=font)
    for o in (4,2): d.text(((W-w)/2+o,y+o),txt,font=font,fill=(0,0,0,170))
    d.text(((W-w)/2,y),txt,font=font,fill=fill)
def cover(im,xc):
    s=max(W/im.width,H/im.height); nw,nh=int(im.width*s+0.5),int(im.height*s+0.5)
    im=im.resize((nw,nh),Image.LANCZOS)
    x=int(min(max(0,xc*nw-W/2),nw-W)); y=(nh-H)//2
    return im.crop((x,y,x+W,y+H))
def slide(sc,first):
    im=Image.open(sc['arquivo']).convert('RGB')
    im=ImageEnhance.Color(im).enhance(1.08); im=ImageEnhance.Contrast(im).enhance(1.04); im=ImageEnhance.Sharpness(im).enhance(1.15)
    c=cover(im,sc.get('x',0.5)).convert('RGBA')
    # degrade escuro no topo para o titulo
    g=Image.new('L',(1,H));
    for y in range(H): g.putpixel((0,y),int(max(0,170*(1-y/430))) if y<430 else 0)
    shade=Image.new('RGBA',(W,H),(0,0,0,0)); shade.putalpha(g.resize((W,H)))
    c=Image.alpha_composite(c,shade); d=ImageDraw.Draw(c,'RGBA')
    big=ImageFont.truetype(FB,76 if first else 62); sm=ImageFont.truetype(FR,38)
    y=70
    if sc.get('t1'): ctext(d,y,sc['t1'],big); y+=big.size+18
    if sc.get('sub'): ctext(d,y,sc['sub'],sm,fill=(220,240,255))
    if first:
        f2=ImageFont.truetype(FB,36); t='Arrasta pro lado  →'
        w=d.textlength(t,font=f2); d.rounded_rectangle(((W-w)/2-28,H-120,(W+w)/2+28,H-60),radius=30,fill=(0,0,0,120))
        d.text(((W-w)/2,H-112),t,font=f2,fill=(255,255,255))
    return c.convert('RGB')
def final(f):
    c=Image.new('RGB',(W,H),(10,18,38)); d=ImageDraw.Draw(c,'RGBA')
    b=ImageFont.truetype(FB,72); m=ImageFont.truetype(FB,54); r=ImageFont.truetype(FR,40); it=ImageFont.truetype(FI,40)
    y=160
    ctext(d,y,'Imobiliária Côrtes',b); y+=110
    d.line([(W/2-180,y),(W/2+180,y)],fill=(0,210,255),width=4); y+=40
    ctext(d,y,'Realizando o seu sonho',it,fill=(200,230,255)); y+=120
    ctext(d,y,f['titulo'],m); y+=75
    ctext(d,y,f['local'],r,fill=(210,220,235)); y+=110
    if f.get('preco'): ctext(d,y,f['preco'],b,fill=(0,220,255)); y+=100
    if f.get('extra'): ctext(d,y,f['extra'],r); y+=110
    ctext(d,y,'WhatsApp (21) 97662-0027',m); y+=90
    ctext(d,y,'Cristiano Côrtes · CRECI 78491',r,fill=(210,220,235))
    return c
os.makedirs(os.path.dirname(cfg['saida']) or '.',exist_ok=True)
n=len(cfg['fotos'])
for i,sc in enumerate(cfg['fotos']): slide(sc,i==0).save(f"{cfg['saida']}_{i+1:02d}.jpg",quality=92)
final(cfg['final']).save(f"{cfg['saida']}_{n+1:02d}.jpg",quality=92)
print('ok',n+1,'telas')
