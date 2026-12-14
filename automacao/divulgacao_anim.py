"""Posts CURTOS de divulgacao/captacao (estrategia nova de 13/12/2026) no visual aprovado da captacao
(fundo azul-escuro da marca, letras grandes, SEM fotos de imoveis e SEM figuras), com gancho no 1o segundo,
15-21 s, pergunta de interacao na tela e logo dourada oficial na tela final.
uso: python3 divulgacao_anim.py config.json
config: {"formato": "9:16"|"4:5", "v": {...override de tamanhos, ex. VH=1080 para 1:1}, "extra_css": "...", "saida": "x_mudo.mp4", "bpm": 117, "cenas": [[batidas, "corte|whip|punch|flash", "html"], ...]}
placeholders no html: {CK} check dourado, {X} x de erro, {WA} icone WhatsApp, {LOGO} logo dourada oficial.
Depois: mix_acervo.sh saida_mudo.mp4 <acervo>/X.m4a drop_s final.mp4 <duracao_da_1a_cena>"""
import sys, json, base64, asyncio, io, pathlib, subprocess, shutil
from PIL import Image
D = pathlib.Path(__file__).parent
if not (D / 'icon.png').exists():  # captacao_anim le icon.png ao importar
    Image.open(D / 'logo_cortes_dourada.png').resize((600, 335)).save(D / 'icon.png')
import captacao_anim as C
from playwright.async_api import async_playwright

_b = io.BytesIO(); Image.open(D / 'logo_cortes_dourada.png').resize((1060, 591), Image.LANCZOS).save(_b, 'PNG')
LOGO = 'data:image/png;base64,' + base64.b64encode(_b.getvalue()).decode()
X = '<svg viewBox="0 0 24 24" width="1em" height="1em"><circle cx="12" cy="12" r="11" fill="#c8483f"/><path d="M8 8l8 8M16 8l-8 8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'
EXTRA = """
.logo{display:flex;justify-content:center}.logo img{width:600px;filter:drop-shadow(0 10px 30px rgba(0,0,0,.5))}
.hook h1{font-size:146px}
"""
V = dict(C.V, H1=128, SUB=54, IT=52)


def pre(h):
    return h.replace('{X}', X).replace('{LOGO}', LOGO)


async def render(cfgfile):
    cfg = json.load(open(cfgfile))
    bt = 60 / cfg['bpm']
    cenas = [('x', b, tr, pre(h)) for b, tr, h in cfg['cenas']]
    tl = [{'dur': b * bt, 'tr': tr} for (_, b, tr, _) in cenas]
    VV = dict(C.C if cfg.get('formato') == '4:5' else V, **cfg.get('v', {}))   # 14/12: formatos de anuncio (9:16, 4:5, 1:1)
    html = C.html(cenas, VV).replace('</style>', EXTRA + cfg.get('extra_css', '') + '</style>', 1)
    hp = D / ('_div_' + pathlib.Path(cfg['saida']).stem + '.html'); hp.write_text(html)
    fr = D / ('_frames_' + pathlib.Path(cfg['saida']).stem); shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={'width': 1080, 'height': VV['VH']})
        await pg.goto(f'file://{hp}'); await pg.wait_for_timeout(800)
        total = await pg.evaluate(C.JS, tl); n = int(total * 30)
        for k in range(n):
            await pg.evaluate(f'seek({k/30})')
            await pg.screenshot(path=str(fr / f'{k:05d}.jpg'), type='jpeg', quality=92)
        await br.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264',
                    '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', cfg['saida']], check=True)
    shutil.rmtree(fr, ignore_errors=True); hp.unlink()
    print(json.dumps({'saida': cfg['saida'], 'dur': round(total, 2), 'gancho_s': round(tl[0]['dur'], 2)}))


if __name__ == '__main__':
    asyncio.run(render(sys.argv[1]))
