# Automação de posts — Imobiliária Côrtes

Ferramentas e estratégia usadas pela tarefa agendada diária ("Posts diários Imobiliária Côrtes").
Regras de marca, contato, legendas e vídeo: skill **anuncio-imovel-cortes** (sempre carregar antes).

## Ferramentas (python3, rodar a partir desta pasta)
| Script | O que faz |
|---|---|
| `imoveis.py listar` | lista todos os imóveis **à venda** do site (código + URL) |
| `imoveis.py baixar CODIGO pasta` | baixa todas as fotos em resolução máxima (`pasta/orig`) + `info.json` (preço, descrição) |
| `remover_logo.py pasta [--auto]` | tira a logo do centro das fotos → `pasta/clean/` (até 4032 px) + `_revisao.jpg`. Use `--auto` se sobrar logo |
| `carrossel.py config.json` | carrossel vertical IG 4:5 e TikTok 9:16 (foto inteira + fundo desfocado + títulos + tela final) |
| `video.py config.json` | Reel/TikTok 9:16 1080x1920 com pan/Ken Burns, gancho, legendas por cena, tela final e música original |
| `musica.py saida.wav seg estilo seed` | trilha original (tropical, lofi, house, cinematic), termina com fade de 5 s |

Hospedagem da mídia para o Buffer: commitar na branch `midia-diaria` deste repositório (público), na pasta
`midia/AAAA-MM-DD/<codigo>/`, e usar `https://raw.githubusercontent.com/cristianocortes/cortes-midia/midia-diaria/<caminho>`.
Cada arquivo < 95 MB. Só apagar (git rm) pastas cujos posts já saíram há mais de 3 dias.

## Estratégia (revisar semanalmente com as métricas)
- **Ritmo:** 2 posts por dia em cada canal. Base 12h e 19h (Brasília). Um dos dois horários é "de teste" e varia
  (09h, 12h30, 18h, 20h30) para descobrir o melhor; registrar em `historico.json`.
- **Dois imóveis por dia:** um de **alto padrão / natureza** (alcance) e um **acessível ≤ R$ 450 mil** (contato).
  Alternar qual sai 12h e qual sai 19h.
- **Formatos intercalados:** imóvel A → Reel (vídeo) no IG + vídeo no TikTok; imóvel B → carrossel 4:5 no IG +
  carrossel de fotos 9:16 no TikTok. No dia seguinte inverte (A carrossel, B vídeo). Nunca 3 posts iguais seguidos no mesmo canal.
- **Ganchos (calendário da skill):** Seg "Quanto custa?", Ter POV, Qua oportunidade até R$ 400 mil, Qui sítios/natureza,
  Sex "Você moraria aqui?", Sáb alto padrão, Dom carrossel comparativo. Variar a abertura entre vídeos.
- **Escolha do imóvel:** priorizar fotos bonitas e de boa resolução (≥ 3000 px, 12+ fotos, fachada/piscina/vista/natureza
  bem iluminadas). Pular imóveis com fotos escuras, poucas fotos ou só terreno sem atrativo. Nunca locação.
  Não repetir o mesmo imóvel em menos de 7 dias; nunca o mesmo imóvel 2x no mesmo dia no mesmo canal.
- **Fila do plano grátis:** máximo 10 agendados por canal. Manter no máximo 9 (1 de folga). Sem vaga → rascunho com o dueAt planejado.
- **Medir:** toda semana comparar alcance, salvamentos, compartilhamentos e comentários por gancho, formato e horário;
  dobrar o que funciona e trocar o que não funciona. Anotar a conclusão em `historico.json` → `aprendizados`.

## Fatos confirmados pelo Cristiano (valem mais que o site)
- Barreira (174998): o rio fica **nos fundos** do terreno (não "dentro"/"cortando").
- Casa Bananal (169955): R$ 849.000, aberto a propostas, documentação OK.
