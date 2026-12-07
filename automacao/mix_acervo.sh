#!/bin/bash
# Troca o audio pela musica do ACERVO (cortes-acervo-musicas: meta/ so IG+FB, tiktok/ so TikTok). Inicio em drop_s-2.4, fades, -14 LUFS.
# uso: mix_acervo.sh video.mp4 musica.m4a drop_s saida.mp4 [segundo_do_1o_corte]
# com o 5o argumento, o drop da musica cai exatamente no 1o corte do video (fim do gancho)
V=$1; M=$2; D=$3; OUT=$4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
G=${5:-2.4}
MD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$M")
# trava (08/12): se a musica acabar antes do video, comeca mais cedo (nunca deixar o video sem som no fim)
S=$(python3 -c "print(max(0,min($D-$G,$MD-$DUR-0.1)))")
FO=$(python3 -c "print($DUR-3.5)")
ffmpeg -v error -y -i "$V" -ss $S -i "$M" -map 0:v -map 1:a -c:v copy -af "afade=t=in:d=0.3,afade=t=out:st=$FO:d=3.5,loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -t $DUR -movflags +faststart "$OUT"
echo ok $OUT $(du -m "$OUT"|cut -f1)MB
