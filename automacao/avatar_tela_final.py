#!/usr/bin/env python3
"""Tela final padrao da Imobiliaria Cortes (mesmo estilo do video_efeitos.py): logo dourada, WhatsApp, CRECI, pergunta e seguir."""
import sys
from PIL import Image, ImageDraw, ImageFont
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FR='/usr/share/fonts/opentype/inter/Inter-Medium.otf'; FI='/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf'
LOGO='/home/claude/cortes-midia/automacao/logo_cortes_dourada.png'
def card(out, handle, pergunta='Entrada ou parcela? Comenta 👇'.replace(' 👇','')):
    W,H=1080,1920; im=Image.new('RGB',(W,H),(6,10,24)); d=ImageDraw.Draw(im)
    def ct(y,t,f,c): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c)
    L=Image.open(LOGO).convert('RGBA'); lw=520; L=L.resize((lw,int(L.size[1]*lw/L.size[0])),Image.LANCZOS)
    y=385; im.paste(L,((W-lw)//2,y),L); y+=L.size[1]+30
    ct(y,'Realizando o seu sonho',ImageFont.truetype(FI,42),(229,190,110)); y+=110
    ct(y,'Tire suas dúvidas sobre financiamento',ImageFont.truetype(FB,50),(255,255,255)); y+=100
    ct(y,'WhatsApp (21) 97662-0027',ImageFont.truetype(FB,62),(255,255,255)); y+=88
    ct(y,'Cristiano Côrtes · CRECI 78491',ImageFont.truetype(FR,40),(210,220,235)); y+=100
    ct(y,pergunta,ImageFont.truetype(FB,52),(255,214,90)); y+=78
    ct(y,f'Segue {handle} pra mais dicas',ImageFont.truetype(FR,36),(200,230,255))
    im.save(out)
if __name__=='__main__': card(sys.argv[1], sys.argv[2])
