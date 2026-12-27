#!/usr/bin/env python3
"""Edita o video do avatar: corta pausas, acelera leve, gancho e destaques grandes, musica do acervo baixa."""
import subprocess, sys, re

SRC = "/home/claude/avatar/orig.mp4"
DUR = 47.496
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
SPEED = 1.08
KEEP_PAUSE = 0.12
DESTAQUES = False
MUS_VOZ = 0.30    # musica ~10 dB abaixo da voz (Cristiano 27/12: estava inaudivel)
MUS_FINAL = 0.85  # musica sobe na tela final  # Cristiano 27/12: sem faixas, o video ja tem as legendas originais  # segundos de pausa mantidos

# pausas detectadas (silencedetect -35 dB / 0,25 s)
PAUSES = [(3.32,3.85),(5.79,6.25),(8.60,8.93),(11.22,11.50),(13.84,14.20),(16.23,16.59),
          (20.23,20.62),(26.83,27.19),(32.01,32.36),(33.09,33.41),(36.25,36.62),(37.35,37.65),
          (40.29,40.65),(43.29,43.56),(44.51,44.76)]

# destaques (tempo ORIGINAL inicio, fim, linha1, linha2)
CALLS = [  # alinhado com as legendas amarelas originais (deteccao por cor)
    (0.0, 5.4, "IMÓVEL DE R$ 300 MIL:", "QUANTO DE ENTRADA?"),
    (5.5, 9.3, "EXEMPLO:", "IMÓVEL DE R$ 300 MIL"),
    (9.4, 14.0, "ENTRADA DE 20%", "= R$ 60 MIL"),
    (14.1, 18.7, "O FGTS", "PODE AJUDAR"),
    (18.8, 23.4, "ATÉ 35 ANOS", "PARA PAGAR"),
    (23.4, 28.0, "PARCELA DE ATÉ", "30% DA RENDA"),
    (28.1, 35.0, "ANÁLISE DE CRÉDITO,", "IMÓVEL E DOCUMENTOS"),
    (35.1, 40.5, "DEPOIS:", "CONTRATO E CARTÓRIO"),
    (40.5, 45.0, "O QUE MAIS TE TRAVA?", "ENTRADA OU PARCELA?"),
]

def speech_intervals(cut_from=None, cut_to=None):
    """Intervalos de fala, com as pausas reduzidas e (opcional) um bloco removido."""
    edges = [0.0]
    for a, b in PAUSES:
        mid_keep = KEEP_PAUSE / 2
        edges += [a + mid_keep, b - mid_keep]
    edges.append(DUR)
    iv = [(edges[i], edges[i+1]) for i in range(0, len(edges), 2)]
    if cut_from is not None:
        iv = [(a, b) for a, b in iv if b <= cut_from + 0.1 or a >= cut_to - 0.1]
    return iv

def mapper(iv):
    def m(t):
        acc = 0.0
        for a, b in iv:
            if t <= a: return acc / SPEED
            if t <= b: return (acc + t - a) / SPEED
            acc += b - a
        return acc / SPEED
    return m

def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\u2019")

def build(out, music, handle, short, card):
    iv = speech_intervals(26.83, 40.65) if short else speech_intervals()
    m = mapper(iv)
    total = sum(b - a for a, b in iv) / SPEED
    calls = [] if not DESTAQUES else [c for c in CALLS if not (short and 28 <= c[0] < 40.4)]
    parts = []
    for i, (a, b) in enumerate(iv):
        parts.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS[v{i}];"
                     f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{i}];")
    n = len(iv)
    cat = "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vc][ac];"
    vf = (f"[vc]setpts=PTS/{SPEED},scale=1080:1920:flags=lanczos,fps=30")
    BAND_Y = 1215  # faixa sobre a mesa, dentro da area segura (acima de 75%)
    for a, b, l1, l2 in calls:
        ta, tb = m(a), m(b)
        if a == 0.0: ta = 0.0
        en = f"enable='between(t,{ta:.2f},{tb:.2f})'"
        vf += (f",drawbox=x=40:y={BAND_Y}:w=1000:h=220:color=black@0.55:t=fill:{en}"
               f",drawtext=fontfile={FONT}:expansion=none:text='{esc(l1)}':fontsize=64:fontcolor=white:"
               f"x=(w-text_w)/2:y={BAND_Y+22}:{en}"
               f",drawtext=fontfile={FONT}:expansion=none:text='{esc(l2)}':fontsize=84:fontcolor=0xFFD23F:"
               f"x=(w-text_w)/2:y={BAND_Y+108}:{en}")
    vf += "[vb];"
    CARD = 3.0; XF = 0.4
    vf += (f"[2:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[cd];[vb]format=yuv420p,setsar=1[vb2];"
           f"[vb2][cd]xfade=transition=fade:duration={XF}:offset={total-XF:.3f}[vo];")
    total_v = total + CARD - XF
    fo = max(total + CARD - XF - 2.5, 0)
    af = (f"[ac]atempo={SPEED},loudnorm=I=-16:TP=-1.5:LRA=11,apad=pad_dur={CARD}[voz];"
          f"[1:a]atrim=0:{total+CARD+0.5:.2f},asetpts=PTS-STARTPTS,loudnorm=I=-16:TP=-1.5:LRA=11,"
          f"volume='if(lt(t,{total:.2f}),{MUS_VOZ},{MUS_FINAL})':eval=frame,"
          f"afade=t=in:d=0.3,afade=t=out:st={fo:.2f}:d=2[mus];"
          f"[voz][mus]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
    fc = "".join(parts) + cat + vf + af
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", SRC, "-i", music, "-loop", "1", "-t", f"{CARD+0.5}", "-i", card, "-filter_complex", fc,
           "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
           "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
           "-movflags", "+faststart", "-t", f"{total_v:.2f}", out]
    subprocess.run(cmd, check=True)
    print(out, f"{total_v:.1f}s")

if __name__ == "__main__":
    A = "/home/claude/cortes-acervo-musicas/"
    O = "/home/claude/avatar/"
    build(O+"avatar_entrada_IG_curto.mp4", A+"meta/Gentle_The_Road.m4a", "@imobiliariacortes", True, O+"card_IG.png")
    build(O+"avatar_entrada_TT_curto.mp4", A+"tiktok/Late_Spring.m4a", "@cristianocortes.imoveis", True, O+"card_TT.png")
    build(O+"avatar_entrada_IG_completo.mp4", A+"meta/Gentle_The_Road.m4a", "@imobiliariacortes", False, O+"card_IG.png")
