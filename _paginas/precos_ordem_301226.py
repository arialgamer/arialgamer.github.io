# Pedidos do dono em 30/12/2026. Uso (na raiz do site): python _paginas/precos_ordem_301226.py <AAAA-MM-DD> [--ver]
#   1. Deicida, jogo completo: R$ 14,90 (US$ 2,99 nos outros países), preço definitivo; sai a promoção de fim de ano dele (promo.js).
#   2. Jogos do mais novo para o mais antigo; Turma Arial sempre por último; aplicativos como estavam.
# Só troca texto e ordem: pode rodar de novo sem estragar nada, e para se sobrar preço antigo ou item perdido.
import re, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
DIA, VER = sys.argv[1], '--ver' in sys.argv
assert re.fullmatch(r'\d{4}-\d\d-\d\d', DIA)
# Estreia na primeira loja: Labirinto 28/12, Estilo 23/12, Golaço 28/11, Deicida 25/11, Vôlei e Xodó 20/11, Rota 15/11, Gol 22/10, Esconde 10/10, Gelada 09/10
ORDEM = ['labirinto', 'estilo-moda-arial', 'golaco', 'deicida', 'volei-total', 'xodo', 'rota-estelar', 'gol-de-placa', 'esconde-esconde', 'gelada', 'turma']
IDI = ['', 'en/', 'es/', 'fr/', 'de/', 'it/', 'ja/', 'zh/']
ler = lambda p: open(p, encoding='utf-8', newline='').read()
arquivos = [f for f in subprocess.run(['git', 'ls-files', '*.html', 'llms.txt'], capture_output=True, text=True).stdout.split('\n') if f and not f.startswith(('_paginas', 'divulgacao'))]
JOGO = r'href="(?:https://arialgamer\.com\.br)?/(?:[a-z]{2}/)?(' + '|'.join(ORDEM) + r')/"'

# ---------- preço ----------
VELHO = re.compile(r'(?<![\d.,])(?:49([.,])99|9([.,])99(?=(?:&nbsp;|\s)?(?:US\$|\$(?:&nbsp;|\s)?US|美元)))(?![\d%])|(?<=US\$)((?:&nbsp;|\s)?)9([.,])99(?![\d%])')
def preco(m):
    if m.group(1): return '14' + m.group(1) + '90'
    if m.group(2): return '2' + m.group(2) + '99'
    return m.group(3) + '2' + m.group(4) + '99'
SELO = {'': 'Jogo completo: R$&nbsp;14,90', 'en/': 'Full game: US$&nbsp;2.99', 'es/': 'Juego completo: US$&nbsp;2,99', 'fr/': 'Jeu complet&nbsp;: 2,99&nbsp;$&nbsp;US',
        'de/': 'Vollversion: 2,99&nbsp;US$', 'it/': 'Gioco completo: 2,99&nbsp;US$', 'ja/': '完全版：US$2.99', 'zh/': '完整版：2.99&nbsp;美元'}
def selo(p, s):
    i = next((x for x in IDI[1:] if p.startswith(x)), '')
    if p not in (i + 'index.html', i + 'deicida/index.html') or '🗝️ ' + SELO[i] in s: return s
    n, k = re.subn(r'(<span class="price">⚔️ [^<]+</span>)(?=<span class="price free">)', lambda m: m.group(1) + f'<span class="price">🗝️ {SELO[i]}</span>', s)
    assert k == 1, f'{p}: selo do Deicida em {k} lugares'
    return n

# ---------- ordem ----------
def reordena(bloco, item):
    ach = [m for m in re.finditer(item, bloco) if re.search(JOGO, m.group(0))]
    if len(ach) < 3: return bloco
    nome = lambda m: re.search(JOGO, m.group(0)).group(1)
    nomes = [nome(m) for m in ach]
    if len(set(nomes)) != len(nomes): raise SystemExit(f'PAREI: jogo repetido na lista {nomes}')
    novos = [m.group(0) for m in sorted(ach, key=lambda m: ORDEM.index(nome(m)))]
    out, pos = [], 0
    for m, n in zip(ach, novos): out += [bloco[pos:m.start()], n]; pos = m.end()
    return ''.join(out) + bloco[pos:]
