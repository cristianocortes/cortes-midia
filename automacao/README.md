# ⚠️⚠️ TIKTOK: 2 VÍDEOS POR DIA — CRISTIANO, 30/12/2026 (vale a partir de 31/12; sobre o '1 post por dia' no TikTok)
- Motivo: TikTok com poucas views. Análise de 30/12 (60 posts, 30/11-29/12): os virais foram todos Guapimirim/serra (02/12 R$ 260 mil piscina 33 mil; 16/12 sítio Parada Modelo 28 mil; 14/12 R$ 170 mil 5,9 mil; 05/12 POV 5,8 mil); Búzios/Cabo Frio nunca passaram de 653 no TT; desde 20/12 (1 TT/dia, metade Lagos) o máximo foi 741.
- Daqui para frente: 2 TikToks por dia, 14:00 e 19:00, cada um de um imóvel DIFERENTE, com vídeo, gancho e música (acervo tiktok/) próprios. Instagram continua 1 imóvel por dia (Reel teste + Reel normal) e sem post separado no Facebook.
- O 1º TikTok é o imóvel do dia (Lagos no dia de Lagos, de preferência às 14h). O 2º é outro imóvel: de preferência Guapimirim/serra, preço surpresa (até ~R$ 300 mil) ou natureza/piscina, ou um campeão em nova rodada (vídeo e gancho novos, 1x/semana).
- O Cristiano NÃO aprovou (30/12) tirar Lagos do TikTok nem repostar campeão no mesmo dia: Lagos continua podendo ir ao TikTok.
- Aprovação automática das 07h01: tratar os 2 TikToks do dia como os demais rascunhos.

# ⚠️ REEL NORMAL + REEL DE TESTE — CRISTIANO, 26/12/2026 (substitui o 'só teste' de 24/12 abaixo)
- Cristiano esperava DOIS posts no Instagram por imóvel: um Reel NORMAL (aparece na grade/seguidores) e um Reel de TESTE (não seguidores). Daqui para frente, cada imóvel no Instagram sai nos dois formatos, com VERSÕES DIFERENTES (gancho/ordem/música do acervo meta/ diferentes, para não ser vídeo repetido) e em horários diferentes dentro das janelas (ex.: normal 19:31 e teste 12h30-13h30, ou vice-versa). Normal: `{"type":"reel","shouldShareToFeed":true}`; teste: + `"trialReelGraduationStrategy":"automatic"`.
- Conta como 2 Reels no dia (nunca 3). O Facebook pode repostar o Reel sozinho (via network): não duplicar o mesmo vídeo no FB.

# ⚠️ REEL DE TESTE EM TODO REEL DE IMÓVEL — CRISTIANO, 24/12/2026 ("vamos fazer nas demais para ver se dá resultado")
- Todo Reel de IMÓVEL no Instagram (Guapimirim, Búzios e demais regiões) sai como Reel de teste: no `create_post`/`edit_post`, `metadata.instagram` = `{"type": "reel", "shouldShareToFeed": true, "trialReelGraduationStrategy": "automatic"}` (Instagram mostra primeiro a não seguidores e libera para os seguidores se for bem). Sem colaboradores nesses posts.
- Não vale para vídeos institucionais/datas (Natal, sonho 2027, captação), salvo pedido dele.
- Avaliar na segunda 28/12 e na seguinte: views de não seguidores, tempo assistido e comentários dos Reels de teste x Reels normais anteriores; propor manter ou voltar.

# ⚠️⚠️ BÚZIOS NO ORGÂNICO — CRISTIANO, 24/12/2026 (Búzios é de extrema importância; SÓ orgânico, sem anúncio pago; vale sobre a 'Estratégia Búzios' de 14/12 no que conflitar)
- Base (Windsor, 30 dias até 24/12): Reels de Búzios/Cabo Frio 105-372 de alcance e 4-6 s assistidos x Guapimirim à noite ~1.000-2.500. O público seguidor é local (Guapimirim/Rio/Magé); o comprador de Búzios não segue.
- Ganchos (alternar, 1 por post): (1) mar/praia ou distância da praia no 1º quadro + preço acessível; (2) POV de fim de semana ('POV: sábado de manhã na sua casa em Búzios'); (3) comparação Búzios x Guapimirim, 'Comenta 1 ou 2'; (4) fato raro confirmado (piscina com vista pro mar, a X min da praia); (5) potencial de temporada, sem prometer valor. Preço alto (milhões) nunca no gancho.
- Todo Reel de Búzios como REEL DE TESTE (Buffer metadata.instagram.trialReelGraduationStrategy = 'automatic'): aparece primeiro para não seguidores.
- 1ª linha da legenda com a busca 'Casa à venda em Búzios RJ' + bairro; texto na tela com Búzios + bairro; 12-15 s.
- Localização no app: pedir ao Cristiano para marcar Armação dos Búzios (Buffer não marcou).
- Parcerias (colaboradores no Reel) só com conta de Búzios que ele indicar e que aceitar.

# ⚠️ FOTO HORIZONTAL: DUAS FOTOS NA MESMA CENA — CRISTIANO, 23/12/2026 (permissão, vale para fotos do site e para fotos que ele enviar)
- Pode usar DUAS fotos horizontais na mesma cena 9:16: uma em cima e outra embaixo, ao mesmo tempo, a de cima andando para a DIREITA e a de baixo para a ESQUERDA (ou o contrário com `"rev": true`). Cada foto continua INTEIRA, percorrida de ponta a ponta; nunca recorte lateral.
- `video_efeitos.py`: cena `{"dupla": ["foto_cima.jpg", "foto_baixo.jpg"], "seg": 2.5-3, "texto": "..."}` (linha branca fina separando; `zoom` padrão 0 para não perder nada da foto).
- Usar de vez em quando, misturada com as cenas de 1 foto em tela cheia (não o vídeo todo). Melhor com 2 ambientes que combinam (sala + cozinha, quarto + banheiro, piscina + área gourmet). Nunca na abertura (0-3 s), que é a melhor cena sozinha em tela cheia. O rótulo da cena tem que valer para as duas fotos.
- Mandar 1 vídeo de TESTE ao Cristiano na 1ª vez que usar.

# ⚠️⚠️⚠️ SEM POST SEPARADO NO FACEBOOK — CRISTIANO, 22/12/2026 à noite (vale sobre TODAS as regras abaixo e sobre o prompt da tarefa das 20h01 que fala em vídeo/post/horário do Facebook)
- O Instagram do Cristiano já compartilha AUTOMATICAMENTE no Facebook. Então NÃO fazer vídeo separado para o Facebook e NÃO criar post no canal do Facebook no Buffer (6b0f1c048541f09ecb0e7e62).
- Por imóvel: só 2 vídeos (Instagram com música do acervo meta/, que também vai para o Facebook; TikTok com música do acervo tiktok/) e só 2 rascunhos no Buffer: TikTok 19:00 e Instagram 19:31.
- Legenda do Instagram vale para as duas redes: manter o link do WhatsApp (wa.me) nela.
- Aprovação automática das 07h01 e checagem diária: ignorar o canal do Facebook. Rascunho antigo de FB sem tag (ex.: 6b2a7ddbcc1f5b7f8251e422, 174569) NÃO deve ser reaproveitado nem agendado.
- Se ele pedir de novo um post só do Facebook (carrossel, foto), aí sim fazer.

# ⚠️⚠️ ESTILO APROVADO "É ASSIM QUE EU GOSTO" — CRISTIANO, 21/12/2026 (vídeo do sítio 105466, Rio Soberbo; vale para todo vídeo feito com FILMAGEM dele)
- Referência: midia/2026-12-21/105466/sitio_105466_IG.mp4 (configs em automacao/estilo_2112_105466/).
- SPEED RAMP em toda cena em que ele anda pra frente (e no campo/jardim): ACELERA rápido e cai em CÂMERA LENTA na parte que chama atenção; acelera, lento, acelera, lento. No video_efeitos.py: `"rampa": [2.4-2.8, 0.42-0.5]` em cada trecho de vídeo (o lento cai em ~45% da cena; escolher o `ss` para o lento pegar o melhor ponto). Gancho em velocidade normal/lenta para dar tempo de ler.
- 100% ESTABILIZADO: rodar `estabilizar.py` em cada vídeo bruto (rio/água: faixa 0 0.35, para rastrear margem/pedras; caminhada/campo: 0.05 0.6, sigma 40). Medir antes/depois; vídeo do iPhone que já vem estável fica como está. NÃO usar o vidstab do ffmpeg em água.
- Abrir e fechar na maior atração natural (rio/cachoeira), com preço + bairro no 1º quadro, selo fixo, rótulo curto por cena, transições corte/entra_esq/entra_dir/whip + 1 zoom, tela final com preço, pergunta e linha do proprietário.

