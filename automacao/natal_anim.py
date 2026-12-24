"""Video institucional de NATAL da Imobiliaria Cortes (Cristiano 23/12/2026): HTML animado quadro a quadro (Playwright).
Fundo azul-escuro da marca, neve e luzes douradas, textos entrando em sequencia, logo dourada no fim. Sem fotos de imovel.
uso: python3 natal_anim.py BPM saida_mudo.mp4 [pasta_fontes]   (pasta_fontes = onde esta node_modules/@fontsource)
Fontes: npm i @fontsource/playfair-display @fontsource/great-vibes @fontsource/montserrat
Musica: so do acervo (mix_acervo.sh), nunca gerada."""
import sys, base64, asyncio, pathlib, subprocess, shutil, json
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
BPM = float(sys.argv[1]); OUT = sys.argv[2]
FS = (pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else D) / 'node_modules/@fontsource').resolve()
FPS = 30; B = 60.0 / BPM
def ff(fam, p, w, st='normal'):
    return f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{p}') format('woff2');font-weight:{w};font-style:{st}}}"
FONTS = ''.join([ff('GV', 'great-vibes/files/great-vibes-latin-400-normal.woff2', 400),
                 ff('PF', 'playfair-display/files/playfair-display-latin-900-normal.woff2', 900),
                 ff('PF', 'playfair-display/files/playfair-display-latin-700-italic.woff2', 700, 'italic'),
                 ff('MS', 'montserrat/files/montserrat-latin-500-normal.woff2', 500),
                 ff('MS', 'montserrat/files/montserrat-latin-700-normal.woff2', 700),
                 ff('MS', 'montserrat/files/montserrat-latin-800-normal.woff2', 800)])
