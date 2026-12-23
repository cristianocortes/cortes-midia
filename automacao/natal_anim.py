"""Video institucional de NATAL da Imobiliaria Cortes (Cristiano 23/12/2026): HTML animado quadro a quadro (Playwright).
Fundo azul-escuro da marca, neve e luzes douradas, textos entrando em sequencia, logo dourada no fim. Sem fotos de imovel.
uso: python3 natal_anim.py BPM saida_mudo.mp4 [pasta_fontes]   (pasta_fontes = onde esta node_modules/@fontsource)
Fontes: npm i @fontsource/playfair-display @fontsource/great-vibes @fontsource/montserrat
Musica: so do acervo (mix_acervo.sh), nunca gerada."""
import sys, base64, asyncio, pathlib, subprocess, shutil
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
STAR = "<svg viewBox='0 0 100 100' width='170' height='170'><defs><radialGradient id='sg'><stop offset='0' stop-color='#fff6d8'/><stop offset='.55' stop-color='#f0c977'/><stop offset='1' stop-color='#c9962f'/></radialGradient></defs><path d='M50 4 61 38 96 38 68 59 79 94 50 73 21 94 32 59 4 38 39 38Z' fill='url(#sg)'/></svg>"
HOUSE = "<svg viewBox='0 0 200 170' width='300' height='255' fill='none' stroke='#f0c977' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'><path class='dr' pathLength='1' d='M20 80 100 14 180 80'/><path class='dr' pathLength='1' d='M40 66V156H160V66'/><path class='dr' pathLength='1' d='M84 156V108H116V156'/><path class='dr' pathLength='1' d='M136 44V22H152V57'/><circle class='glow' cx='100' cy='76' r='9' fill='#f0c977' stroke='none'/></svg>"
# cenas em batidas (cada cena = numero par de batidas): duracao generosa para dar tempo de ler (Cristiano 12/12)
CENAS = [
 (10, "<div class='star a'>{STAR}</div><div class='script a'>Feliz Natal</div><div class='sub a'>a todos os nossos <b>clientes e amigos</b></div>"),
 (12, "<div class='k a'>Que este Natal seja de</div><h1 class='a'>paz, amor e <em>família reunida</em></h1><div class='orn a'>✦ ✦ ✦</div>"),
 (12, "<h1 class='a'>Se o sonho da <em>casa própria</em></h1><div class='sub big a'>não se realizou este ano…</div>"),
 (12, "<div class='house a'>{HOUSE}</div><div class='k a'>Em 2027</div><h1 class='a'>a gente te ajuda a <em>realizar</em></h1>"),
 (16, "<img class='logo a' src='{LOGO}'><div class='slog a'>Realizando o seu sonho</div><div class='bf a'>Boas Festas e um <b>2027</b> cheio de conquistas!</div><div class='btnw a'><div class='btn'><span class='wa'>{WA}</span>(21) 97662-0027</div></div><div class='creci a'>Cristiano Côrtes · CRECI 78491</div>"),
]
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#060f2c;font-family:MS;color:#fff}
#bg{position:absolute;inset:0}
.scene{position:absolute;inset:0;opacity:0}
.col{position:absolute;left:80px;right:80px;top:330px;bottom:500px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:34px;text-align:center}
.a{opacity:0}
.script{font-family:GV;font-size:230px;line-height:1;color:#f0c977;text-shadow:0 0 40px rgba(240,201,119,.45),0 6px 24px rgba(0,0,0,.6)}
h1{font-family:PF;font-weight:900;font-size:96px;line-height:1.06;text-shadow:0 4px 24px rgba(0,0,0,.6)}
h1 em{font-style:normal;color:#f0c977}
.k{color:#e5be6e;font-weight:800;letter-spacing:6px;font-size:44px;text-transform:uppercase}
.sub{font-size:50px;font-weight:500;color:#e6ecfa;line-height:1.3}.sub b{color:#fff;font-weight:800}
.sub.big{font-family:PF;font-style:italic;font-weight:700;font-size:72px;color:#f6e4bb}
.orn{color:#e5be6e;font-size:40px;letter-spacing:22px}
.star{filter:drop-shadow(0 0 30px rgba(240,201,119,.85))}
.house .dr{stroke-dasharray:1;stroke-dashoffset:1}
.logo{width:620px;height:auto}
.slog{font-family:PF;font-style:italic;font-weight:700;font-size:58px;color:#f0c977;margin-top:-10px}
.bf{font-size:44px;font-weight:500;line-height:1.3;color:#e6ecfa}.bf b{color:#f0c977;font-weight:800}
.btn{display:inline-flex;align-items:center;gap:18px;background:#25d366;color:#fff;font-weight:800;font-size:54px;padding:22px 46px;border-radius:80px;box-shadow:0 10px 30px rgba(0,0,0,.4)}
.wa svg{width:1.05em;height:1.05em;display:block}
.creci{font-size:36px;color:#c9d4ee;font-weight:500}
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
    body = ''.join(f"<div class='scene'><div class='col'>{h.replace('{STAR}', STAR).replace('{HOUSE}', HOUSE).replace('{LOGO}', LOGO).replace('{WA}', WA)}</div></div>" for _, h in CENAS)
    html = f"<html><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body><canvas id='bg'></canvas>{body}<div id='flash'></div><script>const SC={sc};{JS}</script></body></html>"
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
