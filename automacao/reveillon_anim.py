"""Video institucional de ANO NOVO (Reveillon 2027) da Imobiliaria Cortes (Cristiano 30/12/2026).
HTML animado quadro a quadro (Playwright): fundo azul-escuro da marca, fogos de artificio dourados no ritmo da musica,
textos com entrada em 'punch' (zoom + desfoque), transicao em chicote com desfoque, contagem 3-2-1 e '2027' explodindo,
logo dourada com brilho, confete no final. Sem fotos de imovel, sem promessa (2027 'pode ser' o ano do sonho).
uso: python3 reveillon_anim.py BPM saida_mudo.mp4 pasta_fontes [curto]
  pasta_fontes = onde esta node_modules/@fontsource (npm i @fontsource/playfair-display @fontsource/great-vibes @fontsource/montserrat)
  curto = versao TikTok (menos cenas, 12-20 s)
Musica: so do acervo (mix_acervo.sh, 5o argumento = fim do gancho impresso no final), nunca gerada."""
import sys, base64, asyncio, pathlib, subprocess, shutil, json
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).parent
BPM = float(sys.argv[1]); OUT = sys.argv[2]
FS = (pathlib.Path(sys.argv[3]) / 'node_modules/@fontsource').resolve()
CURTO = len(sys.argv) > 4 and sys.argv[4] == 'curto'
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
FINAL = ("<div class='lw a'><img class='logo' src='{LOGO}'><div class='shine'></div></div>"
         "<div class='slog a'>Realizando o seu sonho</div>"
         "<div class='bf a'>Feliz <b>2027</b>! Obrigado pela<br>confiança e parceria em 2026.</div>"
         "<div class='perg a'>Qual sonho você quer realizar em 2027? Comenta 👇</div>"
         "<div class='btnw a'><div class='btn'><span class='wa'>{WA}</span>(21) 97662-0027</div></div>"
         "<div class='nome a'>Cristiano Côrtes<span>CRECI 78491 · Imobiliária Côrtes</span></div>")
CONT = ("<div class='cd'><span data-k='0'>3</span><span data-k='1'>2</span><span data-k='2'>1</span></div>"
        "<div class='yrw'><div class='y27'>2027</div><div class='feliz'>Feliz Ano Novo!</div></div>")
if not CURTO:
    CENAS = [
     (8,  "<div class='k a'>E se</div><h1 class='a big'><em>2027</em> for o ano<br>do <em>seu sonho</em>?</h1>"),
     (10, "<div class='de a'>Cristiano Côrtes e a Imobiliária Côrtes desejam</div><div class='script a'>Feliz Ano Novo</div><div class='sub a'>a todos os nossos <b>clientes,<br>amigos e parceiros</b></div>"),
     (10, "<div class='k a'>2027 é um</div><h1 class='a huge'><em>recomeço</em></h1><div class='sub big a'>uma página em branco<br>para escrever a sua história</div>"),
     (10, "<div class='k a'>Que este seja o ano de</div><h1 class='a'>conquistar<br>o <em>seu sonho</em></h1><div class='sub a'>a casa própria, o sítio,<br>o seu cantinho…</div>"),
     (12, CONT),
     (14, FINAL),
    ]