LOGO = 'data:image/png;base64,' + base64.b64encode((D / 'logo_cortes_dourada.png').read_bytes()).decode()
WA = '<svg viewBox="0 0 24 24" width="1em" height="1em" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.2-.2-.4-.3z"/></svg>'
STAR = "<svg viewBox='0 0 100 100' width='210' height='210'><defs><radialGradient id='sg'><stop offset='0' stop-color='#fff6d8'/><stop offset='.55' stop-color='#f0c977'/><stop offset='1' stop-color='#c9962f'/></radialGradient></defs><path d='M50 4 61 38 96 38 68 59 79 94 50 73 21 94 32 59 4 38 39 38Z' fill='url(#sg)'/></svg>"
def _house():
    # 23/12 (Cristiano): casinha de Natal mais bonita e chamativa: telhado vermelho com neve, chamine com fumaca,
    # janelas acesas, porta com guirlanda, pisca-pisca no beiral, pinheiro enfeitado e presentes. So ilustracao (nao e imovel).
    L = []
    cols = ['#ff4b4b', '#ffd34d', '#4be37a', '#5ab8ff', '#ff8fd0']
    k = 0
    for (x0, y0, x1, y1) in [(62, 168, 200, 62), (200, 62, 338, 168)]:
        for i in range(9):
            u = (i + .5) / 9; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u + 26
            L.append(f"<circle class='lt' data-i='{k}' cx='{x:.1f}' cy='{y:.1f}' r='5.2' fill='{cols[k % 5]}'/>"); k += 1
    orn = ''.join(f"<circle class='lt' data-i='{k+j}' cx='{x}' cy='{y}' r='4.2' fill='{cols[(k+j) % 5]}'/>" for j, (x, y) in enumerate([(30, 214), (52, 232), (24, 252), (46, 266), (36, 188)]))
    return ("<svg viewBox='-10 20 420 300' width='700' height='500'><defs>"
      "<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff3dc'/><stop offset='1' stop-color='#e9d3a8'/></linearGradient>"
      "<linearGradient id='rf' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#c9373a'/><stop offset='1' stop-color='#8e1f25'/></linearGradient>"
      "<radialGradient id='wg'><stop offset='0' stop-color='#fff4c2'/><stop offset='.6' stop-color='#ffc85a'/><stop offset='1' stop-color='#f09a2a'/></radialGradient>"
      "<radialGradient id='halo'><stop offset='0' stop-color='rgba(255,210,120,.55)'/><stop offset='1' stop-color='rgba(255,210,120,0)'/></radialGradient>"
      "<linearGradient id='tr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#2f9a5a'/><stop offset='1' stop-color='#17633a'/></linearGradient></defs>"
      "<ellipse class='hal' cx='200' cy='210' rx='210' ry='120' fill='url(#halo)'/>"
      "<g class='smoke'><circle cx='272' cy='70' r='9' fill='rgba(255,255,255,.55)'/><circle cx='282' cy='52' r='12' fill='rgba(255,255,255,.4)'/><circle cx='296' cy='32' r='15' fill='rgba(255,255,255,.25)'/></g>"
      "<rect x='258' y='76' width='30' height='62' fill='#9b3b2e'/><path d='M258 88h30M258 102h30M258 116h30M273 76v12M266 88v14M280 102v14' stroke='#7a2b21' stroke-width='2'/><rect x='252' y='70' width='42' height='12' rx='6' fill='#fff'/>"
      "<rect x='92' y='150' width='216' height='142' fill='url(#wl)'/>"
      "<path d='M84 172 200 80 316 172Z' fill='url(#wl)'/><circle class='win' cx='200' cy='136' r='17' fill='url(#wg)' stroke='#7a4a26' stroke-width='5'/><path d='M200 119v34M183 136h34' stroke='#7a4a26' stroke-width='3'/>"
      "<path d='M38 182 200 52 362 182 344 196 200 86 56 196Z' fill='url(#rf)'/><path d='M56 196 200 86 344 196' fill='none' stroke='#6e161b' stroke-width='3'/>"
            "<path d='M56 168 200 58 344 168' fill='none' stroke='#fff' stroke-width='16' stroke-linecap='round' stroke-linejoin='round'/><ellipse cx='80' cy='160' rx='5' ry='8' fill='#fff'/><ellipse cx='110' cy='137' rx='5' ry='8' fill='#fff'/><ellipse cx='140' cy='114' rx='5' ry='8' fill='#fff'/><ellipse cx='170' cy='91' rx='5' ry='8' fill='#fff'/><ellipse cx='230' cy='91' rx='5' ry='8' fill='#fff'/><ellipse cx='260' cy='114' rx='5' ry='8' fill='#fff'/><ellipse cx='290' cy='137' rx='5' ry='8' fill='#fff'/><ellipse cx='320' cy='160' rx='5' ry='8' fill='#fff'/>"
      "<rect class='win' x='112' y='192' width='58' height='52' rx='4' fill='url(#wg)' stroke='#7a4a26' stroke-width='5'/><path d='M141 192v52M112 218h58' stroke='#7a4a26' stroke-width='4'/>"
      "<rect class='win' x='230' y='192' width='58' height='52' rx='4' fill='url(#wg)' stroke='#7a4a26' stroke-width='5'/><path d='M259 192v52M230 218h58' stroke='#7a4a26' stroke-width='4'/>"
      "<path d='M112 244h58v6h-58zM230 244h58v6h-58z' fill='#fff'/>"
      "<path d='M176 292v-62a24 24 0 0 1 48 0v62Z' fill='#7a3f1f'/><path d='M182 292v-58a18 18 0 0 1 36 0v58' fill='none' stroke='#5c2e15' stroke-width='3'/><circle cx='212' cy='262' r='3.5' fill='#f0c977'/>"
      "<circle cx='200' cy='232' r='14' fill='none' stroke='#1f8a4c' stroke-width='8'/><path d='M194 244l6-6 6 6' fill='#d62f35'/><circle cx='200' cy='243' r='3.5' fill='#d62f35'/>"
      "<ellipse cx='200' cy='300' rx='205' ry='16' fill='#fff' opacity='.95'/><path d='M182 292h36l8 10h-52Z' fill='#d9d2c4'/>"
      "<path d='M36 160 6 214h18L-2 254h22l-28 44h80l-28-44h22l-26-40h18Z' fill='url(#tr)' transform='translate(4 0)'/><rect x='34' y='296' width='12' height='10' fill='#6b3f22'/>"
      "<path d='M40 146l4 9 10 1-8 6 3 10-9-6-9 6 3-10-8-6 10-1Z' fill='#ffd34d' class='tstar'/>"
      + orn +
      "<rect x='318' y='270' width='34' height='28' rx='3' fill='#d62f35'/><rect x='332' y='270' width='6' height='28' fill='#f0c977'/><rect x='318' y='280' width='34' height='6' fill='#f0c977'/>"
      "<rect x='352' y='280' width='26' height='18' rx='3' fill='#2f6fd6'/><rect x='362' y='280' width='5' height='18' fill='#fff'/>"
      + ''.join(L) + "</svg>")
