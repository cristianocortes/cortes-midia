#!/usr/bin/env python3
"""
angulo360.py — "FAZ UM ÂNGULO 360" (instrução fixa do Cristiano, 13/12/2026).

Transforma UMA foto bem aberta (360° equirretangular, panorâmica comum ou ultra-wide 0.5x)
num vídeo vertical 9:16 1080x1920 30 fps, 100% fiel: a "janela" do vídeo anda por dentro
da própria foto. Nada é gerado ou inventado.

Uso:
  python3 automacao/angulo360.py foto.jpg saida.mp4 [opções]
  python3 automacao/angulo360.py foto.jpg --so-diagnostico      (só identifica o tipo e avisa problemas)

Opções:
  --tipo auto|360|pano|ultra   força o tipo (padrão: auto)
  --seg N                      duração do movimento (padrão: 360 → 22 s; pano/ultra → pela largura)
  --fov N                      campo de visão VERTICAL em graus no 360 (padrão 90; horizontal fica ~59°)
  --inicio N                   graus onde a volta começa no 360 (0 = centro da foto; padrão 0)
  --sentido horario|anti       sentido do giro/deslize (padrão horario = vira para a direita)
  --selo "Bairro • Cidade-RJ"  selo fixo de localização no topo (área segura), opcional
  --sem-revisao                não gera o _revisao.jpg com 6 quadros

Saída: vídeo SEM áudio (a música entra depois com mix_acervo.sh: meta/ para IG/FB, tiktok/ para TikTok)
       + <saida>_revisao.jpg (6 quadros para conferir) + diagnóstico impresso em JSON.
"""
import sys, os, json, math, argparse, subprocess
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
RAMPA = 0.12  # fração do tempo para acelerar no início e frear no fim (ease in / ease out)


def perfil(t):
    """Posição 0..1 com velocidade constante no meio e rampas suaves nas pontas (trapezoidal)."""
    a = RAMPA
    vmax = 1.0 / (1.0 - a)
    if t <= 0: return 0.0
    if t >= 1: return 1.0
    if t < a:
        return 0.5 * vmax * t * t / a
    if t > 1 - a:
        u = 1 - t
        return 1.0 - 0.5 * vmax * u * u / a
    return 0.5 * vmax * a + vmax * (t - a)


def carregar(p):
    im = Image.open(p)
    try:
        from PIL import ImageOps
        im = ImageOps.exif_transpose(im)
    except Exception:
        pass
    return cv2.cvtColor(np.array(im.convert('RGB')), cv2.COLOR_RGB2BGR)


def emenda_360(img):
    """Diferença entre a 1ª e a última coluna (numa foto 360 elas se encontram). 0 = perfeito."""
    h = img.shape[0]
    a = img[int(h * .15):int(h * .85), :3].astype(np.float32).mean(1)
    b = img[int(h * .15):int(h * .85), -3:].astype(np.float32).mean(1)
    return float(np.abs(a - b).mean())