# ⚠️⚠️ TESTE "1 POST POR DIA" — CRISTIANO, 20/12/2026 (7 dias: 21/12 a 27/12; vale sobre o ritmo de 2 posts/dia, os horários invertidos de 17/12 e a grade LOCAL + LITORAL de 15/12 enquanto durar)
- Motivo (dele): na análise, compensa 1 vídeo por dia no horário estratégico (base: 20/12, só a campeã 179903 à noite).
- 1 imóvel por dia, 1 post em CADA rede (vídeo, gancho, legenda e música próprios por rede), sempre no horário nobre da noite: FB 18:30, TikTok 19:00, IG 19:31.
- ALTERNÂNCIA: dia de GUAPIMIRIM (região da serra) e dia de BÚZIOS, um sim, outro não: 21 Guapimirim (seg), 22 Búzios, 23 Guapimirim (qua), 24 Búzios, 25 Guapimirim, 26 Búzios, 27 Guapimirim. Búzios no mesmo horário da noite, para comparar em igualdade.
- Série "Proprietário" (captação seg/sex) e o 2º post do dia ficam suspensos durante o teste. Story continua (no máximo 1 por dia).
- Material do Cristiano até 20h continua com prioridade; sem material, Plano B do site seguindo a alternância.
- AVALIAÇÃO na segunda 28/12 (junto com o teste dos horários): views, tempo assistido, comentários e contatos no WhatsApp por post, Guapimirim x Búzios e contra a semana de 2 posts/dia; propor manter, ajustar ou voltar ao ritmo anterior. Depois de 27/12, sem novo ok do Cristiano, volta o ritmo anterior.
- CONFIRMADO pelo Cristiano em 20/12: Búzios/litoral no horário da noite e captação pausada durante o teste. "Dia de Búzios" = dia da REGIÃO DOS LAGOS (Búzios OU Cabo Frio; ele usa "Búzios" para os dois).
- PRORROGAÇÃO: se der certo, ele prorroga por mais 7 dias (28/12 a 03/01), mantendo a alternância (28 Lagos, 29 Guapimirim, 30 Lagos, 31 Guapimirim, 01 Lagos, 02 Guapimirim, 03 Lagos). Só prorrogar com o ok dele na análise de 28/12.
- AVISO DIÁRIO (pedido dele 20/12): tarefa agendada de manhã cedo (07:17) manda push: qual imóvel sai HOJE à noite e de qual região é o material de AMANHÃ, para ele mandar o material cedo.

# ⚠️⚠️ HORÁRIOS INVERTIDOS — CRISTIANO, 17/12/2026 à noite (vale sobre o item 2 da "GRADE DIÁRIA LOCAL + LITORAL" de 15/12 e sobre o item 2 da "ESTRATÉGIA BÚZIOS" de 14/12)
- DIA = LITORAL (Búzios/Cabo Frio): IG 12:32, TikTok 14:00, FB 14:30.
- NOITE = LOCAL (Guapimirim, Magé, Teresópolis, Cachoeiras de Macacu): FB 18:30, TikTok 19:00, IG 19:31 (horário nobre para o público da região).
- Motivo: 16/12 sítio 180138 à noite IG 1.706 / TT 2.117 views x Búzios 181596 de dia IG 286 / TT 210; desde 08/12 IG Guapimirim mediana ~640 x litoral ~180. Comprador do litoral é de fora e chega por busca/anúncio pago, depende menos do horário.
- Litoral continua só dentro das janelas do dia (12h-15h); nunca entre 22h e 10h. Vale a partir de 18/12 (posts de 18/12 já trocados).
- TESTE de 2 semanas: comparar os dois lados na segunda 28/12 (views, tempo assistido, comentários, contatos no WhatsApp) e propor manter ou ajustar.

# ⚠️⚠️ PACOTE DE ENTREGA POR IMÓVEL — CRISTIANO, 17/12/2026 (regra fixa, a partir do material da grade de 18/12; vale sobre as regras abaixo quando houver conflito)
QUANDO: sempre que o Cristiano mandar o material dos imóveis para o dia seguinte, entregar para CADA imóvel (além dos vídeos e dos rascunhos no Buffer, que continuam iguais):
1. PORTAIS (OLX, ZAP, Viva Real, Chaves na Mão): 2 títulos (tipo + bairro + diferencial) e 1 descrição completa, respeitando o limite de cada portal.
2. REELS E TIKTOK (prioridade): 1 roteiro de 15 a 20 s, no estilo e com as MESMAS transições que ele já usa (não mudar). Gancho nos 3 primeiros segundos, com preço ou diferencial. TikTok: legenda curta e 3 a 5 hashtags (substitui "até 15").
3. INSTAGRAM E FACEBOOK: legenda com hashtags locais + 3 variações de anúncio (A, B e C), dizendo o que cada uma testa. Carrossel só 1 vez por semana.
4. HORÁRIO sugerido para cada rede.
5. CONCORRENTES: quase nenhum usa vídeo; destacar sempre o vídeo. Guapimirim (Alpha 1 e condomínios): vista da serra e lazer do condomínio. Magé: preço no gancho. Búzios e Cabo Frio: argumento de investimento e temporada.
6. SKILLS: anuncio-imovel-cortes, copy-anuncio-cortes, roteiro-reels-cortes e social-media-cortes; passar tudo pela revisor-cortes e entregar SÓ A VERSÃO FINAL (sem rascunho, sem lista do que mudou).
7. Sempre CRECI 78491 e WhatsApp (21) 97662-0027. NUNCA inventar dados: se faltar algo, PERGUNTAR.

Como aplicar (notas do Claude, não são texto dele):
- LIMITES: ZAP e Viva Real = título 10 a 100 caracteres, descrição 50 a 3.000, sem HTML (documentação oficial developers.grupozap.com, conferida em 17/12/2026). OLX = título até ~70 (skill dele; limite oficial não encontrado). Chaves na Mão = não publica limite. Regra prática: títulos até 70 e descrição até 3.000, para o mesmo texto servir nos 4. Contar os caracteres por código antes de entregar.
- TÍTULO DE PORTAL: a ordem agora é tipo + bairro + diferencial (a de 16/12 começava pelo atributo). Diferencial concreto (piscina, vista, condomínio, m²); nunca o padrão "Casa com 3 quartos à venda".
- VARIAÇÕES: A = preço; B = estilo de vida; C = a terceira coisa que fizer mais sentido (litoral: investimento/temporada; condomínio: lazer; demais: chamada para o vídeo ou documentação ok, se confirmada). Cada uma muda UMA coisa. Texto principal com gancho até 125, título até 40, descrição até 30.
- TEMPORADA: citar o potencial, nunca valor, ocupação ou retorno. Se for condomínio, perguntar se permite temporada antes de usar.
- VISTA DA SERRA / LAZER: só se aparecer no material ou no site.
- HASHTAGS: TikTok 3 a 5; Instagram até 5 (vale sobre os números das skills); Facebook até 3.
- IMÓVEL RURAL (sítio, fazenda, terreno rural; Cristiano 17/12): não citar financiamento, porque é complicado financiar; citar só a documentação que ele confirmar (ex.: "escritura pública"). Não perguntar de novo sobre financiamento nesses casos. Nunca escrever que aceita financiamento.
- FALTOU DADO: entregar o que dá, deixar de fora o que falta e mandar as perguntas numa lista única e curta no começo.
- FORMATO: uma mensagem por imóvel, pronta para copiar, na ordem: perguntas (se houver), Portais, Roteiro, TikTok, Instagram, Facebook, Anúncios A/B/C, Horários.
- Plano B (sem material até 20h): segue como antes, sem este pacote, a não ser que ele peça.

