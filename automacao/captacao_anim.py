"""Video de captacao animado (HTML + Web Animations, renderizado quadro a quadro) e carrossel com os mesmos quadros.
uso: python3 anim.py video  BPM saida_mudo.mp4
     python3 anim.py carrossel pasta_saida"""
import sys, json, base64, asyncio, pathlib, subprocess, shutil
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
FS = D / 'node_modules/@fontsource'
def ff(fam, p, w, st='normal'):
    return f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{p}') format('woff2');font-weight:{w};font-style:{st}}}"
FONTS = ''.join([ff('PF', 'playfair-display/files/playfair-display-latin-900-normal.woff2', 900),
                 ff('PF', 'playfair-display/files/playfair-display-latin-700-italic.woff2', 700, 'italic'),
                 ff('MS', 'montserrat/files/montserrat-latin-500-normal.woff2', 500),
                 ff('MS', 'montserrat/files/montserrat-latin-600-normal.woff2', 600),
                 ff('MS', 'montserrat/files/montserrat-latin-700-normal.woff2', 700),
                 ff('MS', 'montserrat/files/montserrat-latin-800-normal.woff2', 800)])
def b64(p): return 'data:image/jpeg;base64,' + base64.b64encode((D / p).read_bytes()).decode()
ICON = 'data:image/png;base64,' + base64.b64encode((D / 'icon.png').read_bytes()).decode()
WA = '<svg viewBox="0 0 24 24" width="1em" height="1em" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.2-.2-.4-.3z"/></svg>'
PIN = '<svg viewBox="0 0 24 24" width="1em" height="1em" fill="#e5be6e"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
CK = '<svg viewBox="0 0 24 24" width="1em" height="1em"><circle cx="12" cy="12" r="11" fill="#e5be6e"/><path d="M7 12.5l3.2 3.2L17.5 8.5" stroke="#0b1d4d" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NOTA = '*Conforme a apólice e a aprovação do cadastro do inquilino pela seguradora.'