def inclinacao(gray):
    """Mediana do desvio (graus) das linhas quase verticais. >1,5° = foto torta."""
    e = cv2.Canny(gray, 60, 160)
    ls = cv2.HoughLinesP(e, 1, np.pi / 360, 80, minLineLength=gray.shape[0] // 8, maxLineGap=6)
    if ls is None: return None, 0
    dev = []
    for x1, y1, x2, y2 in np.asarray(ls).reshape(-1, 4):
        ang = math.degrees(math.atan2(x2 - x1, y2 - y1))
        ang = (ang + 90) % 180 - 90
        if abs(ang) < 12: dev.append(ang)
    if len(dev) < 4: return None, len(dev)
    return float(np.median(dev)), len(dev)


# ---------- 360° equirretangular → perspectiva (câmera virtual girando, sem olho de peixe) ----------
class Esfera:
    def __init__(self, img, fov_v):
        self.img = img
        self.Hs, self.Ws = img.shape[:2]
        f = (H / 2) / math.tan(math.radians(fov_v) / 2)
        xs = (np.arange(W, dtype=np.float32) - (W - 1) / 2) / f
        ys = (np.arange(H, dtype=np.float32) - (H - 1) / 2) / f
        x, y = np.meshgrid(xs, ys)
        z = np.ones_like(x)
        self.lon0 = np.arctan2(x, z).astype(np.float32)                       # só o giro horizontal (yaw)
        lat = np.arctan2(-y, np.sqrt(x * x + z * z))                           # pitch 0 → verticais retas
        self.my = ((0.5 - lat / np.pi) * self.Hs - 0.5).astype(np.float32)
        self.fov_h = math.degrees(2 * math.atan(math.tan(math.radians(fov_v) / 2) * W / H))

    def quadro(self, yaw_graus):
        lon = self.lon0 + math.radians(yaw_graus)
        mx = ((lon / (2 * np.pi) + 0.5) * self.Ws - 0.5) % self.Ws
        return cv2.remap(self.img, mx.astype(np.float32), self.my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_WRAP)


# ---------- selo fixo de localização ----------
def camada_selo(texto):
    if not texto: return None
    S = 1.0
    cand = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
            '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf']
    fp = next((c for c in cand if os.path.exists(c)), None)
    f = ImageFont.truetype(fp, 46) if fp else ImageFont.load_default()
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    tw = d.textlength(texto, font=f)
    pin = 34
    pw = tw + pin + 28 + 56
    x0 = (W - pw) / 2; y0 = 300; ph = 84                                    # topo, fora dos 15% de cima
    d.rounded_rectangle([x0, y0, x0 + pw, y0 + ph], radius=42, fill=(10, 20, 40, 150))
    cx = x0 + 28 + pin / 2; cy = y0 + ph / 2 - 6                            # alfinete desenhado (sem emoji)
    d.ellipse([cx - pin / 2, cy - pin / 2, cx + pin / 2, cy + pin / 2], fill=(235, 64, 52, 255))
    d.polygon([(cx - pin / 2 + 3, cy + 6), (cx + pin / 2 - 3, cy + 6), (cx, cy + pin / 2 + 14)], fill=(235, 64, 52, 255))
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(255, 255, 255, 255))
    tx = x0 + 28 + pin + 16; ty = y0 + (ph - 52) / 2
    d.text((tx + 2, ty + 2), texto, font=f, fill=(0, 0, 0, 160))
    d.text((tx, ty), texto, font=f, fill=(255, 255, 255, 255))
    a = np.array(lay).astype(np.float32)
    rgb = cv2.cvtColor(a[:, :, :3].astype(np.uint8), cv2.COLOR_RGB2BGR).astype(np.float32)
    alpha = (a[:, :, 3:4] / 255.0)
    ys, xs = np.where(alpha[:, :, 0] > 0)
    box = (ys.min(), ys.max() + 1, xs.min(), xs.max() + 1)
    return rgb, alpha, box


def aplicar_selo(fr, sel):
    if sel is None: return fr
    rgb, al, (y0, y1, x0, x1) = sel
    reg = fr[y0:y1, x0:x1].astype(np.float32)
    fr[y0:y1, x0:x1] = (reg * (1 - al[y0:y1, x0:x1]) + rgb[y0:y1, x0:x1] * al[y0:y1, x0:x1]).astype(np.uint8)
    return fr


