# Preços decididos pelo dono em 27/12/2026. Uso (na raiz do site): python _paginas/precos_271226.py <etapa> <AAAA-MM-DD>
#   quatro = Gelada, Esconde-Esconde, Xodó e Estilo a R$ 4,90 já (27/12, pedido do dono das 19h)
#   financas = já (27/12)   acervo = 29/12, quando a Apple passar a cobrar R$ 6,90   jogos = 08/01/2027, junto com as lojas
# Só troca texto: pode rodar de novo sem estragar nada, e para se sobrar preço antigo.
import re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
ETAPA, DIA = sys.argv[1], sys.argv[2]
assert ETAPA in ('financas', 'acervo', 'quatro', 'jogos') and re.fullmatch(r'\d{4}-\d\d-\d\d', DIA)
IDI = ['', 'en/', 'es/', 'fr/', 'de/', 'it/', 'ja/', 'zh/']
ler = lambda p: open(p, encoding='utf-8', newline='').read()
arquivos = [f for f in subprocess.run(['git', 'ls-files', '*.html', '*.txt'], capture_output=True, text=True).stdout.split('\n') if f and not f.startswith('_paginas')]
num = lambda v: re.compile(r'(?<![\d.,])' + v + r'(?![\d%])')
mudou = {}
def troca(p, pares):
    s = t = mudou.get(p) or ler(p)
    for a, b in pares: t = a.sub(b, t) if hasattr(a, 'sub') else t.replace(a, b)
    if t != s: mudou[p] = t
def sobrou(p, padrao): return [m.group(0) for m in padrao.finditer(mudou.get(p) or ler(p))]
if ETAPA in ('financas', 'acervo'):
    fim, velho, novo = {'financas': (', com 7 dias grátis para quem', 'R$ 12,90/mês ou R$ 99,90/ano', 'R$ 9,90/mês ou R$ 79,90/ano'),
                        'acervo': (', com 7 dias grátis no anual para quem', 'R$ 9,90/mês ou R$ 79,90/ano', 'R$ 6,90/mês ou R$ 49,90/ano')}[ETAPA]
    for p in arquivos: troca(p, [(velho + fim, novo + fim)])
    ruins = [p for p in arquivos if velho + fim in (mudou.get(p) or ler(p))]
elif ETAPA == 'quatro':
    dois = num(r'2([.,])90')
    for p in arquivos + ['sitemap.xml']: troca(p, [(dois, r'4\g<1>90')])
    ruins = [p for p in arquivos + ['sitemap.xml'] if sobrou(p, dois)]
else:
    ANTIGO = {'gelada': '2', 'esconde-esconde': '2', 'xodo': '2', 'estilo-moda-arial': '2', 'gol-de-placa': '3'}
    for i in IDI:
        for j, r in ANTIGO.items(): troca(f'{i}{j}/index.html', [(num(r + r'([.,])90'), r'4\g<1>90')])
        troca(f'{i}index.html', [(num(r'[23]([.,])90'), r'4\g<1>90')])
    dolar = re.compile(r'(US\$(?:&nbsp;|\s| )?)9([.,]99)(?!\d)|(?<![\d.,])9([.,]99)(?=(?:&nbsp;|\s| | )?(?:(?:US)?\$|美元))')
    f = lambda m: (m.group(1) + '7' + m.group(2)) if m.group(1) else '7' + m.group(3)
    for p in arquivos:
        s = ler(p)
        if 'Deicida' in s: troca(p, [(num(r'49([.,])99'), r'39\g<1>99')]); mudou_p = mudou.get(p) or s; n = dolar.sub(f, mudou_p); mudou.update({p: n} if n != mudou_p else {})
    troca('sitemap.xml', [(re.compile(r'(R\$(?:\s| )?)[23],90'), r'\g<1>4,90')])
    velhos = re.compile(r'(?<![\d.,])(?:[23][.,]90|49[.,]99|9[.,]99)(?![\d%])')
    ruins = [f'{p}: {sobrou(p, velhos)}' for p in arquivos + ['sitemap.xml'] if sobrou(p, velhos) and not p.startswith(('acervo/', 'financas/'))]
if ruins: print('PAREI, sobrou preço antigo:', *ruins, sep='\n  '); sys.exit(1)
mapa = ler('sitemap.xml') if 'sitemap.xml' not in mudou else mudou['sitemap.xml']; datas = 0
for p in list(mudou):
    if not p.endswith('index.html'): continue
    url = 'https://arialgamer.com.br/' + p[:-len('index.html')]
    mapa, k = re.subn(r'(<loc>' + re.escape(url) + r'</loc>(?:(?!</url>)[\s\S])*?<lastmod>)[^<]+', r'\g<1>' + DIA, mapa); datas += k
if mapa != ler('sitemap.xml'): mudou['sitemap.xml'] = mapa
for p, s in mudou.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
print(f'{ETAPA}: {len(mudou)} arquivos, {datas} datas no mapa do site'); print(' '.join(sorted(mudou)))