# ⚠️ CAPTAÇÃO SUTIL NOS VÍDEOS DE IMÓVEIS — CRISTIANO, 16/12/2026 à noite (a partir da grade de 18/12)
Pedido dele: captar proprietários pelos vídeos de imóveis que já fazemos, em TODAS as regiões, no MESMO JEITO E ESTILO (confirmado por ele: Guapimirim, Magé, Teresópolis e Região dos Lagos; vale também para Cachoeiras de Macacu; só troca o nome da cidade), sempre de forma SUTIL: "só quem está lendo ali".
1. LEGENDA (todo post de imóvel, 3 redes): uma linha discreta no fim, logo ACIMA do rodapé "Cristiano Côrtes – CRECI 78491 | WhatsApp...", começando com 🔑 (legenda não aceita cor; a chave é o destaque), sem caixa alta, com a cidade do imóvel: "🔑 Tem imóvel em Búzios e pensa em vender? Fale comigo." Sem repetir telefone nem link (o rodapé já traz). Variar a frase entre os posts. Em Búzios a linha também vai no bloco em espanhol: "🔑 ¿Tenés una propiedad en Búzios y pensás en vender? Escribime."
2. VÍDEO: só na TELA FINAL, abaixo do "Segue", em BRANCO e NEGRITO, 2 linhas, tamanhos 42/36 (decisão final do Cristiano em 16/12, depois de ver em turquesa: não mudar cor nem tamanho), via final.proprietario no video_efeitos.py ("Tem imóvel em Cabo Frio pra vender?\nFale com a Côrtes"). Nunca no gancho, nas cenas, na capa ou na pergunta de interação.
   FRASE ÚNICA PARA A REGIÃO DA SERRA (Cristiano 16/12, vale sobre "cidade do imóvel"): todo imóvel de Guapimirim, Magé, Teresópolis ou Cachoeiras de Macacu usa UMA frase só com as 3 cidades, nunca uma versão por cidade. Tela final: "Tem imóvel em Guapimirim,\nMagé ou Teresópolis pra vender?\nFale com a Côrtes". Legenda: "🔑 Tem imóvel em Guapimirim, Magé ou Teresópolis e pensa em vender? Fale comigo." Região dos Lagos continua com a cidade do imóvel.
3. A chamada principal continua sendo a do comprador. Nunca prometer venda, prazo ou valor.
4. Vídeo semanal para proprietário COM imóvel real (proposto para 21/12): Cristiano ainda NÃO respondeu; não produzir sem o ok dele.

# ⚠️⚠️ CONTEXTO DE CONCORRÊNCIA — CRISTIANO, 17/12/2026 (regra fixa; revisar todo mês, próxima revisão: 18/01/2027, segunda)
Texto dele:
- Concorrentes usam título padrão de portal ("Casa com 3 Quartos à venda..."). Nos 4 portais, abra o título com um atributo concreto do imóvel (vista, piscina, condomínio, cachoeira, metragem do terreno) + bairro + cidade.
- Nunca comece título com aviso negativo ("NÃO ACEITA FINANCIAMENTO", "sem RGI"). Se houver restrição, explique na descrição de forma positiva ("pagamento à vista" / "direto com o proprietário"). Quando a documentação estiver ok, destaque "RGI ok / documentação em dia".
- Referência de preço em Guapimirim: casas entre R$ 3,2 mil/m² (Favoritta) e R$ 5,3 mil/m² (Miranda). Se o imóvel estiver abaixo da média, use isso no gancho ("abaixo do preço da região").
- Gancho do Reels/TikTok (15-20 s, manter o estilo e as transições atuais): primeira frase com preço ou parcela + o melhor atributo. Ex.: "3 quartos em Guapimirim por menos de R$ 450 mil".
- Nas variações A/B de Instagram/Facebook, teste sempre: A = gancho de preço/parcela; B = gancho de estilo de vida (natureza, serra, mar).
- Sítios: inclua distância do Rio e o que dá para fazer no terreno. Alpha 1 (Limoeiro): a F.C. Patrício vende casas lá por R$ 620-800 mil; no anúncio da Côrtes, mostre o que o site dela não mostra (vídeo, vista da serra, lazer do condomínio). Magé: a San & Sil domina com ~300 anúncios de R$ 130-450 mil, só com fotos e título padrão. Destaque o que ela não mostra: vídeo, gancho e parcela.
- Búzios/Cabo Frio: separe entrada (Rasa, Unamar: "sua casa na praia a partir de...") de alto padrão (Geribá, Ferradura: vista mar, pé na areia). Para apartamentos pequenos, cite potencial de aluguel de temporada sem prometer valores.
- Suba o mesmo Reels como vídeo do anúncio no ZAP, Viva Real, OLX e Chaves na Mão.
- Rodapé obrigatório: Cristiano Côrtes – CRECI 78491 | WhatsApp (21) 97662-0027.

Como aplicar junto com as regras que já existem (notas do Claude, não são texto dele):
- DADO SÓ DO SITE OU DO CRISTIANO: parcela, distância do Rio, vista mar, pé na areia, RGI ok e "direto com o proprietário" só entram se o site ou ele informar. Sem parcela informada, gancho de preço. Nunca calcular parcela nem distância.
- "SÓ À VISTA"/restrição: positivo, mas claro na descrição; nunca esconder a restrição (ex.: sem RGI).
- "ABAIXO DO PREÇO DA REGIÃO" (Cristiano 16/12 à noite: pode citar, muita gente não sabe que está abaixo): usar SEMPRE que for verdade, e de preferência mostrar o número ("R$ 3,5 mil/m², abaixo da média da região"). Casa em Guapimirim, conta = preço ÷ área construída (privativa) do site; vale se der menos de R$ 4.250/m² (meio da referência de 3,2 a 5,3 mil). Acima disso NÃO usar, pois seria propaganda enganosa: trocar por preço aberto + atributo, ou "barato ou caro?". Sítio, terreno e outras cidades: só com referência de preço própria.
- NUNCA citar nome de concorrente em vídeo, legenda, anúncio ou comentário; os nomes são só referência interna.
- A/B no orgânico: o mesmo imóvel sai com A em uma rede e B na outra (IG/FB), alternando a cada dia qual rede leva A; anotar em `formatos_` no historico.json. O 1º quadro continua com bairro + preço nas duas; muda a frase do gancho. No anúncio pago, A e B rodam no mesmo conjunto.
- TikTok passa de 12-20 s para 15-20 s. Reels IG/FB: 15-20 s.
- Rodapé: uma linha só no fim da legenda, antes das hashtags, exatamente como ele escreveu. O link wa.me continua onde já ficava.
- PORTAIS: o Claude não tem acesso de publicação ao ZAP, Viva Real, OLX e Chaves na Mão. Entregar na mensagem de aprovação, por imóvel: o Reels do IG (arquivo) + título + descrição de portal, para o Cristiano subir.
- Revisão mensal: na data acima, conferir preços e nomes da concorrência, propor a atualização ao Cristiano e trocar a data.

