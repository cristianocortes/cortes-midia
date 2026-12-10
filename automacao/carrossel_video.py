"""carrossel_video.py: transforma laminas PRONTAS de carrossel (4:5, arte final) em video 9:16 tela cheia,
com cortes na batida da musica e transicoes em alta (chicote com desfoque, zoom punch, flash), sem mexer na arte.
- A lamina inteira fica visivel (nunca cortada); o espaco acima/abaixo e preenchido com o PROPRIO fundo da lamina
  (borda estendida + degrade escuro), nunca faixa desfocada.
- "apagar": faixas [y0,y1] da lamina a cobrir com o fundo logo acima (ex.: "ARRASTE PARA O LADO", que nao faz sentido em video).
- Push-in lento (zoom) em cada lamina; cada lamina dura "batidas" (numero par) de 60/bpm s.
- Sem musica: o audio entra depois com mix_acervo.sh (meta/ IG+FB, tiktok/ TT), 5o argumento = duracao da 1a lamina.
Uso: python3 carrossel_video.py config.json
config: {"saida":..., "bpm":117, "y":240, "zoom":0.035, "apagar":[[1206,1236,1170]],
         "laminas":[{"arquivo":..., "batidas":4, "trans":"whip"|"punch"|"flash"|"corte", "apagar":true}]}
"""
import json, sys, subprocess, numpy as np, cv2
cfg = json.load(open(sys.argv[1]))
W, H, FPS = 1080, 1920, 30
bt = 60.0 / cfg['bpm']; Y0 = cfg.get('y', 285); ZM = cfg.get('zoom', 0.035)

def canvas(path, apagar):
    s = cv2.imread(path)
    s = cv2.resize(s, (W, int(s.shape[0] * W / s.shape[1])), interpolation=cv2.INTER_AREA) if s.shape[1] != W else s
    if apagar:
        for y0, y1, src in cfg.get('apagar', []):
            s[y0:y1] = s[src:src + (y1 - y0)]
    h = s.shape[0]; c = np.zeros((H, W, 3), np.float32)
    c[Y0:Y0 + h] = s
    top = cv2.GaussianBlur(s[3:4].astype(np.float32), (0, 0), sigmaX=80); bot = cv2.GaussianBlur(s[h - 4:h - 3].astype(np.float32), (0, 0), sigmaX=80)  # cor lisa, sem listras
    for y in range(Y0):
        c[y] = top * (0.55 + 0.45 * (y / Y0))
    rest = H - Y0 - h
    for i in range(rest):
        c[Y0 + h + i] = bot * (1 - 0.45 * (i / max(rest, 1)))
    return c

def zoom(img, z):
    if z <= 1.0001: return img
    M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z)
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def mblur(img, k):
    k = int(k) | 1
    if k < 3: return img
    ker = np.zeros((1, k), np.float32); ker[0] = 1.0 / k
    return cv2.filter2D(img, -1, ker)

def shift(img, dx):
    M = np.float32([[1, 0, dx], [0, 1, 0]])
    return cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)

L = cfg['laminas']
imgs = [canvas(l['arquivo'], l.get('apagar', True)) for l in L]
durs = [l['batidas'] * bt for l in L]
starts = np.cumsum([0] + durs[:-1]); total = sum(durs); N = int(round(total * FPS))
TW = 0.24  # duracao das transicoes (s), centradas no corte

def base(i, t):
    p = (t - starts[i]) / durs[i]
    return zoom(imgs[i], 1 + ZM * min(max(p, 0), 1.15))

out = cfg['saida']
pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                      stdin=subprocess.PIPE)
for f in range(N):
    t = f / FPS
    i = int(np.searchsorted(starts, t, side='right') - 1)
    fr = base(i, t)
    # transicao de entrada da lamina i (no corte starts[i]) e de saida para i+1
    for j in (i, i + 1):
        if j <= 0 or j >= len(L): continue
        tc = starts[j]; tr = L[j].get('trans', 'corte'); d = t - tc
        if abs(d) > TW / 2 and not (tr == 'punch' and 0 <= d < 0.3) and not (tr == 'flash' and 0 <= d < 0.18): continue
        if tr == 'whip' and abs(d) <= TW / 2:
            p = (d + TW / 2) / TW  # 0..1
            a = base(j - 1, t); b = base(j, t)
            sp = np.sin(np.pi * p)
            if p < 0.5: fr = mblur(shift(a, -W * 0.9 * (p / 0.5) ** 2), 6 + 140 * sp)
            else: fr = mblur(shift(b, W * 0.9 * ((1 - p) / 0.5) ** 2), 6 + 140 * sp)
        elif tr == 'punch' and 0 <= d < 0.3:
            fr = zoom(base(j, t), 1 + 0.09 * (1 - d / 0.3) ** 2)
        elif tr == 'flash' and 0 <= d < 0.18:
            fr = base(j, t) * (1 - 0.85 * (1 - d / 0.18)) + 255 * 0.85 * (1 - d / 0.18)
    pr.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
pr.stdin.close(); pr.wait()
print('ok', out, round(total, 2), 's', 'cortes:', [round(x, 2) for x in starts[1:]])
