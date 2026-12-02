"""Monta as 3 versões (V1 cinematográfico, V2 viral, V3 POV) a partir dos takes reais.
Uso: python3 montar.py V1|V2|V3
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/claude/cortes-midia/automacao')
from musica import gerar, salvar

D = os.path.dirname(os.path.abspath(__file__))
FB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
FR = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
FI = '/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf'
W, H, FPS = 1080, 1920, 30
os.makedirs(D + '/txt', exist_ok=True); os.makedirs(D + '/final', exist_ok=True)

IMOVEL = {'titulo': 'Casa em condomínio', 'local': 'Cotia · Guapimirim-RJ', 'preco': 'R$ 348.000',
          'extra': '2 quartos (1 suíte) · 3 vagas'}

def end_card(path, cor_fundo=(10, 16, 34)):
    im = Image.new('RGB', (W, H), cor_fundo); d = ImageDraw.Draw(im)
    logo = Image.open(D + '/logo_cortes.png').convert('RGBA')
    lw = 600; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    y = 250; im.paste(logo, ((W - lw) // 2, y), logo); y += logo.height + 40
    d.line([(W / 2 - 230, y), (W / 2 + 230, y)], fill=(0, 215, 255), width=5); y += 40
    def ct(t, f, fill, yy):
        w = d.textlength(t, font=f); d.text(((W - w) / 2, yy), t, font=f, fill=fill)
    ct('Realizando o seu sonho', ImageFont.truetype(FI, 50), (200, 230, 255), y); y += 120
    ct(IMOVEL['titulo'], ImageFont.truetype(FB, 64), (255, 255, 255), y); y += 85
    ct(IMOVEL['local'], ImageFont.truetype(FR, 44), (210, 220, 235), y); y += 110
    ct(IMOVEL['preco'], ImageFont.truetype(FB, 92), (0, 220, 255), y); y += 120
    ct(IMOVEL['extra'], ImageFont.truetype(FR, 42), (255, 255, 255), y); y += 105
    ct('WhatsApp (21) 97662-0027', ImageFont.truetype(FB, 56), (255, 255, 255), y); y += 78
    ct('Cristiano Côrtes · CRECI 78491', ImageFont.truetype(FR, 40), (210, 220, 235), y)
    im.save(path)

# segmento: (take, inicio, fim, velocidade, texto, sub)
VERSOES = {
 'V1': {  # cinematográfico de luxo, suspense
  'estilo': 'cinematic', 'seed': 21,
  'segs': [('t06', 0.0, 6.5, 0.8, 'Você não está pronto', 'para o que tem lá dentro…'),
           ('t03', 0.3, 5.4, 1.0, 'Janelões para o verde', ''),
           ('t02', 0.0, 8.0, 1.0, 'Sala e cozinha integradas', 'ambientes amplos e iluminados'),
           ('t01', 0.0, 4.6, 0.9, '2 quartos', 'sendo 1 suíte'),
           ('t07', 0.8, 8.6, 1.0, 'Cozinha e área de serviço', ''),
           ('t10', 7.8, 12.4, 0.9, 'Quintal com espaço de sobra', 'Cotia · Guapimirim-RJ')],
  'trans': ['dissolve', 'fadeblack', 'dissolve', 'zoomin', 'fadeblack'], 'td': 0.7,
  'pos': 'eq=contrast=1.08:saturation=1.12,colorbalance=rs=0.04:gs=0.01:bs=-0.03:rm=0.03:bm=-0.02,vignette=PI/5,noise=alls=3:allf=t',
  'barras': 3.2,
 },
 'V2': {  # viral rápido
  'estilo': 'tropical', 'seed': 33,
  'segs': [('t08', 3.0, 9.0, 2.0, 'Você moraria aqui?', 'responde SIM ou NÃO 👇'),
           ('t05', 0.0, 8.7, 3.0, 'Sala + cozinha americana', ''),
           ('t09', 0.0, 6.3, 2.5, '2 quartos', '1 suíte'),
           ('t07', 0.0, 8.7, 3.0, 'Cozinha + serviço', ''),
           ('t03', 0.0, 5.5, 2.2, 'Janelão', ''),
           ('t10', 0.0, 12.4, 3.0, 'Condomínio fechado', '3 vagas · aceita pet')],
  'trans': ['fadewhite', 'slideleft', 'fadewhite', 'zoomin', 'slideup'], 'td': 0.25,
  'pos': 'eq=contrast=1.1:saturation=1.25:brightness=0.02', 'barras': 0,
 },
 'V3': {  # POV / tour imersivo
  'estilo': 'lofi', 'seed': 44,
  'segs': [('t10', 0.0, 6.0, 2.0, 'POV: você chegando', 'na sua casa nova em Guapimirim'),
           ('t02', 3.5, 8.0, 1.2, 'Sala com cozinha americana', ''),
           ('t07', 2.5, 8.7, 1.3, 'Área de serviço', ''),
           ('t09', 0.0, 6.3, 1.2, 'Quarto iluminado', ''),
           ('t03', 0.0, 5.5, 1.0, 'Espera até ver os fundos…', ''),
           ('t06', 5.6, 11.9, 0.9, 'Área coberta enorme', 'pro churrasco de domingo')],
  'trans': ['slideleft', 'wipeleft', 'circleopen', 'fadeblack', 'radial'], 'td': 0.5,
  'pos': 'eq=brightness=0.04:saturation=1.12:gamma=1.04,colorbalance=rs=0.02:bs=-0.01', 'barras': 0,
 },
}

def esc(s):
    return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", "’").replace('%', '\\%')

def build(v):
    cfg = VERSOES[v]; segs = cfg['segs']; td = cfg['td']
    end_card(f'{D}/txt/end_{v}.png')
    inputs = []; filt = []; durs = []
    for i, (tk, a, b, sp, t1, t2) in enumerate(segs):
        inputs += ['-i', f'{D}/src/{tk}.mp4']
        dur = (b - a) / sp; durs.append(dur)
        blur = ',tmix=frames=3:weights=1 2 1' if sp >= 2 else ''
        txt = ''
        if t1:
            f1 = f'{D}/txt/{v}_{i}_1.txt'; open(f1, 'w').write(t1.replace('👇', '').strip())
            fade = f"if(lt(t,0.25),0,if(lt(t,0.55),(t-0.25)/0.3,if(gt(t,{dur-0.35:.2f}),max(0,({dur:.2f}-t)/0.35),1)))"
            size = 84 if i == 0 else 70
            y1 = 300 if i == 0 else 1180
            txt += (f",drawtext=fontfile={FB}:textfile={f1}:fontsize={size}:fontcolor=white:x=(w-text_w)/2:y={y1}"
                    f":box=1:boxcolor=black@0.30:boxborderw=22:shadowcolor=black@0.6:shadowx=4:shadowy=4:alpha='{fade}'")
            if t2:
                f2 = f'{D}/txt/{v}_{i}_2.txt'; open(f2, 'w').write(t2.replace('👇', '').strip())
                txt += (f",drawtext=fontfile={FR}:textfile={f2}:fontsize=42:fontcolor=0xD8F0FF:x=(w-text_w)/2:y={y1 + size + 22}"
                        f":box=1:boxcolor=black@0.30:boxborderw=12:shadowcolor=black@0.6:shadowx=3:shadowy=3:alpha='{fade}'")
        filt.append(f"[{i}:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{sp},fps={FPS},scale={W}:{H}:flags=lanczos,"
                    f"eq=brightness=0.03:contrast=1.05:saturation=1.15:gamma=1.03"
                    f"{',colortemperature=temperature=5200:mix=0.6' if tk == 't07' else ''},unsharp=5:5:0.7:3:3:0.3{blur}"
                    f"{txt},format=yuv420p,setsar=1[s{i}]")
    # end card
    n = len(segs); END = 3.6
    inputs += ['-loop', '1', '-t', str(END + 1), '-i', f'{D}/txt/end_{v}.png']
    filt.append(f'[{n}:v]fps={FPS},scale={W}:{H},format=yuv420p,setsar=1[s{n}]')
    durs.append(END + 1)
    trans = cfg['trans'] + ['fade']
    # chain xfade
    acc = durs[0]; prev = 's0'
    for i in range(1, n + 1):
        d = td if i < n else 0.5
        off = acc - d
        filt.append(f'[{prev}][s{i}]xfade=transition={trans[i - 1]}:duration={d}:offset={off:.3f}[x{i}]')
        acc = off + durs[i]; prev = f'x{i}'
    total = acc - 1.0  # card is END s long on screen
    card_start = total - END
    post = cfg['pos']
    bars = ''
    if cfg['barras']:
        bb = cfg['barras']
        bars = (f",drawbox=x=0:y=0:w=iw:h=230:color=black:t=fill:enable='lt(t,{bb})'"
                f",drawbox=x=0:y=ih-230:w=iw:h=230:color=black:t=fill:enable='lt(t,{bb})'")
    filt.append(f'[{prev}]trim=0:{total:.3f},{post}{bars}[base]')
    # logo pequena canto sup. direito, 60%, com sombra, some antes da tela final
    inputs += ['-i', f'{D}/logo_cortes.png']
    li = n + 1
    filt.append(f"[{li}:v]format=rgba,scale=170:-1,colorchannelmixer=aa=0.6[lg]")
    filt.append(f"[base][lg]overlay=x=W-w-40:y=110:enable='lt(t,{card_start - 0.3:.2f})'[outv]")
    wav = f'{D}/txt/musica_{v}.wav'
    for extra in [0, 0.1, 0.2, 0.3, 0.45, 0.6, 0.8]:
        try:
            salvar(wav, gerar(total + extra, cfg['estilo'], cfg['seed'])); break
        except ValueError:
            continue
    inputs += ['-i', wav]
    out = f"{D}/final/casa_cotia_154218_{v}_{ {'V1':'cinematografico','V2':'viral','V3':'pov'}[v] }.mp4".replace(' ', '')
    cmd = ['ffmpeg', '-loglevel', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(filt), '-map', '[outv]', '-map', f'{n + 2}:a',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-maxrate', '14M', '-bufsize', '28M', '-pix_fmt', 'yuv420p', '-r', str(FPS),
           '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out]
    subprocess.run(cmd, check=True)
    print(v, 'ok', out, round(total, 1), 's', os.path.getsize(out) // 1024 // 1024, 'MB')

if __name__ == '__main__':
    for v in sys.argv[1:]: build(v)