HOUSE = _house()
# 23/12 (Cristiano): chapeu de Papai Noel na logo + bolinhas de Natal penduradas, so na tela final
HAT = ("<svg viewBox='0 0 260 190' width='250' height='183'><g transform='translate(260 0) scale(-1 1)'><defs><linearGradient id='hr' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#e8403f'/><stop offset='1' stop-color='#a3151c'/></linearGradient></defs>"
       "<path d='M40 140C52 80 92 26 160 18c40-4 70 14 82 44 4 10-6 16-14 10-16-12-34-14-48-6 10 30 16 60 18 84Z' fill='url(#hr)'/>"
       "<path d='M150 30c-30 14-52 50-60 100' stroke='rgba(255,255,255,.18)' stroke-width='10' fill='none' stroke-linecap='round'/>"
       "<path class='hsn' d='M62 104C84 62 116 32 160 22c32-4 58 8 74 32' stroke='#fff' stroke-width='0' fill='none' stroke-linecap='round'/>"
       "<g class='hdots'><circle cx='96' cy='96' r='4' fill='#fff'/><circle cx='130' cy='60' r='3.5' fill='#fff'/><circle cx='120' cy='112' r='3' fill='#fff'/><circle cx='178' cy='44' r='3.5' fill='#fff'/><circle cx='150' cy='90' r='3' fill='#fff'/></g>"
       "<circle cx='236' cy='72' r='20' fill='#fff'/><circle cx='230' cy='66' r='7' fill='#f1f1f1'/>"
       "<rect x='22' y='128' width='196' height='44' rx='22' fill='#fff'/>"
       "<path d='M40 140c14-6 26 6 40 0s26 6 40 0 26 6 40 0 26 6 40 0' stroke='#e9e9ef' stroke-width='5' fill='none'/></g></svg>")
def _bola(cor, c2):
    return (f"<svg viewBox='0 0 100 120' width='100%'><defs><radialGradient id='b{cor[1:]}' cx='.35' cy='.4' r='.75'><stop offset='0' stop-color='#fff' stop-opacity='.85'/><stop offset='.18' stop-color='{cor}'/><stop offset='1' stop-color='{c2}'/></radialGradient></defs>"
            f"<rect x='38' y='4' width='24' height='16' rx='3' fill='#e5be6e'/><circle cx='50' cy='70' r='46' fill='url(#b{cor[1:]})'/>"
            f"<path d='M10 66q40 14 80 0' stroke='rgba(255,236,190,.7)' stroke-width='4' fill='none'/></svg>")
BOLAS = ''.join(f"<div class='bb' data-i='{i}' style='left:{x}px;height:{l}px;width:{w}px'><div class='str'></div><div class='bl'>{_bola(c1,c2)}</div></div>"
    for i,(x,l,w,c1,c2) in enumerate([(28,270,104,'#e23b3b','#7d0f15'),(140,150,82,'#f0c977','#9c6a1c'),(214,360,70,'#2fae63','#0d4f2b'),
                                      (800,350,70,'#3b7ee2','#0f2d7d'),(872,160,84,'#e23b3b','#7d0f15'),(960,280,100,'#2fae63','#0d4f2b')]))
def _contorno():
    # topo do icone da logo (em px da logo exibida com 720 de largura): onde a neve gruda (Cristiano 23/12)
    from PIL import Image; import numpy as np
    a = np.asarray(Image.open(D / 'logo_cortes_dourada.png').convert('RGBA'))[..., 3] > 110
    sc = 720 / a.shape[1]; pts = []
    for xd in range(232, 488, 4):
        xs = int(xd / sc); ys = np.where(a[:int(a.shape[0] * .78), max(0, xs - 3):xs + 4].any(axis=1))[0]
        if len(ys): pts.append([xd, round(float(ys[0] * sc), 1)])
    return pts