def diagnostico(img, tipo_forcado='auto'):
    h, w = img.shape[:2]
    r = w / h
    em = emenda_360(img)
    fecha = em < 18
    if tipo_forcado != 'auto':
        tipo = tipo_forcado
    elif 1.9 <= r <= 2.1 and fecha:
        tipo = '360'
    elif r >= 1.9:
        tipo = 'pano'
    else:
        tipo = 'ultra'
    avisos = []
    small = cv2.resize(img, (1600, int(1600 * h / w))) if w > 1600 else img
    g = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    lum = float(g.mean())
    nit = float(cv2.Laplacian(g, cv2.CV_64F).var())
    if lum < 85: avisos.append(f'foto ESCURA (brilho médio {lum:.0f}/255): acender as luzes e abrir as janelas')
    if nit < 60: avisos.append(f'foto BORRADA/sem nitidez (índice {nit:.0f}): segurar firme, celular na altura do peito')
    if tipo == '360':
        giro = 'volta completa de 360°'
        if em > 10: avisos.append(f'EMENDA visível onde a foto fecha o círculo (diferença {em:.0f}): girar sem sair do lugar')
        ppg = w / 360; precisa = H / 90
        if ppg < 0.6 * precisa:
            avisos.append(f'RESOLUÇÃO baixa para 360 ({w}x{h}): o vídeo vai ficar menos nítido; ideal ≥ 6000 px de largura')
        if abs(r - 2) > 0.02: avisos.append(f'proporção {r:.2f}:1 (360 deveria ser 2:1): conferir se é mesmo equirretangular')
    elif tipo == 'pano':
        giro = 'deslize de ponta a ponta da foto (não fecha o círculo: NÃO usar "360°" na legenda)'
        if fecha and 1.9 <= r <= 2.1:
            pass
        if h < 1400: avisos.append(f'altura só {h} px: vai ampliar {H / h:.1f}x, pode perder nitidez')
    else:
        giro = 'pouco giro (menos de 90°): para um giro bonito, tire uma PANORÂMICA ou foto 360°'
        avisos.append('foto ULTRA-WIDE 0.5x: o movimento fica curto; recomendado tirar panorâmica (modo Panorama do celular)')
        if h < 1400: avisos.append(f'altura só {h} px: vai ampliar {H / h:.1f}x, pode perder nitidez')
    return dict(tipo=tipo, largura=w, altura=h, proporcao=round(r, 2), emenda=round(em, 1),
                brilho=round(lum), nitidez=round(nit), giro=giro, avisos=avisos)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('foto'); ap.add_argument('saida', nargs='?')
    ap.add_argument('--tipo', default='auto', choices=['auto', '360', 'pano', 'ultra'])
    ap.add_argument('--seg', type=float); ap.add_argument('--fov', type=float, default=90)
    ap.add_argument('--inicio', type=float, default=0.0)
    ap.add_argument('--sentido', default='horario', choices=['horario', 'anti'])
    ap.add_argument('--selo'); ap.add_argument('--so-diagnostico', action='store_true')
    ap.add_argument('--sem-revisao', action='store_true')
    a = ap.parse_args()

    img = carregar(a.foto)
    dg = diagnostico(img, a.tipo)
    sinal = 1 if a.sentido == 'horario' else -1

    if dg['tipo'] == '360':
        esf = Esfera(img, a.fov)
        dg['fov_vertical'] = a.fov; dg['fov_horizontal'] = round(esf.fov_h, 1)
        # foto torta? mede as verticais em 4 vistas
        devs = [inclinacao(cv2.cvtColor(esf.quadro(y), cv2.COLOR_BGR2GRAY))[0] for y in (0, 90, 180, 270)]
        devs = [d for d in devs if d is not None]
        if devs and max(abs(d) for d in devs) > 2:
            dg['avisos'].append(f'horizonte/paredes TORTOS (até {max(abs(d) for d in devs):.1f}°): nivelar o celular ao fotografar')
        T = a.seg or 22.0
        quadro = lambda p: esf.quadro(a.inicio + sinal * 360.0 * p)
    else:
        h, w = img.shape[:2]
        esc = H / h
        big = cv2.resize(img, (max(W, int(round(w * esc))), H), interpolation=cv2.INTER_LANCZOS4 if esc > 1 else cv2.INTER_AREA)
        dev, n = inclinacao(cv2.cvtColor(cv2.resize(img, (1600, int(1600 * h / w))) if w > 1600 else img, cv2.COLOR_BGR2GRAY))
        if dev is not None and abs(dev) > 1.5:
            dg['avisos'].append(f'foto TORTA ({dev:+.1f}° nas paredes/portas): nivelar o celular ao fotografar')
        curso = big.shape[1] - W
        if curso < 40:
            dg['avisos'].append('foto não é mais larga que a tela 9:16: não há o que percorrer (precisa ser panorâmica)')
        # ~ 22 s para atravessar uma panorâmica longa; mínimo 8 s, máximo 25 s
        T = a.seg or float(min(25, max(8, curso / 260)))
        xa, xb = (0, curso) if sinal > 0 else (curso, 0)

        def quadro(p):
            x = xa + (xb - xa) * p
            M = np.float32([[1, 0, -x], [0, 1, 0]])                           # subpixel: deslize liso
            return cv2.warpAffine(big, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    dg['duracao_s'] = round(T, 1)
    print(json.dumps(dg, ensure_ascii=False, indent=1))
    if a.so_diagnostico or not a.saida:
        return

    sel = camada_selo(a.selo)
    N = int(round(T * FPS))
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
           '-movflags', '+faststart', a.saida]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    amostras = {int(N * k / 5) if k < 5 else N - 1 for k in range(6)}
    rev = []
    for i in range(N):
        fr = aplicar_selo(quadro(perfil(i / (N - 1))), sel)
        pr.stdin.write(np.ascontiguousarray(fr).tobytes())
        if i in amostras: rev.append(fr.copy())
    pr.stdin.close(); pr.wait()
    if pr.returncode != 0:
        sys.exit('ffmpeg falhou')
    if not a.sem_revisao and rev:
        th = [cv2.resize(f, (270, 480)) for f in rev]
        cv2.imwrite(os.path.splitext(a.saida)[0] + '_revisao.jpg', np.hstack(th), [cv2.IMWRITE_JPEG_QUALITY, 88])
    print(f'OK: {a.saida} ({T:.1f} s, {N} quadros)')


if __name__ == '__main__':
    main()
