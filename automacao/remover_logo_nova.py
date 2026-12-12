"""Remove a LOGO NOVA (icone de predios + "Imobiliaria Cortes") do meio das fotos do site, SEM cortar a foto.
Uso: python3 remover_logo_nova.py pasta_imovel   (le pasta/orig/*.jpg, grava pasta/limpa/NN.jpg em 4032px + pasta/limpa/_revisao.jpg)

Como funciona (testado em 06/12/2026 no 171052): a logo fica no mesmo lugar em todas as fotos horizontais do imovel.
Comparando as fotos (mediana dos gradientes + variacao entre fotos) acha-se exatamente os tracos da logo; so esses
tracos sao preenchidos (inpainting FSR). Precisa de pelo menos ~6 fotos horizontais com a mesma proporcao.
Fotos verticais/de outra proporcao NAO sao tratadas (ficam de fora do video). Sempre revisar _revisao.jpg:
em areas com muita textura (coqueiros, muro de pedra) pode sobrar uma mancha leve.
"""
import cv2, numpy as np, glob, os, sys
from collections import Counter

pasta = sys.argv[1]
TW = 4032
fs = sorted(glob.glob(os.path.join(pasta, 'orig', '*.jpg')))
shapes = {f: cv2.imread(f, cv2.IMREAD_REDUCED_COLOR_8).shape[:2] for f in fs}
ratio = lambda f: round(shapes[f][1] / shapes[f][0], 2)
hor = [f for f in fs if shapes[f][1] > shapes[f][0]]
if not hor:
    sys.exit('sem fotos horizontais')
r0 = Counter(ratio(f) for f in hor).most_common(1)[0][0]
fs = [f for f in hor if ratio(f) == r0]
if len(fs) < 5:
    print('AVISO: so', len(fs), 'fotos na mesma proporcao; resultado pode ficar fraco')
TH = int(round(TW / r0))
ims = [cv2.resize(cv2.imread(f), (TW, TH), interpolation=cv2.INTER_AREA) for f in fs]

# 1) bordas da logo = mediana dos gradientes (em escala 2400)
sw, sh = 2400, int(2400 / r0)
small = [cv2.resize(i, (sw, sh), interpolation=cv2.INTER_AREA).astype(np.float32) for i in ims]
gx = np.median(np.stack([cv2.Sobel(i, cv2.CV_32F, 1, 0, ksize=3) for i in small]), 0)
gy = np.median(np.stack([cv2.Sobel(i, cv2.CV_32F, 0, 1, ksize=3) for i in small]), 0)
mag = np.sqrt((gx ** 2 + gy ** 2).sum(2))
e = (mag > 35).astype(np.uint8)
# a logo fica no centro: descarta bordas da foto
cx0, cx1 = int(sw * 0.3), int(sw * 0.7); cy0, cy1 = int(sh * 0.25), int(sh * 0.75)
keep = np.zeros_like(e); keep[cy0:cy1, cx0:cx1] = 1; e *= keep
ys, xs = np.where(e)
if len(xs) < 200:
    sys.exit('logo nao encontrada (talvez as fotos nao tenham a logo nova)')
k = TW / sw
x0, x1 = int(xs.min() * k) - 60, int(xs.max() * k) + 60
y0, y1 = int(ys.min() * k) - 60, int(ys.max() * k) + 60
eF = cv2.resize(e, (TW, TH), interpolation=cv2.INTER_NEAREST)[y0:y1, x0:x1]
near = cv2.dilate(eF, np.ones((31, 31), np.uint8)) > 0

# 2) opacidade: onde a logo cobre, as fotos variam menos entre si
I = np.stack([im[y0:y1, x0:x1] for im in ims]).astype(np.float32)
sd = I.std(0).mean(2)
bg = cv2.medianBlur(np.clip(sd, 0, 255).astype(np.uint8), 61).astype(np.float32)
a = np.clip(1 - cv2.GaussianBlur(np.clip(sd / np.maximum(bg, 1), 0, 1.2), (0, 0), 1.2), 0, 1)

# 3) mascara so dos tracos (limiar 0.18 + dilatacao 9 = melhor resultado no teste)
m = ((a > 0.18) & near).astype(np.uint8)
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
m = cv2.dilate(m, np.ones((9, 9), np.uint8))

out_dir = os.path.join(pasta, 'limpa'); os.makedirs(out_dir, exist_ok=True)
# 12/12/2026: salva a mascara para o preenchimento com LaMa (remover_logo_lama.py), bem mais limpo que o FSR
np.savez_compressed(os.path.join(out_dir, '_mascara.npz'), m=m, x0=x0, y0=y0, TW=TW, TH=TH)
if '--so-mascara' in sys.argv:
    print('mascara salva'); sys.exit(0)
thumbs = []
for f, im in zip(fs, ims):
    pad = 60
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(TW, x1 + pad), min(TH, y1 + pad)
    crop = im[Y0:Y1, X0:X1].copy()
    mm = np.zeros(crop.shape[:2], np.uint8); mm[y0 - Y0:y0 - Y0 + m.shape[0], x0 - X0:x0 - X0 + m.shape[1]] = m
    res = np.zeros_like(crop); cv2.xphoto.inpaint(crop, 1 - mm, res, cv2.xphoto.INPAINT_FSR_FAST)
    im[Y0:Y1, X0:X1] = res
    cv2.imwrite(os.path.join(out_dir, os.path.basename(f)), im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    t = cv2.resize(im[Y0:Y1, X0:X1], (500, int(500 * (Y1 - Y0) / (X1 - X0))))
    cv2.putText(t, os.path.basename(f), (8, 28), 0, 0.9, (0, 255, 255), 2); thumbs.append(t)
    print('ok', os.path.basename(f), flush=True)
h = max(t.shape[0] for t in thumbs)
thumbs = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 0, cv2.BORDER_CONSTANT) for t in thumbs]
rows = [np.hstack(thumbs[i:i + 3] + [np.zeros_like(thumbs[0])] * (3 - len(thumbs[i:i + 3]))) for i in range(0, len(thumbs), 3)]
cv2.imwrite(os.path.join(out_dir, '_revisao.jpg'), np.vstack(rows))
print('revise', os.path.join(out_dir, '_revisao.jpg'))