CONT = _contorno()
# cenas em batidas (cada cena = numero par de batidas): duracao generosa para dar tempo de ler (Cristiano 12/12)
SPK = "<i class='spk' data-i='0' style='left:-6%;top:8%;width:44px'><svg viewBox='0 0 40 40'><path d='M20 0C22 14 26 18 40 20 26 22 22 26 20 40 18 26 14 22 0 20 14 18 18 14 20 0Z' fill='#fff6d6'/></svg></i><i class='spk' data-i='1' style='left:100%;top:4%;width:38px'><svg viewBox='0 0 40 40'><path d='M20 0C22 14 26 18 40 20 26 22 22 26 20 40 18 26 14 22 0 20 14 18 18 14 20 0Z' fill='#fff6d6'/></svg></i><i class='spk' data-i='2' style='left:8%;top:78%;width:30px'><svg viewBox='0 0 40 40'><path d='M20 0C22 14 26 18 40 20 26 22 22 26 20 40 18 26 14 22 0 20 14 18 18 14 20 0Z' fill='#fff6d6'/></svg></i><i class='spk' data-i='3' style='left:92%;top:74%;width:34px'><svg viewBox='0 0 40 40'><path d='M20 0C22 14 26 18 40 20 26 22 22 26 20 40 18 26 14 22 0 20 14 18 18 14 20 0Z' fill='#fff6d6'/></svg></i><i class='spk' data-i='4' style='left:46%;top:-14%;width:26px'><svg viewBox='0 0 40 40'><path d='M20 0C22 14 26 18 40 20 26 22 22 26 20 40 18 26 14 22 0 20 14 18 18 14 20 0Z' fill='#fff6d6'/></svg></i><i class='spk' data-i='5' style='left:58%;top:96%;width:24px'><svg viewBox='0 0 40 40'><path d='M20 0C22 14 26 18 40 20 26 22 22 26 20 40 18 26 14 22 0 20 14 18 18 14 20 0Z' fill='#fff6d6'/></svg></i>"
CENAS = [
 (10, "<div class='star a'>{STAR}</div><div class='script a'>Feliz Natal</div><div class='sub a'>a todos os nossos <b>clientes e amigos</b></div>"),
 (12, "<div class='k a'>Que este Natal seja de</div><h1 class='a'>paz, amor e <em>família reunida</em></h1><div class='orn a'>✦ ✦ ✦</div>"),
 (12, "<h1 class='a'>Se o sonho da <em>casa própria</em></h1><div class='sub big a'>não se realizou este ano…</div>"),
 (12, "<div class='house a'>{HOUSE}</div><div class='yrw a'><div class='em'>EM</div><div class='y27'>2027{SPK}</div></div><h1 class='a'>a gente te ajuda a <em>realizar</em></h1>"),
 (16, "<div class='lw a'><img class='logo' src='{LOGO}'><svg class='lsnow' viewBox='0 0 720 402'><path class='cap' fill='#fff' d=''/><g class='fl'></g></svg><div class='hat'>{HAT}</div></div><div class='slog a'>Realizando o seu sonho</div><div class='bf a'>Boas Festas e um <b>2027</b> cheio de conquistas!</div><div class='btnw a'><div class='btn'><span class='wa'>{WA}</span>(21) 97662-0027</div></div><div class='creci a'>Cristiano Côrtes · CRECI 78491</div>"),
]
# 25/12 (Cristiano 23/12): "Qual e o seu sonho para 2027? Comenta 1, 2 ou 3" no mesmo visual de Natal, com fotos REAIS de imoveis a venda
import os
if os.environ.get('MODO') == 'sonho':
    def _f(p): return 'data:image/jpeg;base64,' + base64.b64encode(pathlib.Path(p).read_bytes()).decode()
    OP = [('1', 'Casa com piscina', 'Baía Formosa • Búzios-RJ', os.environ.get('F1', 'f1.jpg')),
          ('2', 'Sítio na natureza', 'Parada Modelo • Guapimirim-RJ', os.environ.get('F2', 'f2.jpg')),
          ('3', 'Casa com vista pro mar', 'Ferradura • Búzios-RJ', os.environ.get('F3', 'f3.jpg'))]
    if os.environ.get('OPS'): OP = [tuple(x) for x in json.loads(os.environ['OPS'])]   # [[num, titulo, local, foto], ...]
    CENAS = [(10, "<div class='star a'>{STAR}</div><div class='k a'>Qual é o seu</div><div class='script a' style='font-size:250px'>sonho</div><div class='yrw a'><div class='em'>PARA</div><div class='y27' style='font-size:220px'>2027{SPK}</div></div>")]
    for n, t, loc, f in OP:
        CENAS.append((8 if len(OP) > 3 else 10, f"<div class='opc a'><div class='card'><img class='kb' src='{_f(f)}'></div><div class='num'>{n}</div></div><h1 class='a' style='font-size:{"86" if len(t)>18 else "104"}px;white-space:nowrap'>{t}</h1><div class='loc a'>📍 {loc}</div><div class='av a'>imóvel à venda</div>"))
    CENAS.append((8, "<div class='k a'>Comenta aqui</div><div class='nums a'>"+''.join(f'<span>{o[0]}</span>' for o in OP)+"</div><div class='script a' style='font-size:150px'>e conta pra gente</div><div class='sub a'>👇 qual é o seu sonho para <b>2027</b></div>" if True else ""))
    CENAS.append((14, "<div class='lw a'><img class='logo' src='{LOGO}'><svg class='lsnow' viewBox='0 0 720 402'><path class='cap' fill='#fff' d=''/><g class='fl'></g></svg><div class='hat'>{HAT}</div></div><div class='slog a'>Realizando o seu sonho</div><div class='bf a'>Em <b>2027</b>, a gente te ajuda a realizar o seu!</div><div class='btnw a'><div class='btn'><span class='wa'>{WA}</span>(21) 97662-0027</div></div><div class='creci a'>Cristiano Côrtes · CRECI 78491</div>"))
