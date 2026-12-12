"""remover_logo_lama.py (12/12/2026): tira a LOGO NOVA com LaMa usando a mascara do remover_logo_nova.py.
Uso: python3 remover_logo_nova.py pasta --so-mascara && python3 remover_logo_lama.py pasta
Le pasta/orig/*.jpg (horizontais da mesma proporcao), grava pasta/limpa/NN.jpg + _revisao.jpg. Uma foto por vez (pouca memoria).
Precisa: pip install torch torchvision simple-lama-inpainting (--no-deps)."""
import sys, os, glob, numpy as np, cv2
from PIL import Image
from simple_lama_inpainting import SimpleLama
pasta = sys.argv[1]; out = os.path.join(pasta, 'limpa')
d = np.load(os.path.join(out, '_mascara.npz')); m, x0, y0, TW, TH = d['m'], int(d['x0']), int(d['y0']), int(d['TW']), int(d['TH'])
lama = SimpleLama(); thumbs = []
for f in sorted(glob.glob(os.path.join(pasta, 'orig', '*.jpg'))):
    im = cv2.imread(f); h, w = im.shape[:2]
    if w <= h or abs(w / h - TW / TH) > 0.02: continue
    im = cv2.resize(im, (TW, TH), interpolation=cv2.INTER_AREA) if (w, h) != (TW, TH) else im
    pad = 160
    X0, Y0 = max(0, x0 - pad), max(0, y0 - pad); X1, Y1 = min(TW, x0 + m.shape[1] + pad), min(TH, y0 + m.shape[0] + pad)
    crop = im[Y0:Y1, X0:X1]
    mm = np.zeros(crop.shape[:2], np.uint8); mm[y0 - Y0:y0 - Y0 + m.shape[0], x0 - X0:x0 - X0 + m.shape[1]] = m
    mm = cv2.dilate(mm, np.ones((13, 13), np.uint8)) * 255
    res = np.array(lama(Image.fromarray(cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)), Image.fromarray(mm)))[:crop.shape[0], :crop.shape[1]]
    im[Y0:Y1, X0:X1] = cv2.cvtColor(res, cv2.COLOR_RGB2BGR)
    cv2.imwrite(os.path.join(out, os.path.basename(f)), im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    thumbs.append(cv2.resize(im[Y0:Y1, X0:X1], (400, int(400 * (Y1 - Y0) / (X1 - X0)))))
    print('ok', os.path.basename(f), flush=True)
rows = [np.hstack(thumbs[i:i + 4] + [np.zeros_like(thumbs[0])] * (4 - len(thumbs[i:i + 4]))) for i in range(0, len(thumbs), 4)]
cv2.imwrite(os.path.join(out, '_revisao.jpg'), np.vstack(rows)); print('revise', os.path.join(out, '_revisao.jpg'))