# cena: (bg, batidas, transicao de entrada, html). Elementos com class "a" entram em sequencia.
CENAS = [
 ('for-sale', 10, 'corte', "<h1 class='a' style='font-size:172px'>Seu imóvel está <em>parado?</em></h1><div class='sub a'>Venda ou aluguel <b>sem dor de cabeça</b></div>{ILL}"),
 ('flying-drone', 16, 'whip', "{ILL}<div class='k a'>Para vender</div><h1 class='a'>Quanto o seu imóvel <em>realmente vale?</em></h1><div class='it a'>{CK}<span>Avaliação profissional do imóvel</span></div><div class='it a'>{CK}<span>Fotos, vídeos e drone</span></div><div class='it a'>{CK}<span>Portais e anúncios patrocinados</span></div>"),
 ('apartment-rent', 14, 'punch', "{ILL}<div class='k a'>Para alugar</div><h1 class='a'>Aluguel <em>garantido por seguradora</em></h1><div class='it a'>{CK}<span>Especialistas em locação</span></div><div class='it a'>{CK}<span>Administração do contrato e do aluguel</span></div>"),
 ('digital-signature', 16, 'whip', "{ILL}<div class='k a'>Sempre atualizados</div><h1 class='a'>Tudo <em>digital</em>, sem sair de casa</h1><div class='it a'>{CK}<span>Assinatura digital com validade jurídica</span></div><div class='it a'>{CK}<span>Reconhecimento de firma on-line</span></div><div class='it a'>{CK}<span>Atendimento presencial ou on-line</span></div>"),
 ('handshake-deal', 16, 'flash', "{ILL}<div class='k a'>Burocracia? Deixa com a gente</div><h1 class='a'>Do anúncio à <em>entrega das chaves</em></h1><div class='it a'>{CK}<span>Assessoria 100% profissional</span></div><div class='it a'>{CK}<span>Documentação e financiamento</span></div><div class='it a'>{CK}<span>Pós-venda: seguimos com você</span></div>"),
 ('legal-counsel', 18, 'whip', "{ILL}<div class='k a'>Assessoria em regularização</div><h1 class='a'>Imóvel com <em>pendência?</em> A gente cuida</h1><div class='chips'><span class='a'>Regularização de imóveis</span><span class='a'>Usucapião</span><span class='a'>Inventário judicial e extrajudicial</span><span class='a'>Adjudicação compulsória</span><span class='a'>Revisão contratual de locação</span></div>"),
 ('contract-signed', 16, 'punch', "{ILL}<div class='k a'>Como funciona</div><div class='it a'><b class='n'>1</b><span>Você chama no WhatsApp</span></div><div class='it a'><b class='n'>2</b><span>Avaliamos o seu imóvel</span></div><div class='it a'><b class='n'>3</b><span>Divulgamos, negociamos e fechamos</span></div>"),
 ('business-deal', 12, 'whip', "{ILL}<div class='big a'>+<span class='cnt'>7</span></div><h1 class='a' style='margin-top:-10px'>anos de <em>experiência</em></h1><div class='sub a'>Guapimirim · Magé · Teresópolis<br>Região dos Lagos</div>"),
 ('family', 16, 'flash', "{ILL}<div class='brand a'><img src='{ICON}'><span>Imobiliária Côrtes</span></div><h1 class='a'>Vender ou <em>alugar?</em></h1><div class='sub a'>Comenta <b class='g'>1</b> ou <b class='g'>2</b> 👇 ou chame agora</div><div class='btnw a'><div class='btn'><span class='wa'>{WA}</span>(21) 97662-0027</div></div><div class='slog a'>Imobiliária Côrtes, realizando o seu sonho.</div>"),
]
CARROSSEL_CAPA = ('for-sale', "{ILL}<div class='brand'><img src='{ICON}'><span>Imobiliária Côrtes</span></div><h1 style='font-size:104px'>Vender ou <em>alugar</em> seu imóvel?</h1><div class='sub'>Com quem tem <b>mais de 7 anos</b> de mercado</div><div class='pills'><span>VENDA</span><span class='f'>LOCAÇÃO COM SEGURADORA</span></div>")
import glob as _g
_IDIR = (_g.glob(str(D / 'node_modules/undraw-svg/**/svgs'), recursive=True) or [''])[0]  # figuras desativadas (Cristiano 12/12)
def ill(n):
    return ''
    sv = open(f'{_IDIR}/{n}.svg').read().replace('<svg', '<svg preserveAspectRatio="xMidYMid meet"', 1)
    return f"<div class='ill a'><div class='illc'>{sv}</div></div>"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:VHpx;overflow:hidden;background:#081638;font-family:MS;color:#fff}