LISTAS = [  # (abre, fecha, item)
    (r'<ul class="sub" id="menu-jogos">', '</ul>', r'<li(?: class="[^"]*")?><a [^>]*>(?:(?!</li>)[\s\S])*</li>'),
    (r'<div class="cards">', '<div class="vitrine-head apps"', r'<article class="card [^>]*>(?:(?!</article>)[\s\S])*</article>'),
    (r'<ul id="nav-menu">(?=\s*<li><a href="/)', '</ul>', r'<li(?: class="[^"]*")?><a [^>]*>(?:(?!</li>)[\s\S])*</li>'),  # menu das páginas de cada jogo
    (r'<div class="(?:mais|outros|more|others)[^"]*">', '</div>', r'<a [^>]*>(?:(?!</a>)[\s\S])*</a>'),
    (r'<div class="grid6">', '</div>', r'<a [^>]*>(?:(?!</a>)[\s\S])*</a>'),
    (r'<table class="precos">', '</table>', r'<tr><td><a [^>]*>(?:(?!</tr>)[\s\S])*</tr>'),
    (r'<nav aria-label="(?:Jogos e apps|Games and apps|Juegos y apps|Jeux et apps|Spiele und Apps|Giochi e app|ゲームとアプリ|游戏和应用)">', '</nav>', r'<a [^>]*>(?:(?!</a>)[\s\S])*</a>'),
]
def ordem(p, s):
    for abre, fecha, item in LISTAS:
        out, pos = [], 0
        for m in re.finditer(abre, s):
            fim = s.find(fecha, m.end())
            if fim < 0: continue
            out += [s[pos:m.end()], reordena(s[m.end():fim], item)]; pos = fim
        s = ''.join(out) + s[pos:]
    if p == '404.html': s = reordena(s, r'<a href="/[a-z-]+/"><img [^>]*>[^<]*</a>')
    if p == 'llms.txt': s = reordena(s.replace('](https://arialgamer.com.br/', '] href="https://arialgamer.com.br/').replace('/): ', '/"): '), r'- \[[^\n]*').replace('] href="https://arialgamer.com.br/', '](https://arialgamer.com.br/').replace('/"): ', '/): ')
    if re.fullmatch(r'(?:[a-z]{2}/press|press|imprensa)/index\.html', p):
        for m in list(re.finditer(r'<ul>(?:(?!</ul>)[\s\S])*</ul>', s)):
            if len(re.findall(JOGO, m.group(0))) >= 8: s = s.replace(m.group(0), reordena(m.group(0), r'<li>(?:(?!</li>)[\s\S])*</li>'))
    return s

mudou = {}
for p in arquivos:
    o = s = ler(p)
    if 'eicida' in s and not p.startswith(('acervo/', 'financas/')): s = VELHO.sub(preco, s)
    s = ordem(p, selo(p, s))
    assert sorted(re.findall(JOGO, s)) == sorted(re.findall(JOGO, o)), f'{p}: link perdido'
    if s != o: mudou[p] = s
ruins = [f'{p}: {VELHO.search(mudou.get(p) or ler(p)).group(0)}' for p in arquivos if 'eicida' in ler(p) and not p.startswith(('acervo/', 'financas/')) and VELHO.search(mudou.get(p) or ler(p))]
if ruins: print('PAREI, sobrou preço antigo:', *ruins, sep='\n  '); sys.exit(1)
mapa = ler('sitemap.xml'); datas = 0
for i in IDI:  # só as páginas em que o conteúdo mudou de verdade (início, Deicida e imprensa); nas outras mudou apenas a ordem do menu
    for q in ('', 'deicida/'):
        mapa, k = re.subn(r'(<loc>' + re.escape(f'https://arialgamer.com.br/{i}{q}') + r'</loc>(?:(?!</url>)[\s\S])*?<lastmod>)[^<]+', r'\g<1>' + DIA, mapa); datas += k
if mapa != ler('sitemap.xml'): mudou['sitemap.xml'] = mapa
if not VER:
    for p, s in mudou.items(): open(p, 'w', encoding='utf-8', newline='').write(s)
print(f'{"veria" if VER else "gravou"} {len(mudou)} arquivos, {datas} datas no mapa do site')
for p in ('index.html', 'deicida/index.html', 'turma/index.html', '404.html', 'imprensa/index.html', 'llms.txt'):
    s = mudou.get(p) or ler(p); print(p, '|', ' '.join(x[:5] for x in re.findall(JOGO if p != 'llms.txt' else r'br/en/([a-z-]+)/', s)))