# 24/12 (Cristiano): versao so para PROPRIETARIOS e AMIGOS, sem nenhum anuncio de imovel, mesmo ritmo/visual
if os.environ.get('MODO') == 'proprietarios':
    CENAS = [
     (10, "<div class='star a'>{STAR}</div><div class='script a'>Feliz Natal</div><div class='sub a'>aos nossos <b>clientes e amigos</b></div>"),
     (12, "<div class='k a'>Obrigado pela</div><h1 class='a'><em>confiança e parceria</em> em 2026</h1><div class='orn a'>✦ ✦ ✦</div>"),
     (12, "<div class='k a' style='font-size:50px;letter-spacing:4px'>Que o seu Natal seja de</div><h1 class='a'>paz, saúde e <em>família reunida</em></h1>"),
     (12, "<div class='house a'>{HOUSE}</div><div class='yrw a'><div class='em'>EM</div><div class='y27'>2027{SPK}</div></div><h1 class='a'>seguimos <em>juntos</em></h1>"),
     (16, "<div class='lw a'><img class='logo' src='{LOGO}'><svg class='lsnow' viewBox='0 0 720 402'><path class='cap' fill='#fff' d=''/><g class='fl'></g></svg><div class='hat'>{HAT}</div></div><div class='slog a'>Realizando o seu sonho</div><div class='bf a'>Boas Festas e um <b>2027</b> cheio de conquistas!</div><div class='btnw a'><div class='btn'><span class='wa'>{WA}</span>(21) 97662-0027</div></div><div class='creci a'>Cristiano Côrtes · CRECI 78491</div>"),
    ]
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#060f2c;font-family:MS;color:#fff}
#bg{position:absolute;inset:0}
.scene{position:absolute;inset:0;opacity:0}
.col{position:absolute;left:60px;right:60px;top:300px;bottom:470px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:34px;text-align:center}
.a{opacity:0}
.script{font-family:GV;font-size:310px;line-height:.95;color:#f0c977;text-shadow:0 0 40px rgba(240,201,119,.45),0 6px 24px rgba(0,0,0,.6)}
h1{font-family:PF;font-weight:900;font-size:128px;line-height:1.04;text-shadow:0 4px 24px rgba(0,0,0,.6)}
h1 em{font-style:normal;color:#f0c977}
.k{color:#e5be6e;font-weight:800;letter-spacing:6px;font-size:60px;text-transform:uppercase}
.sub{font-size:66px;font-weight:500;color:#e6ecfa;line-height:1.3}.sub b{color:#fff;font-weight:800}
.sub.big{font-family:PF;font-style:italic;font-weight:700;font-size:96px;line-height:1.15;color:#f6e4bb}
.orn{color:#e5be6e;font-size:52px;letter-spacing:22px}
.star{filter:drop-shadow(0 0 30px rgba(240,201,119,.85))}
.house{margin-bottom:-10px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.45))}
.lw{position:relative}.logo{width:720px;height:auto;display:block}
.hat{position:absolute;left:250px;top:-80px;width:250px;transform-origin:50% 85%;filter:drop-shadow(0 8px 14px rgba(0,0,0,.45))}
.lsnow{position:absolute;left:0;top:0;width:720px;height:402px;overflow:visible;filter:drop-shadow(0 2px 3px rgba(120,150,200,.5))}
.yrw{display:flex;flex-direction:column;align-items:center;margin:-6px 0 -10px}.em{color:#e5be6e;font-weight:800;letter-spacing:10px;font-size:52px;margin-bottom:-18px}
.y27{position:relative;font-family:PF;font-weight:900;font-size:270px;line-height:1;letter-spacing:6px;background:linear-gradient(110deg,#e0a83e 0%,#ffd77a 28%,#fffdf2 46%,#fff1c4 54%,#ffd77a 72%,#e0a83e 100%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent}
.spk{position:absolute;display:block;opacity:0;filter:drop-shadow(0 0 8px rgba(255,230,160,.95))}.spk svg{width:100%;height:auto;display:block}
.opc{position:relative;width:940px}.card{width:940px;height:627px;border-radius:34px;overflow:hidden;border:6px solid #e5be6e;box-shadow:0 20px 50px rgba(0,0,0,.55),0 0 40px rgba(240,201,119,.35)}.kb{width:100%;height:100%;object-fit:cover;display:block;transform-origin:50% 50%}
.num{position:absolute;left:-26px;top:-46px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff2c4,#f0c977 45%,#b8842a);color:#0b1d4d;font-family:PF;font-weight:900;font-size:104px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 34px rgba(255,214,120,.8),0 10px 24px rgba(0,0,0,.5);border:5px solid #fff6dc}
.loc{font-size:46px;white-space:nowrap;font-weight:700;color:#fff;background:rgba(8,22,60,.75);border:2px solid rgba(229,190,110,.7);border-radius:60px;padding:12px 34px}.av{font-size:40px;color:#c9d4ee;font-weight:500;margin-top:-14px}
.nums{display:flex;gap:30px}.nums span{width:190px;height:190px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff2c4,#f0c977 45%,#b8842a);color:#0b1d4d;font-family:PF;font-weight:900;font-size:140px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 40px rgba(255,214,120,.8);border:6px solid #fff6dc}
.bolas{position:absolute;inset:0;pointer-events:none}.bb{position:absolute;top:236px;transform-origin:50% 0}.str{position:absolute;left:50%;top:0;bottom:0;width:3px;margin-left:-1.5px;background:linear-gradient(#e5be6e,#b08a45)}.bl{position:absolute;left:0;right:0;bottom:0;transform:translateY(80%);filter:drop-shadow(0 10px 16px rgba(0,0,0,.5))}
.slog{font-family:PF;font-style:italic;font-weight:700;font-size:76px;color:#f0c977;margin-top:-14px}
.bf{font-size:58px;font-weight:500;line-height:1.3;color:#e6ecfa}.bf b{color:#f0c977;font-weight:800}
.btn{display:inline-flex;align-items:center;gap:18px;background:#25d366;color:#fff;font-weight:800;font-size:70px;padding:24px 54px;border-radius:80px;box-shadow:0 10px 30px rgba(0,0,0,.4)}
.wa svg{width:1.05em;height:1.05em;display:block}
.creci{font-size:48px;color:#c9d4ee;font-weight:500}
#flash{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,rgba(255,236,190,.9),rgba(240,201,119,0) 60%);opacity:0}
"""
JS = r"""
const W=1080,H=1920; const cv=document.getElementById('bg'); cv.width=W; cv.height=H; const g=cv.getContext('2d');
function rnd(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);}
const SNOW=[...Array(170)].map((_,i)=>({x:rnd(i)*W,y:rnd(i+500)*H,r:1.5+rnd(i+900)*4.5,v:40+rnd(i+1300)*90,s:rnd(i+1700)*6.28,a:.35+rnd(i+2100)*.6}));
const BOK=[...Array(26)].map((_,i)=>({x:rnd(i+3000)*W,y:rnd(i+3100)*H,r:30+rnd(i+3200)*90,s:rnd(i+3300)*6.28,v:8+rnd(i+3400)*18}));
const LIGHTS=[...Array(19)].map((_,i)=>i);
function bg(t){
 const gr=g.createRadialGradient(W/2,H*.42,80,W/2,H*.5,H*.85); gr.addColorStop(0,'#13306f'); gr.addColorStop(.55,'#0a1c48'); gr.addColorStop(1,'#040a20');
 g.fillStyle=gr; g.fillRect(0,0,W,H);
 for(const b of BOK){const y=(b.y-b.v*t+H*2)%(H+200)-100; const al=.05+.05*Math.sin(t*1.3+b.s);
  const rg=g.createRadialGradient(b.x,y,0,b.x,y,b.r); rg.addColorStop(0,`rgba(240,201,119,${al*2})`); rg.addColorStop(1,'rgba(240,201,119,0)'); g.fillStyle=rg; g.beginPath(); g.arc(b.x,y,b.r,0,7); g.fill();}
 // cordao de luzes no topo (decorativo, acima do conteudo)
 g.strokeStyle='rgba(230,215,180,.35)'; g.lineWidth=2; g.beginPath();
 for(let k=0;k<=100;k++){const x=k/100*W; const y=230+Math.sin(k/100*Math.PI*3)*26+ (k/100)*(1-k/100)*60; k?g.lineTo(x,y):g.moveTo(x,y);} g.stroke();
 const cols=['#f0c977','#ffe9b0','#e5be6e','#fff4d6'];
 for(const i of LIGHTS){const u=(i+.5)/LIGHTS.length; const x=u*W; const y=230+Math.sin(u*Math.PI*3)*26+u*(1-u)*60+10; const tw=.55+.45*Math.sin(t*4+i*1.7);
  const rg=g.createRadialGradient(x,y,0,x,y,34); rg.addColorStop(0,`rgba(255,228,160,${.55*tw})`); rg.addColorStop(1,'rgba(255,228,160,0)'); g.fillStyle=rg; g.beginPath(); g.arc(x,y,34,0,7); g.fill();
  g.fillStyle=cols[i%4]; g.globalAlpha=.6+.4*tw; g.beginPath(); g.arc(x,y,9,0,7); g.fill(); g.globalAlpha=1;}
 for(const s of SNOW){const y=(s.y+s.v*t)%(H+20)-10; const x=s.x+Math.sin(t*.8+s.s)*22; g.fillStyle=`rgba(255,255,255,${s.a})`; g.beginPath(); g.arc(x,y,s.r,0,7); g.fill();}
}
const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);
window.render=function(t){
 bg(t); const sc=document.querySelectorAll('.scene'); let fl=0;
 sc.forEach((el,i)=>{const t0=SC[i][0],t1=SC[i][1]; const last=i==sc.length-1;
  let op=t<t0||t>=t1?0:1; const out=last?0:Math.min(1,Math.max(0,(t-(t1-.35))/.35)); el.style.opacity=op*(1-out);
  if(Math.abs(t-t0)<.25 && i>0) fl=Math.max(fl,1-Math.abs(t-t0)/.25);
  const lt=t-t0; el.querySelectorAll('.a').forEach((a,j)=>{const e=ease((lt-.15-j*0.55)/.6); a.style.opacity=e; a.style.transform=`translateY(${(1-e)*50}px) scale(${.96+.04*e})`;});
  const st=el.querySelector('.star'); if(st){const e=ease(lt/.9); st.style.transform=`scale(${.3+.7*e}) rotate(${(1-e)*-90}deg)`; st.style.opacity=Math.min(1,lt/.4);}
  el.querySelectorAll('.dr').forEach((p,k)=>{p.style.strokeDashoffset=1-ease((lt-.2-k*.3)/1.1);});
  el.querySelectorAll('.lt').forEach(c=>{const i=+c.dataset.i; c.style.opacity=(lt<.6?0:1)*(.35+.65*(.5+.5*Math.sin(t*6+i*1.9)));});
  el.querySelectorAll('.win').forEach((w,k)=>{w.style.opacity=.35+.65*ease((lt-.9-k*.35)/.4);});
  const sm=el.querySelector('.smoke'); if(sm){const p=(t*.6)%1; sm.style.transform=`translate(${p*8}px,${-p*14}px)`; sm.style.opacity=.5+.5*Math.sin(p*3.14);}
  const hl=el.querySelector('.hal'); if(hl) hl.style.opacity=.6+.4*Math.sin(t*2.4);
  const ht=el.querySelector('.hat'); if(ht){const e=ease((lt-.9)/.5); const b=Math.sin(Math.min(1,Math.max(0,(lt-.9)/.9))*Math.PI*3)*(1-ease((lt-.9)/1.2))*8; ht.style.opacity=Math.min(1,Math.max(0,(lt-.9)/.25)); ht.style.transform=`translateY(${(1-e)*-260}px) rotate(${10-b}deg)`;
   const hs=ht.querySelector('.hsn'); const sn=ease((lt-2.0)/3.5); hs.setAttribute('stroke-width',(sn*13).toFixed(1)); ht.querySelector('.hdots').style.opacity=ease((lt-2.6)/2.5);}
  const cap=el.querySelector('.cap'); if(cap){const sn=ease((lt-1.2)/4.5); const P=CT; let up='',dn='';
   for(let k=0;k<P.length;k++){const p=P[k]; const q=P[Math.max(0,k-1)], r=P[Math.min(P.length-1,k+1)]; const sl=Math.abs((r[1]-q[1])/(r[0]-q[0]||1)); const fl=Math.max(0,1-sl/1.6);
    const h=sn*(6+16*fl)*(0.75+0.25*Math.sin(k*2.3)); up+=(k?'L':'M')+p[0]+' '+(p[1]-h).toFixed(1); dn='L'+p[0]+' '+(p[1]+2.5)+dn;}
   cap.setAttribute('d',up+dn+'Z'); cap.style.opacity=sn>0?1:0;
   const fg=el.querySelector('.fl'); let hh='';
   for(let j=0;j<22;j++){const p=CT[(j*7+3)%CT.length]; const tl=1.0+j*0.22; const u=Math.min(1,Math.max(0,(lt-tl+1.2)/1.2)); if(u<=0) continue; const y=p[1]-420*(1-u)-3; const x=p[0]+Math.sin(lt*2+j)*6*(1-u); hh+=`<circle cx='${x.toFixed(1)}' cy='${y.toFixed(1)}' r='${(4+j%3)}' fill='#fff'/>`;}
   fg.innerHTML=hh;}
  el.querySelectorAll('.bb').forEach(bb=>{const i=+bb.dataset.i; const e=ease((lt-.2-i*.12)/.7); bb.style.transform=`translateY(${(1-e)*-420}px) rotate(${Math.sin(t*1.6+i*1.3)*4*(.4+.6*e)}deg)`;});
  const yr=el.querySelector('.y27'); if(yr){const ph=((t%(2*BT))/(2*BT)); const pu=.5+.5*Math.cos(ph*2*Math.PI); const e=ease((lt-.5)/.6);
   yr.style.transform=`scale(${(.6+.4*e)*(1+.14*pu)})`; yr.style.backgroundPosition=`${(100-((lt*45)%160)).toFixed(1)}% 0`;
   yr.style.filter=`drop-shadow(0 0 ${(18+34*pu).toFixed(1)}px rgba(255,220,130,${(.7+.3*pu).toFixed(2)})) drop-shadow(0 0 ${(40+40*pu).toFixed(1)}px rgba(240,180,60,${(.25+.3*pu).toFixed(2)}))`;
   yr.querySelectorAll('.spk').forEach(sp=>{const i=+sp.dataset.i; const v=Math.max(0,Math.sin(t*3.2+i*1.7)); sp.style.opacity=(lt>1?1:0)*v; sp.style.transform=`scale(${.4+.8*v}) rotate(${t*60+i*30}deg)`;});}
  const kb=el.querySelector('.kb'); if(kb){kb.style.transform=`scale(${1+.06*ease(lt/4)})`;}
  const nm=el.querySelector('.num'); if(nm){const e=ease((lt-.5)/.4); const ph=((t%(2*BT))/(2*BT)); nm.style.transform=`scale(${e*(1+.08*(.5+.5*Math.cos(ph*6.283)))}) rotate(${(1-e)*-120}deg)`;}
  el.querySelectorAll('.nums span').forEach((sp,k)=>{const e=ease((lt-.5-k*.25)/.4); const ph=(((t+k*BT*.66)%(2*BT))/(2*BT)); sp.style.transform=`scale(${e*(1+.1*(.5+.5*Math.cos(ph*6.283)))})`;});
  const gl=el.querySelector('.glow'); if(gl) gl.style.opacity=ease((lt-1.6)/.5)*(.7+.3*Math.sin(t*5));
  const sl=el.querySelector('.script'); if(sl&&lt>1) sl.style.transform=`scale(${1+.015*Math.sin(lt*2.2)})`;
 });
 document.getElementById('flash').style.opacity=fl*.55;
};
"""
async def main():
    sc = []; t = 0
    for n, _ in CENAS: sc.append([t, t + n * B]); t += n * B
    TOT = t
    body = ''.join(f"<div class='scene'><div class='col'>{h.replace('{STAR}', STAR).replace('{HOUSE}', HOUSE).replace('{LOGO}', LOGO).replace('{WA}', WA).replace('{HAT}', HAT).replace('{SPK}', SPK)}</div>{("<div class='bolas'>"+BOLAS+"</div>") if '{HAT}' in h else ''}</div>" for _, h in CENAS)
    html = f"<html><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body><canvas id='bg'></canvas>{body}<div id='flash'></div><script>const BT={B};const SC={sc};const CT={json.dumps(CONT)};{JS}</script></body></html>"
    fr = pathlib.Path(OUT + '_frames'); shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    (fr / 'page.html').write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + str((fr / 'page.html').resolve())); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        n = int(TOT * FPS)
        for k in range(n):
            await pg.evaluate(f'render({k / FPS})')
            await pg.screenshot(path=str(fr / f'{k:05d}.jpg'), type='jpeg', quality=93)
        await b.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], check=True)
    print('ok', OUT, round(TOT, 2), 's | cenas:', [round(a, 2) for a, _ in sc], '| 1o corte em', round(sc[1][0], 2))
asyncio.run(main())