.scene{position:absolute;inset:0;overflow:hidden;opacity:0}
.bg{position:absolute;top:0;left:0;height:100%;width:auto;max-width:none;filter:saturate(1.15) contrast(1.05)}
.ov{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,46,.28) 0%,rgba(8,22,60,.52) 24%,rgba(8,22,60,.68) 55%,rgba(5,12,34,.9) 100%)}
.col{position:absolute;left:72px;right:72px;top:TOPpx;bottom:BOTpx;display:flex;flex-direction:column;justify-content:center;gap:GAPpx}
.k{color:#e5be6e;font-weight:800;letter-spacing:5px;font-size:KSpx;text-transform:uppercase;text-align:center;text-shadow:0 2px 10px rgba(0,0,0,.6)}
h1{font-family:PF;font-weight:900;font-size:H1px;text-align:center;line-height:1.02;text-shadow:0 4px 24px rgba(0,0,0,.55)}
h1 em{font-style:normal;color:#f0c977}
.sub{text-align:center;font-size:SUBpx;line-height:1.35;font-weight:600;color:#e6ecfa;text-shadow:0 2px 12px rgba(0,0,0,.7)}
.sub b{color:#fff}.g{color:#f0c977!important}
.it{display:flex;gap:24px;align-items:center;background:rgba(8,22,60,.72);border:1.5px solid rgba(229,190,110,.55);border-radius:24px;padding:ITPpx 32px;font-size:ITpx;font-weight:700;line-height:1.25;backdrop-filter:blur(6px)}
.it svg{flex:none;width:1.25em;height:1.25em}
.nota{font-size:NOTApx;color:#c3cfeb;text-align:center;line-height:1.35}
.chips{display:flex;flex-wrap:wrap;gap:18px;justify-content:center}
.chips span{background:rgba(8,22,60,.75);border:2px solid #e5be6e;border-radius:60px;padding:CHPpx 30px;font-size:CHpx;font-weight:700}
.big{font-family:PF;font-weight:900;font-size:BIGpx;line-height:1;color:#f0c977;text-align:center;text-shadow:0 8px 40px rgba(0,0,0,.6)}
.brand{display:flex;align-items:center;gap:18px;justify-content:center}.brand img{height:120px}.brand span{font-weight:700;font-size:52px}
.btnw{text-align:center}.btn{display:inline-flex;gap:20px;align-items:center;background:linear-gradient(90deg,#f2d38c,#c9993f);color:#0b1d4d;font-weight:800;border-radius:90px;padding:38px 62px;font-size:BTNpx;box-shadow:0 16px 50px rgba(201,153,63,.5)}
.wa{display:flex;font-size:1.3em}
.slog{font-family:PF;font-style:italic;font-weight:700;font-size:SLOGpx;text-align:center}
.pills{display:flex;gap:16px;justify-content:center;flex-wrap:wrap}.pills span{border:2px solid #e5be6e;color:#f0c977;border-radius:60px;padding:14px 28px;font-weight:800;font-size:27px;letter-spacing:2px;background:rgba(8,22,60,.7)}
.pills .f{background:linear-gradient(90deg,#f2d38c,#c9993f);color:#0b1d4d;border-color:transparent}
.selo{position:absolute;left:0;right:0;top:SELOpx;display:flex;justify-content:center;z-index:5}
.selo div{display:flex;gap:12px;align-items:center;background:rgba(6,16,46,.62);border:1px solid rgba(229,190,110,.5);border-radius:40px;padding:12px 26px;font-size:SELOFpx;font-weight:700;letter-spacing:.5px}
.foot{position:absolute;left:0;right:0;bottom:FOOTpx;text-align:center;font-size:22px;color:#d4dcf2;z-index:5;text-shadow:0 1px 6px #000}
.foot i{color:#e5be6e;font-style:normal;margin:0 10px}
.azul{position:absolute;inset:-6%;width:112%;height:112%;background:radial-gradient(120% 70% at 50% 0%,#1f4498 0%,#0f2560 45%,#071331 100%)}
.azul .grid{position:absolute;inset:0;opacity:.07;background-image:linear-gradient(#fff 1px,transparent 1px),linear-gradient(90deg,#fff 1px,transparent 1px);background-size:54px 54px}
.azul .glow{position:absolute;border-radius:50%}
.azul .g1{width:1100px;height:1100px;right:-480px;bottom:-420px;background:radial-gradient(circle,rgba(229,190,110,.26),transparent 65%)}
.azul .g2{width:900px;height:900px;left:-450px;top:8%;background:radial-gradient(circle,rgba(90,160,255,.18),transparent 65%)}
.scene::before,.scene::after{content:'';position:absolute;width:46px;height:46px;border-color:#d9b46a;z-index:4}
.scene::before{left:28px;top:28px;border-left:3px solid;border-top:3px solid}.scene::after{right:28px;bottom:28px;border-right:3px solid;border-bottom:3px solid}
.it{background:rgba(255,255,255,.07)!important}
.ill{display:flex;justify-content:center}
.illc{width:ILLWpx;height:ILLHpx;background:linear-gradient(160deg,#ffffff,#eef2fb);border-radius:36px;padding:26px 34px;box-shadow:0 20px 60px rgba(0,0,0,.45),0 0 0 3px rgba(229,190,110,.7);color:#c9993f;display:flex;align-items:center;justify-content:center}
.illc svg{width:100%;height:100%}
.n{font-family:PF;color:#f0c977;font-size:1.5em;min-width:1.1em;text-align:center}
.flash{position:absolute;inset:0;background:#fff;opacity:0;z-index:9;pointer-events:none}
.num{position:absolute;right:60px;top:56px;font-size:24px;color:#d4dcf2;letter-spacing:2px;z-index:5}.num b{color:#fff}
.arr{position:absolute;left:0;right:0;bottom:96px;text-align:center;color:#f0c977;font-weight:800;letter-spacing:4px;font-size:23px;z-index:5}
"""
V = dict(VH=1920, TOP=382, BOT=485, GAP=30, KS=36, H1=120, SUB=50, ITP=26, IT=50, NOTA=25, CHP=16, CH=40, BIG=320, ILLW=600, ILLH=235, BTN=58, SLOG=50, SELO=300, SELOF=27, FOOT=445)
C = dict(VH=1350, TOP=105, BOT=135, GAP=30, KS=32, H1=110, SUB=46, ITP=26, IT=44, NOTA=20, CHP=18, CH=40, BIG=300, ILLW=560, ILLH=250, BTN=46, SLOG=40, SELO=60, SELOF=21, FOOT=46)

def css(p):
    s = CSS
    for k in sorted(p, key=len, reverse=True): s = s.replace(k + 'px', f'{p[k]}px').replace(k, str(p[k])) if k == 'VH' else s.replace(k + 'px', f'{p[k]}px')
    return s

def fill(h): return h.replace('{CK}', CK).replace('{WA}', WA).replace('{ICON}', ICON).replace('{NOTA}', NOTA)

def html(cenas, p, carrossel=False):
    sc = []
    for i, (bg, _, _, h) in enumerate(cenas):
        num = f"<div class='num'><b>{i+1:02d}</b> / {len(cenas):02d}</div>" if carrossel else ''
        arr = "<div class='arr'>ARRASTE PARA O LADO →</div>" if carrossel and i < len(cenas) - 1 else ''
        sc.append(f"<div class='scene' id='s{i}'><div class='bg azul'><div class='grid'></div><div class='glow g1'></div><div class='glow g2'></div></div><div class='col'>{fill(h).replace('{ILL}', ill(bg))}</div>{num}{arr}</div>")
    return f"""<html><head><meta charset='utf-8'><style>{FONTS}{css(p)}</style></head><body>{''.join(sc)}
<div class='selo'><div>{PIN}<span>Guapimirim · Magé · Teresópolis · Região dos Lagos</span></div></div>
<div class='foot'>Imobiliária Côrtes CRECI/RJ 9433-J<i>◆</i>Cristiano Côrtes CRECI 78491</div><div class='flash' id='fl'></div></body></html>"""

JS = """
(cfg) => {
 const W=1080, H=document.body.clientHeight, T=0.4; const scenes=[...document.querySelectorAll('.scene')];
 let t0=0; window.__cnt=[];
 cfg.forEach((c,i)=>{
  const s=scenes[i], dur=c.dur, st=t0, en=t0+dur; const img=s.querySelector('.bg');
  const dir=i%2?1:-1;
  img.animate([{transform:`translate(${-dir*20}px,0) scale(1)`},{transform:`translate(${dir*20}px,-30px) scale(1.06)`}],{delay:st*1000,duration:(dur+T)*1000,fill:'both',easing:'ease-in-out'});
  const tin = i==0?0:T;
  let kin;
  if(c.tr=='whip') kin=[{opacity:1,transform:'translateX(100%)',filter:'blur(18px)'},{opacity:1,transform:'translateX(0)',filter:'blur(0)'}];
  else if(c.tr=='punch') kin=[{opacity:0,transform:'scale(1.25)'},{opacity:1,transform:'scale(1)'}];
  else kin=[{opacity:1},{opacity:1}];
  s.animate([{opacity:0},{opacity:0}],{delay:0,duration:Math.max(1,(st-tin)*1000),fill:'none'});
  s.animate(kin,{delay:(st-tin)*1000,duration:Math.max(1,tin*1000),fill:'forwards',easing:'cubic-bezier(.2,.7,.2,1)'});
  if(i<cfg.length-1){
   const nt=cfg[i+1].tr; let kout=[{opacity:1},{opacity:1}];
   if(nt=='whip') kout=[{transform:'translateX(0)',filter:'blur(0)',opacity:1},{transform:'translateX(-100%)',filter:'blur(18px)',opacity:1}];
   if(nt=='punch') kout=[{opacity:1,transform:'scale(1)'},{opacity:0,transform:'scale(.92)'}];
   if(nt=='flash') kout=[{opacity:1},{opacity:0}];
   s.animate(kout,{delay:(en-T)*1000,duration:T*1000,fill:'forwards',composite:'replace'});
   if(nt=='flash') document.getElementById('fl').animate([{opacity:0},{opacity:.85},{opacity:0}],{delay:(en-T)*1000,duration:T*2*1000,fill:'none'});
  }
  const els=[...s.querySelectorAll('.a')]; const gap=Math.min(0.95,(dur*0.5)/Math.max(1,els.length));
  els.forEach((e,j)=>{ e.animate([{opacity:0,transform:'translateY(40px)'},{opacity:1,transform:'translateY(0)'}],{delay:(st+0.2+j*gap)*1000,duration:650,fill:'both',easing:'cubic-bezier(.2,.8,.2,1)'}); });
  const b=s.querySelector('.btn'); if(b) b.animate([{transform:'scale(1)'},{transform:'scale(1.07)'},{transform:'scale(1)'}],{delay:(st+1.5)*1000,duration:900,iterations:20,fill:'none'});
  const cn=s.querySelector('.cnt'); if(cn) window.__cnt.push([cn,st+0.8,2.2]);
  t0=en;
 });
 window.seek=(t)=>{ document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000;}); window.__cnt.forEach(([e,s,d])=>{e.textContent=Math.max(1,Math.min(7,Math.ceil(7*(t-s)/d)));}); };
 return t0;
}
"""

async def video(bpm, saida):
    bt = 60 / bpm
    cfg = [{'dur': b * bt, 'tr': tr} for (_, b, tr, _) in CENAS]
    (D / f'anim_v{int(bpm)}.html').write_text(html(CENAS, V))
    fr = D / ('frames_'+str(int(bpm))); shutil.rmtree(fr, ignore_errors=True); fr.mkdir()
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(f"file://{D/f'anim_v{int(bpm)}.html'}"); await pg.wait_for_timeout(800)
        total = await pg.evaluate(JS, cfg); n = int(total * 30)
        for k in range(n):
            await pg.evaluate(f'seek({k/30})')
            await pg.screenshot(path=str(fr / f'{k:05d}.jpg'), type='jpeg', quality=90)
        await br.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', saida], check=True)
    cortes = []; t = 0
    for c in cfg: t += c['dur']; cortes.append(round(t, 2))
    print('ok', saida, round(total, 2), 's cortes', cortes)

async def carrossel(pasta):
    cenas = [(CARROSSEL_CAPA[0], 4, 'corte', CARROSSEL_CAPA[1])] + [c for c in CENAS[1:]]
    (D / 'anim_c.html').write_text(html(cenas, C, True))
    out = pathlib.Path(pasta); out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={'width': 1080, 'height': 1350})
        await pg.goto(f"file://{D/'anim_c.html'}"); await pg.wait_for_timeout(800)
        for i in range(len(cenas)):
            await pg.evaluate("""(i)=>{document.querySelectorAll('.scene').forEach((s,j)=>{s.style.opacity=j==i?1:0;});document.querySelectorAll('.cnt').forEach(e=>e.textContent='7')}""", i)
            await pg.screenshot(path=str(out / f'carrossel_{i+1:02d}.png'))
        await br.close()
    print('ok carrossel', len(cenas))

if __name__ == '__main__':
    if sys.argv[1] == 'video': asyncio.run(video(float(sys.argv[2]), sys.argv[3]))
    else: asyncio.run(carrossel(sys.argv[2]))
