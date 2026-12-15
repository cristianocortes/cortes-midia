"""Lista e baixa imoveis A VENDA do site imobiliariacortes.com.br
Uso:
  python3 imoveis.py listar > lista.json          # todos os imoveis a venda (codigo, url, titulo, preco, bairro)
  python3 imoveis.py baixar URL_OU_CODIGO pasta    # baixa todas as fotos em resolucao maxima + info.json
"""
import sys, re, json, html, os, subprocess, urllib.parse
BASE='https://www.imobiliariacortes.com.br'
def get(url):
    return subprocess.run(['curl','-sL','--max-time','60',url],capture_output=True).stdout.decode('utf-8','ignore')
def listar():
    vistos={}; pag=1
    while pag<40:
        url=BASE+'/imoveis-a-venda-para-comprar'+('' if pag==1 else f'?pagina={pag}')
        t=get(url)
        # 15/12: o site mudou o layout (links absolutos, sem ?compra); a listagem ja e so de VENDA
        links=[(h+'?compra',c) for h,c in re.findall(r'href="(?:https://www\.imobiliariacortes\.com\.br)?(/imovel/[^"?]+?/(\d+))(?:\?compra)?"',t)]
        novos=[l for l in links if l[1] not in vistos]
        if not novos: break
        for href,cod in novos:
            vistos[cod]={'codigo':cod,'url':BASE+href}
        pag+=1
    return list(vistos.values())
def texto(t):
    d=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S); d=re.sub('<[^>]+>','\n',d); d=html.unescape(d)
    return '\n'.join(l.strip() for l in d.split('\n') if l.strip())
def baixar(alvo,pasta):
    if alvo.isdigit():
        lst=listar(); alvo=[x['url'] for x in lst if x['codigo']==alvo][0]
    os.makedirs(pasta+'/orig',exist_ok=True)
    t=get(alvo).replace('\\/','/')  # galeria completa vem em JSON com barras escapadas (14/12: so pegava 9 fotos)
    if '?compra' not in alvo: raise SystemExit('So imoveis A VENDA (?compra)')
    fotos=[]; 
    for p in re.findall(r'(picture/image/\d+/[A-Za-z0-9_-]+\.(?:jpg|jpeg|png|webp))',t):
        if p not in fotos: fotos.append(p)
    _c=re.search(r'/(\d+)\?compra',alvo)
    if _c:   # 15/12: so as fotos DESTE imovel (a pagina traz tambem as dos imoveis sugeridos)
        so=[p for p in fotos if f'/image/{_c.group(1)}/' in p]; fotos=so or fotos
    for i,p in enumerate(fotos):
        dst=f'{pasta}/orig/{i+1:02d}.jpg'
        if not os.path.exists(dst):
            subprocess.run(['curl','-sL','--max-time','120','-o',dst,'https://cdn.vivalisto.com.br/uploads/'+p])
            if not p.endswith(('.jpg','.jpeg')):  # webp/png -> jpg de verdade
                try:
                    from PIL import Image
                    Image.open(dst).convert('RGB').save(dst,quality=95)
                except Exception as e: print('falha convertendo',dst,e)
    tx=texto(t)
    preco=re.findall(r'R\$ ?[\d\.]+(?:,\d{2})?',tx)
    i=tx.find('Código do Imóvel'); j=tx.find('Anterior\nPróximo\nAnterior\nPróximo')
    desc=tx[j:i+40] if j>=0 and i>j else tx[max(0,i-4000):i+40]
    k=tx.find('← Voltar para a lista'); k2=tx.find('Você também irá gostar')
    if k>=0: desc=tx[k:k2 if k2>k else k+7000]; preco=re.findall(r'R\$ ?[\d\.]+(?:,\d{2})?',desc)   # layout novo 15/12
    cod=re.search(r'/(\d+)\?compra',alvo).group(1)
    mp=re.search(r'itemprop="price" content="(\d+)"',t)
    info={'codigo':cod,'url':alvo,'preco_meta':int(mp.group(1)) if mp else None,'precos_encontrados':list(dict.fromkeys(preco)),'descricao':desc,'n_fotos':len(fotos)}
    json.dump(info,open(pasta+'/info.json','w'),ensure_ascii=False,indent=1)
    print(json.dumps({k:v for k,v in info.items() if k!='descricao'},ensure_ascii=False))
if __name__=='__main__':
    if sys.argv[1]=='listar': print(json.dumps(listar(),ensure_ascii=False,indent=1))
    else: baixar(sys.argv[2],sys.argv[3])