else:
    CENAS = [
     (6,  "<div class='k a'>E se</div><h1 class='a big'><em>2027</em> for o ano<br>do <em>seu sonho</em>?</h1>"),
     (8,  "<div class='de a'>Cristiano Côrtes e a Imobiliária Côrtes desejam</div><div class='script a'>Feliz Ano Novo</div><div class='sub a'>a todos os nossos <b>clientes,<br>amigos e parceiros</b></div>"),
     (8,  "<div class='k a'>2027 é um</div><h1 class='a huge'><em>recomeço</em></h1><div class='sub big a'>para conquistar<br>o seu sonho</div>"),
     (10, CONT),
     (12, FINAL),
    ]
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#060f2c;font-family:MS;color:#fff}
#bg{position:absolute;inset:0}
.scene{position:absolute;inset:0;opacity:0}
.col{position:absolute;left:60px;right:60px;top:300px;bottom:470px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:34px;text-align:center}
.a{opacity:0}
.script{font-family:GV;font-size:250px;line-height:1;color:#f0c977;text-shadow:0 0 40px rgba(240,201,119,.5),0 6px 24px rgba(0,0,0,.6)}
h1{font-family:PF;font-weight:900;font-size:124px;line-height:1.05;text-shadow:0 4px 24px rgba(0,0,0,.6)}
h1.big{font-size:118px}h1.huge{font-size:190px}
h1 em{font-style:normal;color:#f0c977}
.k{color:#e5be6e;font-weight:800;letter-spacing:6px;font-size:60px;text-transform:uppercase}
.sub{font-size:64px;font-weight:500;color:#e6ecfa;line-height:1.3}.sub b{color:#fff;font-weight:800}
.sub.big{font-family:PF;font-style:italic;font-weight:700;font-size:78px;line-height:1.18;color:#f6e4bb}
.cd{position:relative;width:900px;height:520px}.cd span{position:absolute;left:0;right:0;top:0;font-family:PF;font-weight:900;font-size:480px;line-height:1;color:#fff;opacity:0;text-shadow:0 0 60px rgba(255,220,140,.9)}
.yrw{position:absolute;left:0;right:0;top:640px;display:flex;flex-direction:column;align-items:center;opacity:0}
.y27{font-family:PF;font-weight:900;font-size:300px;line-height:1;letter-spacing:6px;background:linear-gradient(110deg,#e0a83e 0%,#ffd77a 28%,#fffdf2 46%,#fff1c4 54%,#ffd77a 72%,#e0a83e 100%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;color:transparent}
.feliz{font-family:GV;font-size:150px;color:#f0c977;margin-top:10px;text-shadow:0 0 30px rgba(240,201,119,.6)}
.lw{position:relative;overflow:hidden}.logo{width:640px;height:auto;display:block}
.shine{position:absolute;inset:0;background:linear-gradient(105deg,rgba(255,255,255,0) 35%,rgba(255,250,225,.75) 50%,rgba(255,255,255,0) 65%);background-size:300% 100%;mix-blend-mode:screen;-webkit-mask:url('{LOGO}') center/contain no-repeat;mask:url('{LOGO}') center/contain no-repeat}
.slog{font-family:PF;font-style:italic;font-weight:700;font-size:72px;color:#f0c977;margin-top:-14px}
.bf{font-size:54px;font-weight:500;line-height:1.3;color:#e6ecfa}.bf b{color:#f0c977;font-weight:800}
.perg{font-size:46px;font-weight:800;color:#0b1d4d;background:linear-gradient(90deg,#f0c977,#ffe3a1);border-radius:50px;padding:16px 34px;line-height:1.2}
.btn{display:inline-flex;align-items:center;gap:18px;background:#25d366;color:#fff;font-weight:800;font-size:64px;padding:22px 50px;border-radius:80px;box-shadow:0 10px 30px rgba(0,0,0,.4)}
.wa svg{width:1.05em;height:1.05em;display:block}
.nome{font-family:PF;font-weight:900;font-size:66px;color:#fff;line-height:1.1;display:flex;flex-direction:column;align-items:center}.nome span{font-family:MS;font-weight:500;font-size:38px;color:#c9d4ee;margin-top:6px}
.de{font-size:44px;font-weight:700;color:#e5be6e;letter-spacing:1px}
#flash{position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,rgba(255,240,205,.95),rgba(240,201,119,0) 65%);opacity:0}
"""
JS = r"""
const W=1080,H=1920; const cv=document.getElementById('bg'); cv.width=W; cv.height=H; const g=cv.getContext('2d');
function rnd(i){const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x);}
const STARS=[...Array(140)].map((_,i)=>({x:rnd(i)*W,y:rnd(i+500)*H*.75,r:.8+rnd(i+900)*2.2,s:rnd(i+1700)*6.28}));
const BOK=[...Array(22)].map((_,i)=>({x:rnd(i+3000)*W,y:rnd(i+3100)*H,r:30+rnd(i+3200)*90,s:rnd(i+3300)*6.28,v:8+rnd(i+3400)*18}));
const PAL=[[255,214,120],[255,246,220],[240,190,90],[150,200,255],[255,170,120]];
// fogos: 1 a cada 2 batidas (no ritmo da musica) + rajada grande quando aparece o 2027
const FW=[]; let id=0;
for(let tb=0.15;tb<TOT;tb+=2*BT){FW.push({t:tb,x:150+rnd(id)*780,y:330+rnd(id+50)*620,c:PAL[id%5],n:84,big:1.25}); id++;}
for(const k of [0,1,2,3,4]){FW.push({t:T27+k*0.12,x:[540,220,860,360,720][k],y:[600,480,500,860,880][k],c:PAL[k],n:90,big:1.5});}
function fire(t){
 g.globalCompositeOperation='lighter';
 for(const f of FW){const dt=t-f.t;
  if(dt>-0.45&&dt<0){const u=1+dt/0.45; const y=H*.98-(H*.98-f.y)*(1-Math.pow(1-u,2)); g.fillStyle='rgba(255,225,160,.9)'; g.beginPath(); g.arc(f.x,y,4,0,7); g.fill();
   g.strokeStyle='rgba(255,200,120,.35)'; g.lineWidth=3; g.beginPath(); g.moveTo(f.x,y); g.lineTo(f.x,y+80); g.stroke();}
  if(dt<0||dt>2.0) continue;
  const al=Math.max(0,1-dt/2.0); const [r,gg,b]=f.c;
  if(dt<0.25){const rg=g.createRadialGradient(f.x,f.y,0,f.x,f.y,260*f.big); rg.addColorStop(0,`rgba(${r},${gg},${b},${.5*(1-dt/.25)})`); rg.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=rg; g.beginPath(); g.arc(f.x,f.y,260*f.big,0,7); g.fill();}
  for(let k=0;k<f.n;k++){const a=k/f.n*6.283+rnd(k+f.t*10)*.2; const v=(260+rnd(k*3+f.t)*220)*f.big;
   const d=v*(1-Math.exp(-2.6*dt))/2.6; const d0=v*(1-Math.exp(-2.6*Math.max(0,dt-.09)))/2.6;
   const x=f.x+Math.cos(a)*d, y=f.y+Math.sin(a)*d+70*dt*dt, x0=f.x+Math.cos(a)*d0, y0=f.y+Math.sin(a)*d0+70*Math.max(0,dt-.09)**2;
   const tw=dt>1.1?(.5+.5*Math.sin(dt*40+k)):1;
   g.strokeStyle=`rgba(${r},${gg},${b},${al*tw})`; g.lineWidth=4.5; g.beginPath(); g.moveTo(x0,y0); g.lineTo(x,y); g.stroke();
   g.fillStyle=`rgba(255,250,235,${al*tw})`; g.beginPath(); g.arc(x,y,3.4,0,7); g.fill();}
 }
 g.globalCompositeOperation='source-over';
}
// confete dourado so na tela final
const CF=[...Array(90)].map((_,i)=>({x:rnd(i+7000)*W,v:180+rnd(i+7100)*220,s:rnd(i+7200)*6.28,w:10+rnd(i+7300)*14,c:['#f0c977','#fff3d0','#e0a83e','#ffffff'][i%4],d:rnd(i+7400)*1.2}));
function confetti(t){ if(t<TFIN) return; const lt=t-TFIN;
 for(const c of CF){const lt2=lt-c.d; if(lt2<0) continue; const y=-40+c.v*lt2; if(y>H+40) continue; const x=c.x+Math.sin(lt2*2+c.s)*40;
  g.save(); g.translate(x,y); g.rotate(lt2*4+c.s); g.scale(1,Math.abs(Math.sin(lt2*6+c.s))+.15); g.fillStyle=c.c; g.globalAlpha=.9; g.fillRect(-c.w/2,-c.w/4,c.w,c.w/2); g.restore();}
 g.globalAlpha=1;}
function bg(t){
 const gr=g.createRadialGradient(W/2,H*.42,80,W/2,H*.5,H*.85); gr.addColorStop(0,'#13306f'); gr.addColorStop(.55,'#0a1c48'); gr.addColorStop(1,'#040a20');
 g.fillStyle=gr; g.fillRect(0,0,W,H);
 for(const s of STARS){g.fillStyle=`rgba(255,255,255,${.25+.35*(.5+.5*Math.sin(t*2+s.s))})`; g.beginPath(); g.arc(s.x,s.y,s.r,0,7); g.fill();}
 for(const b of BOK){const y=(b.y-b.v*t+H*2)%(H+200)-100; const al=.04+.04*Math.sin(t*1.3+b.s);
  const rg=g.createRadialGradient(b.x,y,0,b.x,y,b.r); rg.addColorStop(0,`rgba(240,201,119,${al*2})`); rg.addColorStop(1,'rgba(240,201,119,0)'); g.fillStyle=rg; g.beginPath(); g.arc(b.x,y,b.r,0,7); g.fill();}
 fire(t); confetti(t);
}
const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);
window.render=function(t){
 bg(t); const sc=document.querySelectorAll('.scene'); let fl=0;
 sc.forEach((el,i)=>{const t0=SC[i][0],t1=SC[i][1]; const last=i==sc.length-1;
  if(t<t0-0.01||t>=t1){el.style.opacity=0; return;}
  // CHICOTE COM DESFOQUE: entra da direita (0,28 s) e sai para a esquerda (0,28 s), com borrao horizontal
  const wi=i>0?1-ease((t-t0)/0.28):0, wo=last?0:ease((t-(t1-0.28))/0.28);
  el.style.opacity=1; el.style.transform=`translateX(${(wi*620-wo*620).toFixed(1)}px)`; el.style.filter=`blur(${((wi+wo)*26).toFixed(1)}px)`;
  if(Math.abs(t-t0)<.2 && i>0) fl=Math.max(fl,.6*(1-Math.abs(t-t0)/.2));
  const lt=t-t0;
  // PUNCH: cada texto entra grande e desfocado e assenta no tamanho certo (na batida)
  el.querySelectorAll('.a').forEach((a,j)=>{const e=i==0?Math.max(.85,ease(lt/.3)):ease((lt-.12-j*2*BT*.55)/.42); a.style.opacity=Math.min(1,e*1.4);
    a.style.transform=`scale(${(1.28-.28*e).toFixed(3)})`; a.style.filter=`blur(${((1-e)*14).toFixed(1)}px)`;});
  const sl=el.querySelector('.script'); if(sl&&lt>1) sl.style.transform=`scale(${1+.02*Math.sin(lt*2.2)})`;
  // contagem 3-2-1 (2 batidas cada) e 2027 explodindo
  const cd=el.querySelector('.cd'); if(cd){
   cd.querySelectorAll('span').forEach(s=>{const k=+s.dataset.k; const a0=k*2*BT, u=(lt-a0)/(2*BT);
    if(u<0||u>1){s.style.opacity=0;return;} const e=ease(u/.35); s.style.opacity=(u>.8?(1-u)/.2:1); s.style.transform=`scale(${(2.4-1.4*e).toFixed(3)})`; s.style.filter=`blur(${((1-e)*16).toFixed(1)}px)`;});
   const yw=el.querySelector('.yrw'); const a27=T27-t0; const e=ease((lt-a27)/.45);
   yw.style.opacity=lt>=a27?1:0; const ph=((t%(2*BT))/(2*BT)); const pu=.5+.5*Math.cos(ph*2*Math.PI);
   yw.style.transform=`translateY(${-340*(lt>=a27?1:0)}px) scale(${((.3+.7*e)*(1+.1*pu)).toFixed(3)})`;
   const yr=el.querySelector('.y27'); yr.style.backgroundPosition=`${(100-((lt*45)%160)).toFixed(1)}% 0`;
   yr.style.filter=`drop-shadow(0 0 ${(18+34*pu).toFixed(1)}px rgba(255,220,130,.9)) drop-shadow(0 0 ${(40+40*pu).toFixed(1)}px rgba(240,180,60,.45))`;
   if(Math.abs(t-T27)<.3) fl=Math.max(fl,1-Math.abs(t-T27)/.3);}
  const lw=el.querySelector('.lw'); if(lw){lw.style.filter=`drop-shadow(0 0 ${(20+16*Math.sin(t*3)).toFixed(1)}px rgba(240,201,119,.7))`;
   const sh=el.querySelector('.shine'); sh.style.backgroundPosition=`${(140-((lt*60)%200)).toFixed(1)}% 0`;}
  const btn=el.querySelector('.btn'); if(btn&&lt>3){const ph=((t%(2*BT))/(2*BT)); btn.style.transform=`scale(${1+.05*(.5+.5*Math.cos(ph*6.283))})`;}
 });
 document.getElementById('flash').style.opacity=fl*.75;
};
"""
async def main():
    sc = []; t = 0
    for n, _ in CENAS: sc.append([t, t + n * B]); t += n * B
    TOT = t; icd = [k for k, (_, h) in enumerate(CENAS) if "class='cd'" in h][0]
    T27 = sc[icd][0] + 6 * B; TFIN = sc[-1][0]
    css = CSS.replace('{LOGO}', LOGO)
    body = ''.join(f"<div class='scene'><div class='col'>{h.replace('{LOGO}', LOGO).replace('{WA}', WA)}</div></div>" for _, h in CENAS)
    html = f"<html><head><meta charset='utf-8'><style>{FONTS}{css}</style></head><body><canvas id='bg'></canvas>{body}<div id='flash'></div><script>const BT={B};const SC={sc};const TOT={TOT};const T27={T27};const TFIN={TFIN};{JS}</script></body></html>"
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
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', str(fr / '%05d.jpg'), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUT], check=True)
    shutil.rmtree(fr, ignore_errors=True)
    print('ok', OUT, round(TOT, 2), 's | cenas:', [round(a, 2) for a, _ in sc], '| 1o corte em', round(sc[1][0], 2))
asyncio.run(main())