# ⚠️⚠️ GRADE DIÁRIA LOCAL + LITORAL E TRÁFEGO PAGO — DECISÃO DO CRISTIANO 15/12/2026 (vale sobre a regra 9 do prompt IG/FB de 15/12 e sobre a "Estratégia Búzios" de 14/12 quando houver conflito)
1. TODO DIA, em cada rede: 1 imóvel LOCAL (Guapimirim, Magé ou Teresópolis) + 1 imóvel do LITORAL (Búzios ou Cabo Frio). Nunca 2 do litoral no mesmo dia na mesma rede.
2. Horários: IG LOCAL 12:32 e LITORAL 19:31; FB LOCAL 14:30 e LITORAL 18:30; TikTok LOCAL 14h (fórmula do preço) e LITORAL 19h. Rever em 2 semanas (segunda 28/12) comparando os dois lados; se o local cair muito, trocar os horários.
3. TRÁFEGO PAGO: SÓ Búzios e Cabo Frio, SÓ na Meta (Instagram + Facebook; nada no TikTok). Cristiano turbina pelo próprio Instagram o Reel de alto padrão que ele mandar: objetivo "mensagens no WhatsApp"; público Rio de Janeiro + Niterói + São Paulo, 30-65 anos (Argentina em teste separado, com linha em espanhol). Medir custo por conversa e conversas que viram cliente, não views. Post turbinado nunca com áudio em alta do app (só acervo licenciado).
4. SÉRIE "CÔRTES BÚZIOS" / "CÔRTES CABO FRIO" (para o seguidor reconhecer na hora): selo/faixa fixa da série no 1º quadro e na capa, mesma estrutura de capa no grid; legenda começa com "BÚZIOS •" ou "CABO FRIO •"; destaques de stories "Búzios" e "Cabo Frio"; story avisando todo post do litoral; canal de transmissão "Imóveis em Búzios e Cabo Frio" no Instagram (Cristiano cria no app); fim do vídeo: "Segue a Côrtes pra ver os imóveis de Búzios antes de todo mundo".
6. LEGENDA BILÍNGUE EM BÚZIOS (Cristiano 15/12, REGRA FIXA): todo post de imóvel de BÚZIOS (IG, FB e TT, orgânico ou anúncio) leva a legenda COMPLETA em português e, logo depois, a mesma legenda COMPLETA em ESPANHOL ARGENTINO (modelo que o Cristiano mandou para o 181557):
   PT: "BÚZIOS • 📍 Bairro, Armação dos Búzios-RJ • R$ X • diferencial" / ficha / pergunta / 📤 / 📲 WhatsApp + wa.me / 🔔 segue / Cristiano Côrtes | CRECI 78491
   ES: "BÚZIOS • 📍 Bairro, Armação dos Búzios, Brasil • R$ X millones (reales) • casa de alto nivel con pileta" / ficha ("5 suites • terreno en esquina...") / "¿Vivirías acá? Comentá SÍ o NO 👇" / "📤 Mandásela a quien sueña con una casa en Búzios" / "📲 WhatsApp +55 21 97662-0027: wa.me com texto em espanhol (Hola, quiero saber mas sobre...)" / "🔔 Seguí a Côrtes y enterate antes que nadie de las propiedades en Búzios" / Cristiano Côrtes | CRECI 78491
   Vocabulário argentino: pileta (piscina), quincho/parrilla SÓ se o site disser churrasqueira, acá, vos (comentá, seguí, mandásela). Preço sempre em R$ ("reales"), nunca converter. Sem as linhas curtas 🇦🇷/🇺🇸 quando houver o bloco completo.
   Hashtags no fim, uma linha só: IG no máximo 5 no total misturando PT e ES (ex.: #buzios #armacaodosbuzios #marinabuzios #casaenbuzios #argentinosenbuzios); TT até 15; FB até 3. Cabo Frio continua só em português até ele pedir.
5. Antes do 1º anúncio: bio cobrindo as duas frentes, 1 Reel do litoral entre os 3 fixados, comentário fixado em todo post (quem chega pelo anúncio olha o perfil antes de seguir).

# ⚠️⚠️ NOVO PROMPT DE CONTEÚDO IG/FB — CRISTIANO 15/12/2026 (vale sobre as regras de IG/FB anteriores quando houver conflito; música do acervo, fotos inteiras e nunca inventar dado continuam valendo)
Base (relatório 15/12): IG 30 dias 24.425 views, 74,4% de não seguidores, 18 comentários, 88 shares, 56 saves, +70 seguidores; 28 de 32 reels com 0 comentários; vídeos de 29-30 s vistos 6-8 s; skip rate dos fracos 58-91%; só 5 stories. FB 28 dias: 44.398 views; foto única do sítio Parada Modelo R$ 650 mil = 13.080 views.
Campeões: duplex aluguel Centro R$ 2.000/mês (3.448 views, 7 com., 30 shares, 27 follows); casa com piscina Jardim Guapimirim R$ 170 mil (1.663); Refúgio Encantador (1.656, 8 com.).
1. IG: 1 reel forte por dia como teste principal, alternando com dias de 2 reels. Nunca 2 reels do mesmo imóvel no mesmo dia. Horários 12:32 e 19:31.
2. 0-2 s: melhor cena + texto grande com BAIRRO e PREÇO. Nada de fachada fraca, logo ou conversa antes.
3. Reel 15-20 s: abertura forte, 4-6 cenas curtas, preço e chamada no fim. Tour longo vai para link/WhatsApp.
4. PROIBIDO "chuta o preço" (e contagem para revelar preço). Pergunta de OPINIÃO com preço aberto: "R$ 170 mil com piscina em Guapimirim: barato ou caro?", "Você pagaria R$ 2.000 nesse duplex no Centro?", "Riacho no quintal: sonho ou dor de cabeça?".
5. Legenda IG: 1ª linha bairro + preço + diferencial; ficha curta (quartos, área, código); pergunta de opinião; "Manda pra quem quer sair do aluguel"; WhatsApp (21) 97662-0027; no máximo 5 hashtags locais.
6. Fim de todo reel: "Segue a Côrtes que toda semana tem imóvel novo em Guapimirim".
7. Todo post vem com o COMENTÁRIO FIXADO pronto (repete a pergunta de opinião). Cristiano responde na 1ª hora.
8. STORY TODO DIA: enquete SIM/NÃO do imóvel do dia, bastidor de visita ou imóvel novo com foto e preço; entregar o texto do story junto.
9. Pauta: aluguel até ~R$ 2.000, casa até ~R$ 400 mil, piscina, riacho e vista em Guapimirim e região. Alto padrão fora da região = exceção. (Conflito com a estratégia Búzios de 14/12: perguntado ao Cristiano em 15/12.)
10. Captação de proprietário: no máximo 1 por semana, dor nos 2 primeiros s ("Seu imóvel está há meses sem vender?"), prova rápida, chamada para avaliação; separada do conteúdo de comprador.
11. FB: repetir o formato da foto campeã (foto única forte, preço e bairro na 1ª linha), WhatsApp e link do imóvel logo no começo; republicar os reels com legenda adaptada.
12. Bio IG sugerida: "Casas, sítios e aluguéis em Guapimirim e região 🏡 Novo imóvel toda semana · WhatsApp (21) 97662-0027"; fixar os 3 melhores reels.
Entrega por dia: imóvel + objetivo (seguidor/comentário/compartilhamento/lead); roteiro segundo a segundo com texto dos 2 primeiros s; legenda IG; legenda FB; comentário fixado; story com enquete; horário (12:32 ou 19:31) e por quê.
Metas 14 dias (não promessas): skip rate < 40%; watch time > metade da duração; sair do zero de comentários; mais shares/saves/follows por reel. Comparar cada reel com 48 h: views, % não seguidores, skip rate, watch time, shares+saves, comentários, follows, profile visits.
1ª tarefa (15/12): perguntar ao Cristiano os imóveis disponíveis na semana (bairro, preço, quartos, área, código, diferencial) antes de montar o plano de 7 dias. Sem a resposta, a tarefa das 20h01 segue o Plano B só com dados do site, já com estas regras.

## APROVAÇÃO AUTOMÁTICA ÀS 07h (Cristiano, 13/12/2026)
Se o Cristiano não aprovar os rascunhos do dia até as 07h00, o Claude aprova sozinho: troca a tag para "aprovado" e agenda no horário planejado (ou no próximo horário livre dentro das janelas, se o planejado já passou). Isso é feito por uma tarefa agendada às 07h01. Nunca deixar o dia sem post por falta de aprovação.

## SEM MATERIAL ATÉ AS 20h = PLANO B OBRIGATÓRIO (Cristiano, 13/12/2026 — regra nº 1 junto com a de cima)
- Se o Cristiano não mandar material até as 20h, a tarefa das 20h01 monta SOZINHA a grade do dia seguinte com imóveis do site: um imóvel bom que ainda não foi repetido naquela rede, ou um que esteja tendo bastante repercussão (campeões/melhores métricas).
- NUNCA deixar um dia sem post: no mínimo 2 posts por dia em CADA rede (Instagram, TikTok e Facebook).
- Se não houver imóvel realmente bom no site, completar as vagas com anúncio de CAPTAÇÃO da imobiliária, no estilo dos vídeos de divulgação de 14/12 (automacao/divulgacao_anim.py, configs em automacao/divulgacao_cfg/; fundo azul da marca, logo dourada, 15-21 s, gancho de dor do proprietário, pergunta SIM/NÃO ou 1/2). Há 3 de captação já aprovados guardados como rascunho no Buffer (IG ALUGUEL, TT VENDA, FB VENDA) para reaproveitar primeiro.

# ⚠️ ESTRATÉGIA BÚZIOS — APROVADA PELO CRISTIANO EM 14/12/2026 (só imóveis de Armação dos Búzios; Guapimirim e Cabo Frio seguem as regras normais)
Cristiano 14/12: Búzios é onde ele tem MAIS EXPECTATIVA DE VENDA, com valores maiores: Búzios nunca pode ficar de fora da grade.
Base: semana 07-13/12: Búzios razoável no IG (Marina R$ 3,29 mi 406 views; José Gonçalves 204) e fraco no TikTok (148-225 views, ~4-5 s). Comprador de Búzios costuma ser de fora (Rio = 8% do público): o post precisa ser achado pela busca.
1. PRESENÇA: Búzios entra na grade pelo menos 3 dias por semana em cada rede, sempre que houver imóvel de Búzios à venda (site ou material do Cristiano), respeitando os 7 dias sem repetir o mesmo imóvel na mesma rede. No máximo 1 imóvel de Búzios por rede no dia; o outro é de Guapimirim (ou outra cidade da lista). Búzios de valor alto ocupa a vaga de "alto padrão" do dia (regra 7 do CRESCIMENTO).
2. HORÁRIO: Búzios no horário mais forte de cada rede: IG 19h30 (Reel principal; quarta/quinta para o melhor de Búzios), FB 14h30 ou 18h30 (4 h de distância do IG), TikTok 19h (o 14h continua com Guapimirim e a fórmula do preço). Material do Cristiano para o dia vale como ele mandar.
3. ABERTURA: o que Búzios tem de raro, só com dado do site: vista, piscina, praia/bairro conhecido, acabamento ("Casa com vista em Búzios", "A 5 min da praia" só se o site disser). Nada de gancho de "preço baixo" em imóvel caro: preço no fim, com contagem. TikTok 12-15 s.
4. 1x por semana: vídeo COMPARAÇÃO Búzios x Guapimirim ("Casa em Búzios (1) ou casa com piscina em Guapimirim (2)? Comenta"), só com imóveis à venda e preços do site.
5. BUSCA: IG com localização Armação dos Búzios (ou o bairro) marcada; título do TikTok com frase de busca ("casa à venda em Búzios RJ"); hashtags com #buzios + bairro + praia.
6. ENTORNO: pedir ao Cristiano 5-10 s reais da rua/praia/vista; quando houver, abrir o vídeo com isso e rótulo verdadeiro. Foto aérea da região nunca abre o vídeo (regra de 11/12).
7. DISTÂNCIA: só se o site ou o Cristiano informar. Nunca calcular nem inventar.
8. Teste de 2 semanas: comparar Búzios x Guapimirim na segunda 28/12 (views, tempo assistido, comentários, contatos no WhatsApp) e propor manter ou ajustar.

# ⚠️ ESTRATÉGIA DE CAPTAÇÃO (VENDA + ALUGUEL) — APROVADA PELO CRISTIANO EM 13/12/2026
Base: captação orgânica de 11/12 (vídeos longos institucionais) teve IG 25-55 views, TT 63-67 views, ~2 s assistidos, 0 comentários.
1. Orgânico: série curta "Proprietário" 2x por semana (SEGUNDA e SEXTA), alternando VENDA e ALUGUEL, ocupando vagas do dia (os outros dias são de imóveis).
2. Formato: 15-21 s (TT 15-16 s), dor do proprietário escrita JÁ NO 1º QUADRO (sem animação de entrada no gancho), 1 ideia por vídeo, pergunta fácil na tela (SIM/NÃO ou 1/2, alternando tipos), WhatsApp + logo dourada na tela final.
   Ferramenta: `python3 automacao/divulgacao_anim.py config.json` (configs de exemplo em `automacao/divulgacao_cfg/`), depois `mix_acervo.sh` com música do acervo certo. Visual aprovado: azul-escuro, letras grandes, SEM fotos de imóveis e SEM figuras.
3. Conteúdo só com fatos do Cristiano: avaliação profissional; fotos, vídeos e drone; redes, portais e anúncios patrocinados; documentação e financiamento até a entrega das chaves; pós-venda; aluguel garantido por seguradora (sem asterisco); especialistas em locação; administração do contrato e do aluguel; revisão contratual; assinatura digital com validade jurídica; firma reconhecida on-line; +7 anos; regularização/usucapião/inventário/adjudicação. Regiões: Guapimirim, Magé, Teresópolis, Região dos Lagos. Nunca prometer venda, prazo ou resultado.
4. Versão longa (v5) só no tráfego pago (Click-to-WhatsApp), fora do Buffer.
5. Medir: contatos de proprietários no WhatsApp por semana + comentários (não só views). Prova com imóvel alto padrão divulgado por nós só se ele aprovar.

# ⚠️ INSTRUÇÃO FIXA "FAZ UM ÂNGULO 360" (Cristiano, 13/12/2026)
Quando o Cristiano mandar uma foto bem aberta (panorâmica, ultra-wide 0.5x ou 360°) e pedir "faz um ângulo 360", "faz o 360" ou parecido, seguir sem ele precisar explicar:
1. IDENTIFICAR antes de começar e dizer o tipo e o giro possível: `python3 automacao/angulo360.py foto.jpg --so-diagnostico`
   - 360° completa (2:1, fecha o círculo) → giro de 360°; panorâmica comum → deslize de ponta a ponta; ultra-wide 0.5x → pouco giro (até 90°): avisar que é melhor tirar panorâmica.
2. CAMINHO PRINCIPAL (100% fiel, nada gerado): `python3 automacao/angulo360.py foto.jpg saida.mp4 [--selo "Bairro • Cidade-RJ"]`
   - 360: câmera virtual girando na própria foto (perspectiva retilínea, sem olho de peixe, pitch 0 = paredes retas), FOV vertical 90° (≈59° horizontal; ajustável com --fov), 22 s por volta.
   - Panorâmica/ultra: recorte 9:16 deslizando da esquerda para a direita (8-25 s conforme a largura).
   - 1080x1920, 30 fps, velocidade constante com início/fim suaves, sem áudio (música do acervo depois com mix_acervo.sh: meta/ IG/FB, tiktok/ TikTok). Gera `<saida>_revisao.jpg` com 6 quadros: conferir antes de enviar.
   - O script avisa foto escura, borrada, torta, emenda visível e baixa resolução → repassar ao Cristiano com a dica: celular na altura do peito, girar sem sair do lugar, luzes acesas e janelas abertas.
3. CAMINHO ALTERNATIVO (gerador de vídeo) SÓ SE ELE PEDIR. Prompt: "Smooth slow 360-degree camera rotation inside this [room type], camera fixed at chest height in the center of the room, only rotating clockwise, no walking. Use the panoramic reference image as the exact layout of the whole room. Keep every wall, window, door, furniture, floor, ceiling, colors and lighting exactly as in the image. Do not add, remove, move or change any object. Realistic real estate tour, natural daylight, steady gimbal motion, straight vertical lines, no fisheye, no people, no text, no distortion. 10 seconds." Negativo: "people, text, watermark, extra furniture, changed layout, warped walls, bent lines, fisheye, blur, flicker, cartoon, CGI look, fast movement, zoom".
4. ENTREGA: (a) o .mp4 pronto; (b) legenda da Imobiliária Côrtes com WhatsApp (21) 97662-0027 e hashtags da região; (c) o que conferir antes de postar.
5. NÃO PODE FALHAR: imóvel exatamente como na foto; nunca mencionar inteligência artificial na legenda/post; só escrever "360°" na legenda se a foto cobrir o cômodo inteiro (tipo 360).

# ⚠️ LOGO OFICIAL NOVA (Cristiano, 12/12/2026) — usar em TODOS os próximos trabalhos
- Arquivo: `automacao/logo_cortes_dourada.png` (PNG transparente, 2648x1477: ícone de prédios azul + "IMOBILIÁRIA CÔRTES" em letra DOURADA). Original com fundo preto: `logo_cortes_dourada_original_fundo_preto.png`.
- Substitui a `logo_cortes.png` (texto azul) e o ícone + "Imobiliária Côrtes" escrito à mão nas peças.
- Onde usar (onde combinar melhor): TELA FINAL dos vídeos (grande, sobre o azul-escuro/preto), última lâmina do carrossel, capa do carrossel de captação, tela de contato. Nunca nos 3 primeiros segundos como abertura, nunca por cima das fotos do imóvel (regra de 02/12 continua).
- Fica bem sobre fundo escuro (azul-marinho ou preto); em fundo claro o dourado some.

# ⚠️ HORÁRIOS — DECISÃO DO ESTRATEGISTA (08/12/2026, Cristiano delegou: 'analisa você, você é o estrategista')
Base: Buffer TikTok, 51 vídeos (jul-dez/2026), views por faixa: 07-09h mediana 193 (pior) | 10-12h mediana 392 | 13-15h os 2 virais (17/10 13h55: 17.187; 02/12 14h03: 22.236) e, sem eles, média ≈ 660 (melhor) | 16-18h ≈ 445 | 19-21h mediana 418 (estável).
- TIKTOK: 2 por dia, todos os dias: 14h (vídeo mais forte, fórmula do preço surpreendente) + 19h. Sem 12h, sem manhã. 3º vídeo só se o Cristiano pedir.
- INSTAGRAM: 13h + 19h30 (Insights: mais ativos 18h-21h, depois 12h-15h; quarta/quinta para o imóvel mais forte).
- FACEBOOK: 14h30 + 18h30 (mesmas janelas; sem dado próprio ainda).
- Segunda 14/12 (refeita): referências novas IG ≈ 420 views/post e 9 s; TT mediana ≈ 320 views e 6 s (média distorcida pelo viral). Ritmo mantido (IG 2, FB 2, TT 2; 3 só qua/qui). TT: priorizar Guapimirim R$ 250-450 mil com preço no 1º quadro às 14h. 09/12: TT 169476 passou de 12h para 14h; 10/12: TT 171047 de 12h para 14h.
- ATENÇÃO rodízio: 169476 já saiu no TikTok em 05/12 17h55 (264 views) com o mesmo gancho; o historico.json não registrava. Sempre conferir no Buffer (sent) antes de repetir.

# ⚠️ ESTRATÉGIA DO TIKTOK — APROVADA PELO CRISTIANO EM 07/12/2026 (substitui a parte do TikTok da regra 1 do bloco CRESCIMENTO no prompt da tarefa)
Base: relatório do TikTok Studio de 28 dias (34.398 views, +82 seguidores, curtidas 1,88%, comentários 0,23%, compart. 0,39%;
seguidores ativos das 11h às 20h) + Buffer por vídeo: 61% das views vieram de UM vídeo (02/12 14h, cód. 179903,
"Casa com piscina por R$ 260 mil? Sim. 😳": 21.111 views, 54 comentários, 112 compart.); mediana dos outros ≈ 320 views.
Vídeos às 7h-8h foram os piores; tours de 68 s foram mal.
1. TODO DIA tem TikTok (nunca pular dia), de 2 a 3 por dia, nunca mais de 3:
   - QUARTA e QUINTA (dias mais fortes): 3 vídeos — 12h, 14h e 19h.
   - SEG, TER, SEX, SÁB e DOM: 2 vídeos — 14h e 19h.
   - Nunca antes das 11h nem depois das 20h. 14h é o horário nobre do TikTok (o vídeo que viralizou saiu às 14h de uma quarta).
2. FÓRMULA QUE VIRALIZOU (usar no vídeo das 14h sempre que possível): preço surpreendente na 1ª frase e na tela
   ("Casa com piscina por R$ 260 mil? Sim. 😳", "4 suítes por R$ 400 mil") sobre a melhor cena, 12-20 s, pergunta fácil no fim
   (chute do preço / SIM ou NÃO / 1 ou 2). Faixa R$ 250-450 mil primeiro.
3. CAMPEÃO 179903 (casa com piscina R$ 260 mil, Parada Ideal) volta no TikTok e no Instagram 1x por semana com vídeo e gancho NOVOS
   (mín. 3 dias de intervalo). Próxima: quarta 09/12 — TikTok 14h + Instagram 19h30.
4. 1 VÍDEO POR SEMANA QUE NÃO É ANÚNCIO (dica/curiosidade local), ocupando uma das vagas do dia: ex. "Quanto custa morar em Guapimirim?",
   "3 bairros de Guapimirim para morar perto da natureza", "Como comprar sua casa com financiamento". Só com dados do site ou do Cristiano,
   nunca inventar números; vai para aprovação como qualquer post. Sugestão: domingo 14h.
5. Responder comentários na 1ª hora e fixar a resposta pronta (os 54 comentários foram o que fez o vídeo explodir).
6. Na segunda-feira, comparar as views da semana com a mediana de ≈ 320 (meta: subir a mediana, não só ter 1 viral).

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

## ESTILO APROVADO PELO CRISTIANO (02/12/2026) — seguir SEMPRE
- Modelo de referência: vídeo do Sítio 6 lagos (cód. 49230, midia/2026-12-02/49230/49230_video_v2.mp4, config em
  historico.json → "estilo_referencia"). Vídeo 9:16 tela cheia, com música (video_cheio.py), gancho curto na 1ª cena,
  1 legenda curta por cena e TELA FINAL com preço, extra (ex.: Documentação OK), WhatsApp e CRECI.
- Prefira VÍDEO. Se for post de fotos (carrossel "passar pro lado"): sem logo da imobiliária sobre as fotos e SÓ as fotos
  mais bonitas/atraentes (fachada, piscina, lagos, vista, área gourmet, jardim, varanda, sala bonita). NUNCA banheiro,
  área de serviço, corredor, cômodo vazio sem graça, quarto bagunçado, foto escura/sem atrativo. Na dúvida, menos fotos (6-8).
- Nenhuma logomarca sobre as fotos (nem a do site no meio, nem a nossa no canto). Logo só na tela final.
- Cristiano apagou em 02/12 os posts de 57039, 113115, 111342, 81836, 63087, 133838 ("ficaram horríveis"): fotos internas
  fracas, casas simples. Escolher imóveis e cenas com apelo visual forte.

## Ritmo diário (pedido do Cristiano em 02/12/2026 — prioridade sobre as regras antigas abaixo)
15 posts de imóveis por dia, 15 IMÓVEIS DIFERENTES:
- **Instagram:** 5 imóveis/dia misturando formatos (máx. 1-2 Stories): padrão 1 Story + 3 Reels + 1 carrossel 4:5.
  Horários: 08h Story, 10h Reel, 12h30 Reel, 15h carrossel, 19h Reel (dia de 2 Stories: 2º Story 21h e um Reel a menos).
- **Facebook:** OUTROS 5 imóveis = 4 vídeos + 1 carrossel. Horários 08h30, 12h, 15h (carrossel), 18h, 20h30.
- **TikTok:** OUTROS 5 imóveis = 5 vídeos (ou 4 + 1 carrossel). Horários 07h30, 11h, 14h, 18h30, 21h.
- Horário ocupado → próximo livre. Dicas/institucional são extras e não ocupam o lugar dos 5 imóveis.
- Tudo como RASCUNHO com tag "aguardando aprovação"; enviar cada criativo ao Cristiano.


## Ritmo atual (pedido do Cristiano em 05/12/2026 — vale mais que as regras de ritmo acima)
- **3 imóveis por dia**, e cada um sai nas **3 redes** (Instagram, Facebook e TikTok), cada rede em **ordem diferente** e horários espaçados (o mesmo imóvel nunca no mesmo horário em duas redes). Vídeo, gancho e legenda próprios por rede.
- Quando o Cristiano manda vídeos brutos: 3 versões (V1 cinematográfico, V2 viral, V3 POV) com `tour.py`; terra na frente → grama com `grama.py` se ele pedir.
- **FOTOS — COMANDO FINAL DO CRISTIANO (06/12/2026):** todo vídeo de fotos mostra o imóvel TODO: cada foto inteira, de ponta a ponta (`"lado": "pan"`), NUNCA recorte lateral (`esq`/`dir`/`centro`) nem foto cortada. Logo antiga: `remover_logo.py`; LOGO NOVA (prédios): `remover_logo_nova.py pasta` (sem cortar; revisar `limpa/_revisao.jpg`). Use `video_efeitos.py` (por foto: `seg`, `zoom`, `rev`, `trans` fade/flash/punch e `"efeito": "bumerangue"` = pan/zoom vai e volta). De vez em quando soltar efeitos diferenciados (bumerangue, zoom vai e volta, punch, flash), variando entre vídeos, sem perder o foco na casa toda.
- Vídeo de TAKES (Cristiano 05/12): mostrar cada ambiente inteiro, ritmo de tour (velocidade 1,0-2,0x), com transições em alta (whip, spin, glitch, flash, leak) do `tour.py`.
- **MATERIAL DO CRISTIANO (06/12/2026):** assim que ele mandar vídeos/links/fotos para o dia seguinte (em qualquer conversa), registrar NA HORA em `automacao/pedidos.json` com a chave da data (AAAA-MM-DD) e dar push. Com isso o lembrete das 18h55 para sem gastar crédito e a grade das 20h01 não monta Plano B por cima. Sem material até 20h00 → às 20h01 a tarefa monta a grade com os imóveis do site (Plano B), seguindo todas as regras.
- **MÚSICA — COMANDO FINAL DO CRISTIANO (06/12/2026), vale sobre tudo:** SÓ músicas do acervo que ele salvou (repo privado `cortes-acervo-musicas`): `meta/` no Instagram e no Facebook, `tiktok/` no TikTok. NUNCA música gerada (`musica.py`/`musica2.py` não vão mais para vídeo publicado). Cada imóvel tem uma versão Meta e uma versão TikTok. Troca do áudio: `mix_acervo.sh video.mp4 acervo/meta/X.m4a drop_s saida.mp4`. Se o acervo não estiver acessível, NÃO postar com outra música: avisar o Cristiano.
- **TRANSIÇÕES E ESTRATÉGIAS — REGRA DO CRISTIANO (06/12/2026):** usar as transições em alta quando forem relevantes para o imóvel (chicote com desfoque, zoom punch, flash, bumerangue/vai e volta, atravessar a porta, speed ramp) e, sempre que possível, com os cortes NO RITMO DA MÚSICA: em `video_efeitos.py` coloque `"bpm"` (do acervo_*.json) para cada cena durar um número par de batidas, e rode `mix_acervo.sh ... <segundo_do_1o_corte>` para o drop cair no fim do gancho. Todas as estratégias e prompts que o Cristiano já enviou (skill anuncio-imovel-cortes, bloco CRESCIMENTO E ENGAJAMENTO do prompt da tarefa, este README) continuam sendo regra.
- Textos na tela: curtos e sem obviedade (ex.: "Varanda gourmet", "Churrasqueira"; nunca "Varanda coberta" ou "Churrasqueira e entrada"). Música famosa (Alok, O Rappa etc.) NÃO vai no arquivo: só escolhida no app.

## video_efeitos.py — novidades (07/12/2026)
- `"selo": "Bairro • Cidade-RJ"`: selo de localização FIXO do 1º frame até o fim (não sofre transição).
- `"trans": "whip"`: chicote com desfoque horizontal (0,3 s). Use em 2-4 trocas por vídeo.
- `"contagem": true`: 3-2-1 no fim da última cena, antes da tela do preço.
- `{"video": arq, "ss": s, "seg": s, "vel": 1.4}`: trecho de VIDEO real do Cristiano no meio das fotos (mesmos textos, selo e transições).
- `mix_acervo.sh` agora tem trava: se a música acabar antes do vídeo, começa mais cedo (08/12: o Reel do 169467 ficou sem som no fim porque a música tinha 22 s).
- `final.pergunta` e `final.segue`: pergunta de interação e pedido para seguir na tela final (use "Segue @imobiliariacortes" / "Segue @cristianocortes.imoveis", frase curta).
- LOGO NOVA EM POSIÇÕES DIFERENTES (ex.: 49230, fotos 1600x1200): `remover_logo_nova.py` não limpa e as tentativas de 07/12 borraram. Nesse caso, pedir ao Cristiano as fotos originais sem logo.

## IMÓVEL PARA LOCAÇÃO (só quando o Cristiano pedir; cada vez perguntar de novo)
- Hashtags e SEO DE LOCAÇÃO em todas as redes (Cristiano 07/12): linha 🔎 com "Casa para alugar em CIDADE RJ | locação no BAIRRO, aluguel ...";
  IG: #aluguel<cidade> #casaparaalugar #imovelparalocacao #<cidade> #imobiliariacortes; FB: #aluguel<cidade> #casaparaalugar #imovelparalocacao;
  TT: #aluguel<cidade> #casaparaalugar #locacao #imovelparalocacao #aluguel #alugarcasa #casaparalocacao #imovelparaalugar #aluguelrj #<cidade> ... ; título do TikTok com "para alugar" e "Locação".
- Capa com o texto grande "Alugando imóvel no Centro de <cidade>" (`gancho_tam` 112 + `capa_no_gancho`).

## CAPA DOS VÍDEOS (Cristiano, 07/12/2026) — seguir SEMPRE
- Todo Reel do Instagram e todo vídeo do TikTok sai com a capa na MELHOR CENA do imóvel (piscina, vista, área de lazer, riacho), não no 1º frame.
  No `create_post`, defina `assets[].video.metadata.thumbnailOffset` (em ms) no frame dessa cena. Extraia o frame (`ffmpeg -ss`) e confira antes:
  imagem nítida, sem transição/borrão, texto legível. Se o frame do gancho já mostra a melhor cena com a pergunta, pode usar o gancho.
- Se a área de lazer for DO CONDOMÍNIO (não da casa), a capa tem que mostrar o rótulo "do condomínio" na tela (nunca dar a entender que é da casa).
  Nesses casos, gere também uma capa dupla (frente da casa em cima + lazer embaixo, 1080x1920) e envie ao Cristiano para ele trocar no app, se quiser.
- Facebook: o Buffer não aceita escolher capa de vídeo (fica automática); não precisa avisar todo dia.
- Na legenda do SendUserFile de cada criativo, diga em poucas palavras qual cena é a capa.

## Estratégia de variedade
- Cada post = um imóvel diferente; no mesmo dia os 15 das 3 redes são todos diferentes. Na mesma rede, nunca repetir em 7 dias.
- Faltou imóvel: reaproveitar em OUTRA rede um que saiu há 3+ dias (legenda e vídeo próprios) e avisar quantos faltaram.
- Rodízio por `historico.json` → `rodizio` (última data por rede + desempenho). Prioridade: nunca postados, depois os mais antigos.
  Vendido/fora do site sai. Só À VENDA. RETIRADO: 178863 (Sítio do Limoeiro).
- Campeões (169955 e 178503 em 02/12): voltam no máx. 1x/semana por rede, intervalo ≥ 3 dias, sempre com vídeo e gancho novos.
  Ranking toda segunda (14 dias). Abaixo da média não repete no mês.
- Equilibrar faixas que vendem (260/360/450/500 mil) com alto padrão/natureza; "Acabou de chegar" para recém-cadastrados;
  variar ganchos e registrar o que rende; domingo o carrossel IG pode ser "Top 3 da semana".

## Tela cheia sem logo (02/12/2026)
- (ANTIGO, NÃO USAR recorte lateral — Cristiano 06/12 quer foto inteira) `video_cheio.py config.json`: igual ao video.py, mas SEM faixa desfocada. Cada foto: `"lado": "esq"|"dir"` (recorte 9:16 na lateral,
  fora da marca d'água do meio, zoom 1,15→1,22) ou `"pan"` (só foto sem logo). Fotos verticais preenchem a tela.
- `carrossel_cheio.py config.json`: carrossel 4:5 em tela cheia (`"x"` = centro do recorte; com logo use x ≤ 0,21 ou ≥ 0,79).
- SEM logomarca sobre as fotos (Cristiano 02/12): video_cheio.py não põe mais a logo no canto (só na tela final). Use "marca": true no config só se ele pedir.
- A marca nova (prédios) NÃO sai com inpainting (testado 02/12: borra). Escolher o lado olhando os recortes de cada foto.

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

## Prioridade de preço (pedido do Cristiano em 01/12/2026)
As faixas que MAIS VENDEM são **R$ 260 mil, R$ 360 mil, R$ 450 mil e R$ 500 mil**. Pelo menos 1 imóvel por dia
(o "acessível") deve estar entre **R$ 230 mil e R$ 500 mil**, de preferência casa pronta (não terreno). Alto padrão/natureza
continua como 2º imóvel do dia, mas com menos frequência. Confirmar o preço na página do imóvel (meta `price`) antes de postar.

Candidatos levantados em 01/12/2026 (código · preço no site · nº de fotos):
- ~260 mil: 179903 casa c/ piscina 906 m² Parada Ideal R$ 260.000 (foi o Reel de maior alcance em 29/11 — repetir a partir de 06/12) ·
  169476 duplex Bananal R$ 249.999 (35 fotos) · 52586 Caneca Fina R$ 230.000 (22)
- ~300–380 mil: 154218 Cotia R$ 348.000 (37 fotos) · 177730 condomínio Limoeiro R$ 348.000 (título fala 360 mil, confirmar) ·
  174569 casa moderna Centro R$ 360.000 (15) · 175672 Cotia R$ 325.000 (13) ·
  49479 Jd. Guapimirim R$ 300.000 (25, não aceita financiamento) · 159731 Quinta Mariana R$ 300.000 (10) · 180765 duas casas Quinta Mariana R$ 380.000
- ~400–500 mil: 49323 Jd. Guapimirim R$ 450.000 (30, não aceita financiamento) · 49325 casa moderna Cotia R$ 459.000 (25) ·
  116563 Santo Aleixo/Magé R$ 399.000 (36) · 151311 Magé 4 suítes R$ 400.000 (28) · 179222 Búzios condomínio R$ 449.000

**Logo nova (ícone de prédios + texto "Imobiliária Côrtes")**: `remover_logo.py` NÃO limpa; usar `remover_logo_nova.py` (06/12/2026, testado no 171052: tira sem cortar, só pode sobrar mancha leve em textura forte).
Antes de usar fotos, conferir também sombra/reflexo do fotógrafo (ex.: 169476 foto 03, 175730 foto 01 — não usar).

## Facebook (dicas do Painel de negócios, pedido do Cristiano em 01/12/2026)
- Legenda CURTA: ~400-500 caracteres (gancho + linha 🔎 curta + link do site + link do WhatsApp + CRECI + slogan + 3 hashtags).
- SEMPRE manter o link do WhatsApp (wa.me) e o link do site (https://www.imobiliariacortes.com.br/imovel/CODIGO?compra). Ordem do Cristiano: NÃO tirar os links, mesmo com a dica do Facebook.
- Pedir para COMPARTILHAR/MARCAR e para SEGUIR a página (ex.: "Marca quem está procurando casa 👇 e segue a página...").
- Pouca letra maiúscula. Vídeo sempre 9:16 tela cheia.
- Legendas ocultas (CC) e playlist: o Buffer não envia; avisar o Cristiano para ativar no app quando o reel sair.
- Instagram/TikTok continuam com a legenda longa da skill (legenda curta só no Facebook). Pedir para compartilhar/seguir, 9:16 e legendas automáticas valem para as 3 redes.

## Fatos confirmados pelo Cristiano (valem mais que o site)
- **177083 (área 32.000 m² Cotia, R$ 5,5 mi): tem PROJETO PRÉ-APROVADO para condomínio/loteamento (Cristiano 09/12/2026).** Público: investidores que querem comprar a área toda para condomínio de alto padrão ou loteamento.
- **175730 (casa nova Cotia R$ 369.000) foi VENDIDA (01/12/2026)** — não postar, mesmo que ainda apareça no site.
- Barreira (174998): o rio fica **nos fundos** do terreno (não "dentro"/"cortando").
- Casa Bananal (169955): R$ 849.000, aberto a propostas, documentação OK.

## 08/12/2026 — notas
- Buffer: `upload_asset` pede reconexão do conector; `create_post` aceita `assets: [{"video": {"url": RAW_URL, "metadata": {"thumbnailOffset": ms}}}]` direto (funcionou 08/12).
- Logo nova do 179903 (1440x1080): `remover_logo_nova.py` e `remover_logo_regressao.py` (teste 08/12) deixam mancha azul visível. Não usar; pedir ao Cristiano as fotos sem logo.
- Marca d'água de terceiros pequena (ex.: "FERNANDO SOUZA IMÓVEIS" no 171047): inpaint só dos pixels do texto (faixa de ~13 px) resolve.

- 08/12 20h: 49325 (casa nova Cotia, fotos 4032x3024 com logo nova) tambem nao limpou: remover_logo_nova.py deixa fantasma ciano e texto borrado; teste de 'desfazer a mistura' por variancia entre 25 fotos ficou pior (descartado). A logo nova esta em quase todo o catalogo: pedir fotos sem logo ao Cristiano.
- 49325: site diz 2 dormitorios no cabecalho e 3 na descricao; preco 'sem piscina a partir de R$ 459.000' (com piscina sob consulta). Confirmar com o Cristiano antes de postar.
- 08/12: `video_efeitos.py` ganhou `"trans": "zoom"` (zoom through com desfoque radial, 0,4 s). Cristiano pediu (176046): musica eletronica/de suspense, mais fotos e efeito de zoom; pode passar um pouco de 25 s.
- PREFERENCIA DO CRISTIANO (08/12, Reel 176046): fotos DEVAGAR (~3 s cada, pode passar de 25 s), zoom suave (padrao novo do `trans: zoom`; `zoom_forte` so se ele pedir), MANTER o vai e volta (bumerangue), nao repetir a piscina (1x, no meio), riacho/destaque natural no fim.
- 09/12: LOGO NOVA em 4032x3024 (169955): `remover_logo_nova.py` + limpeza dos pontinhos ciano que sobram (mascara B-R>45, G-R>35, G>0,8B na caixa central 38-62% x 36-66% y, dilata 9 px, inpaint TELEA) deixou as fotos limpas. Revisar lado a lado e descartar as que ficam com mancha.

## captacao_anim.py (12/12/2026) — vídeo animado de captação
- `python3 captacao_anim.py video BPM saida_mudo.mp4` / `python3 captacao_anim.py carrossel pasta`: cenas em HTML (fotos reais ao fundo com pan lento, textos entrando um a um, chicote/punch/flash, contador), renderizadas quadro a quadro com Playwright; cada cena dura N batidas da música. Precisa das fontes `@fontsource/playfair-display` e `@fontsource/montserrat` (npm) na pasta do script e de `bg/*.jpg` + `icon.png`.
- Cristiano (12/12): textos precisam de TEMPO PARA LER — cada cena 4-6 s, itens entrando em sequência; nada de lâmina passando em 2 s.
- 12/12 (Cristiano): captação = 7 anos de experiência; sem asterisco; cenas de 7-9 s (mais lento, pode passar de 60 s); letras grandes. ILUSTRAÇÕES (unDraw) REPROVADAS pelo Cristiano: captação sem figuras, só azul escuro + texto grande.

## LOGO NOVA com LaMa (12/12/2026) — melhor que o FSR
- `pip install --break-system-packages "torch==2.8.0" "torchvision==0.23.0" && pip install --break-system-packages --no-deps simple-lama-inpainting` (modelo baixa do GitHub na 1ª vez). 01/01/2027: torch 2.16 não tem mais `torch.jit.load` (LaMa quebra): fixar torch 2.8. Com 7 GB de RAM, não renderizar vídeo enquanto o LaMa roda (processo morto por falta de memória).
- `python3 remover_logo_nova.py pasta --so-mascara && python3 remover_logo_lama.py pasta` (uma foto por vez; ~50 s/foto em CPU; rodar com nohup, o processo único estourava memória).
- Sobra às vezes um pedacinho ciano no centro: 2ª passada com máscara de ciano (B-R>40, G-R>25, B>120) na caixa central + LaMa.
- Mesma técnica tira objetos pedidos pelo Cristiano (ex.: cadeira azul e caixote do 102362): máscara retangular no objeto + LaMa no recorte. Só objetos soltos (cadeira, balde, caixote); nunca alterar o imóvel.
- Foto com proporção diferente das outras (ex.: 1280x720) fica de fora do script: limpar à parte.

- 14/12: `video_efeitos.py` ganhou `"mov": "caminhar"` (avanca com balanco do passo, como se a pessoa andasse dentro da casa), `"trans": "piscar"` (piscar de olho estilo TV: palpebras fecham e abrem na cena nova) e `"segue_faixa"` (faixa dourada 'TODO DIA UM IMOVEL NOVO AQUI / Segue ...' numa cena do meio; Cristiano 14/12: pouca gente seguindo). Usar a faixa + linha 🔔 na legenda em todo post de imovel. `imoveis.py` agora baixa a galeria inteira (antes so 9 fotos).

## ESTILO DE VÍDEO (Cristiano 14/12/2026, depois de reprovar a 1ª versão de 15/12)
- Imagens FIRMES: nada de imagem 'dançando' (sem balanço, giro/inclina, bumerangue, vai e vem, speed ramp, pan rápido de um lado pro outro).
- FOTO INTEIRA SEMPRE (Cristiano 14/12, 2ª correção): percorrer a foto de ponta a ponta (`"mov": "pan"`, sempre na mesma direção, suave); NUNCA recortar só uma parte (o `fixo` com foco foi REPROVADO: 'o cliente quer ver a casa toda, não só a TV ou a bancada'). De vez em quando um zoomzinho para frente sem perder a foto inteira (`"mov": "mergulho"`, que também percorre a foto toda).
- Troca de imagem rápida, 'num piscar de olhos' = CORTE SECO na batida (`"trans": "corte"`), alternando com a imagem nova ENTRANDO PELA ESQUERDA e depois PELA DIREITA (`entra_esq` / `entra_dir`). NUNCA a transição de pálpebra (`piscar`).
- Ir variando um pouco esses mesmos modelos entre os vídeos (ordem dos lados, ponto do zoom, ritmo), sem sair do estilo.
- Referências que ele mandou (Instagram, não abrem daqui): DgeDpjZMtQS e DgYwB9sBkkM.
- 14/12 (APROVADO, ref. reel delane.architecture que o Cristiano gravou): CORTE SECO entre cenas + câmera 'girando' pela foto inteira em velocidade constante (`"mov": "rodar"`), ALTERNANDO o lado a cada cena (`rev` true/false), devagar (cenas ~2,8-3 s; menos cenas para caber em 25 s). Estilo diferente por rede: IG = só gira (`zoom` 0); FB = alterna giro simples e giro avançando (`zoom` 0,10/0); TT = gira sempre avançando (`zoom` 0,08). Sempre mandar 1 vídeo de TESTE antes de fazer todos quando mudar o estilo.
- 14/12 (Cristiano): 1 transição com ZOOM no meio do vídeo (`"trans": "zoom"`, só uma), sempre mostrando a casa toda. Nunca terminar numa foto fraca (corredor/beco/quintal vazio): a última cena antes do preço é a foto que mais chama atenção (varanda, piscina, vista); se a fraca for importante, deixa ela e entra a bonita rapidinho (~1,5 s) no final.
- 15/12: o site mudou o layout da listagem; `imoveis.py` corrigido (listar voltou a trazer os ~94 imoveis a venda e `baixar` agora pega so as fotos do proprio imovel). Com `serie`, a logo da tela final desce e fica menor para nao encostar na faixa.
- 16/12: `melhorar_foto.py entrada.jpg saida.jpg` clareia foto contra o sol (sombras, ceu, cor e nitidez; nao altera o imovel). `video_efeitos.py`: `gancho_y` e, por foto, `texto_y`/`texto_tam`/`sub_tam`. CAPA (Cristiano 16/12): mostrar a piscina E a casa juntas, com o texto sem tampar nenhuma das duas.
- 16/12 (Cristiano): o video com a MELHOR EDICAO / que mais chama atencao vai sempre para o INSTAGRAM (mais potencial de venda); os outros vao para Facebook e TikTok. Comparar as versoes antes de criar os posts (abertura forte nos 2 primeiros s e capa).
