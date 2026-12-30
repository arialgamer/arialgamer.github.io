# Ordem dos jogos no site inteiro: regra fixa do dono (30/12/2026).
#   Deicida primeiro; depois os jogos do mais novo para o mais antigo; Turma Arial por último; aplicativos no fim, como estavam.
# Ordem das redes sociais (dono, 30/12/2026): da mais importante para a menos importante, em REDES.
#   Palavras dele: "TikTok, Instagram, Facebook e depois o YouTube. O restante fica do jeito que está"; TikTok e Instagram são "as nossas duas
#   principais redes, a nível de seguidores, propaganda". O restante segue o número de usuários no Brasil no fim de 2026
#   (datareportal.com/reports/digital-2027-brazil): Pinterest 48,2 mi, X 18,6, Reddit 17,8; Bluesky e itch.io não aparecem lá e ficam no fim.
# Uso (na raiz do site), depois de qualquer mudança em lista de jogos e antes do commit:
#   python _paginas/confere_ordem.py            mostra o que está fora de ordem (sai com erro se achar)
#   python _paginas/confere_ordem.py --arruma   põe as listas na ordem
# Jogo novo: acrescentar logo depois do Deicida em ORDEM (e em APELIDO), pôr a página nas listas e no leque do topo, e rodar com --arruma.
import os, re, subprocess, sys
from html.parser import HTMLParser
sys.stdout.reconfigure(encoding='utf-8')
ORDEM = ['deicida', 'labirinto', 'estilo-moda-arial', 'golaco', 'volei-total', 'xodo', 'rota-estelar', 'gol-de-placa', 'esconde-esconde', 'gelada', 'turma']
APELIDO = {'estilo': 'estilo-moda-arial', 'volei': 'volei-total', 'rota': 'rota-estelar', 'gol': 'gol-de-placa', 'esconde': 'esconde-esconde'}
NOMES = {'deicida': 'Deicida', 'labirinto': 'Labirinto', 'estilo-moda-arial': 'Estilo e Moda', 'golaco': 'Golaço', 'volei-total': 'Vôlei Total', 'xodo': 'Xodó', 'rota-estelar': 'Rota Estelar',
         'gol-de-placa': 'Gol de Placa', 'esconde-esconde': 'Esconde-Esconde', 'gelada': 'Gelada', 'turma': 'Turma Arial'}
TODOS = ORDEM + ['acervo', 'financas']  # nas listas, os aplicativos ficam depois da Turma
IDI = ['', 'en/', 'es/', 'fr/', 'de/', 'it/', 'ja/', 'zh/']
VAZIAS = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
LINK = re.compile(r'^(?:https://arialgamer\.com\.br)?/(?:[a-z]{2}/)?(' + '|'.join(TODOS) + r')/')
NOMES_TODOS = {**NOMES, 'acervo': 'Acervo', 'financas': 'Finanças'}
ler = lambda p: open(p, encoding='utf-8', newline='').read()

def grava(p, t):  # grava ao lado e troca de uma vez: se o robô for parado no meio, nenhuma página fica pela metade
    with open(p + '.novo', 'w', encoding='utf-8', newline='') as f: f.write(t)
    os.replace(p + '.novo', p)

class No:
    txt = ''
    def __init__(s, tag, at, ini, pai): s.tag, s.at, s.ini, s.fim, s.pai, s.filhos, s.lk = tag, dict(at), ini, None, pai, [], None
    def links(s):  # jogos com link dentro do elemento (guardado, para não refazer a conta)
        if s.lk is None: m = LINK.match(s.at.get('href') or ''); s.lk = ({m.group(1)} if m else set()).union(*[f.links() for f in s.filhos])
        return s.lk
    def jogo(s):
        i = s.at.get('id') or ''; i = APELIDO.get(i) or i
        if i in TODOS: return i
        l = s.links()
        if not l and s.at.get('data-mascote-video'): l = {APELIDO.get(s.at['data-mascote-video']) or s.at['data-mascote-video']}
        if not l and (s.fim or s.ini) - s.ini < 9000: x = s.txt[s.ini:s.fim or s.ini]; l = {j for j, n in NOMES_TODOS.items() if n in x}  # sem link: vale o nome escrito
        return next(iter(l)) if len(l) == 1 and l <= set(TODOS) else None
class Arvore(HTMLParser):  # guarda onde cada elemento começa e termina no arquivo
    def __init__(s, t):
        super().__init__(convert_charrefs=False); s.t = No.txt = t; s.linhas = [0]
        for m in re.finditer('\n', t): s.linhas.append(m.end())
        s.raiz = s.at = No('raiz', [], 0, None); s.feed(t); s.close()
    def pos(s): l, c = s.getpos(); return s.linhas[l - 1] + c
    def handle_starttag(s, tag, at):
        n = No(tag, at, s.pos(), s.at); s.at.filhos.append(n)
        if tag in VAZIAS: n.fim = s.pos() + len(s.get_starttag_text())
        else: s.at = n
    def handle_startendtag(s, tag, at): n = No(tag, at, s.pos(), s.at); s.at.filhos.append(n); n.fim = s.pos() + len(s.get_starttag_text())
    def handle_endtag(s, tag):
        n = s.at
        while n.pai and n.tag != tag: n = n.pai
        if not n.pai: return
        n.fim = s.t.index('>', s.pos()) + 1; s.at = n.pai

REDES = [('TikTok', r'tiktok\.com/@'), ('Instagram', r'instagram\.com/arial'), ('Facebook', r'facebook\.com/profile'), ('YouTube', r'youtube\.com/@'), ('Pinterest', r'pinterest\.com/arial'),
         ('X', r'//x\.com/arial'), ('Reddit', r'reddit\.com/user/Arial'), ('Bluesky', r'bsky\.app/profile'), ('itch.io', r'arialgamer\.itch\.io')]
def rede(u): return next((i for i, (_, r) in enumerate(REDES) if re.search(r, u or '')), None)
def listas_redes(n):  # links de redes lado a lado (topo, "Siga", rodapé, Mascote, imprensa)
    g = [(x, rede(x.at.get('href'))) for x in n.filhos if x.fim]; g = [(x, r) for x, r in g if r is not None]
    if len(g) >= 2: yield n, g
    for x in n.filhos:
        if x.filhos: yield from listas_redes(x)
NOME_REDE = re.compile('|'.join(n for n, _ in REDES if n not in ('X', 'itch.io')))
def frase_redes(t):  # "no YouTube, no TikTok e no Instagram": os nomes trocam de lugar, o resto da frase fica
    r = []; grupos = []
    for m in NOME_REDE.finditer(t):
        if grupos and m.start() - grupos[-1][-1].end() <= 24 and not re.search(r'[<>\n/:@·]', t[grupos[-1][-1].end():m.start()]): grupos[-1].append(m)
        else: grupos.append([m])
    for g in grupos:
        nomes = [m.group(0) for m in g]; certo = sorted(nomes, key=[n for n, _ in REDES].index)
        if len(set(nomes)) >= 2 and nomes != certo: r += [(m.start(), m.end(), c) for m, c in zip(g, certo)]
    return r
def trata_redes(p, arruma):
    t = ler(p); fora = []; trocas = []
    if p.endswith('.html'):
        for n, g in listas_redes(Arvore(t).raiz):
            certo = sorted(g, key=lambda x: x[1])
            if [r for _, r in g] != [r for _, r in certo]:
                fora.append(f'{p}: <{n.tag} class="{n.at.get("class", "")}"> {" ".join(REDES[r][0] for _, r in g)}'); trocas += [(a[0].ini, a[0].fim, t[b[0].ini:b[0].fim]) for a, b in zip(g, certo) if a[0] is not b[0]]
        for m in re.finditer(r'"sameAs": \[(.*?)\]', t, re.S):  # dados que o Google lê
            u = [(x.start(1) + m.start(1), x.end(1) + m.start(1), x.group(1)) for x in re.finditer(r'"([^"]+)"', m.group(1)) if rede(x.group(1)) is not None]; certo = sorted(u, key=lambda x: rede(x[2]))
            if u != certo: fora.append(f'{p}: sameAs'); trocas += [(a[0], a[1], b[2]) for a, b in zip(u, certo) if a != b]
    f = frase_redes(t)
    if f: fora.append(f'{p}: frase com redes ("{t[max(0, f[0][0] - 20):f[-1][1]]}")'); trocas += f
    if arruma and trocas:
        usados = sorted(trocas); assert all(a[1] <= b[0] for a, b in zip(usados, usados[1:])), p
        for i, f, novo in reversed(usados): t = t[:i] + novo + t[f:]
        if p.startswith('es/'): t = t.replace(' y Instagram', ' e Instagram').replace(' e YouTube', ' y YouTube')
        grava(p, t)
    return fora

def listas(n):
    f = [(x, x.jogo()) for x in n.filhos if x.fim] if len(n.filhos) >= 3 else []; g = [(x, j) for x, j in f if j]; nomes = [j for _, j in g]
    if n.at.get('class') != 'fan' and len(set(nomes) & set(ORDEM)) >= 3: yield n, g
    for x in n.filhos:
        if x.filhos: yield from listas(x)

class Linha:  # item de lista em texto (llms.txt)
    def __init__(s, i, f): s.ini, s.fim = i, f
def listas_txt(t):
    g = [(Linha(m.start(), m.end()), LINK.match(m.group(1))) for m in re.finditer(r'(?m)^- \[[^\]]*\]\(([^)]*)\)[^\r\n]*', t)]
    g = [(l, m.group(1)) for l, m in g if m and m.group(1) in ORDEM and m.group(1) != 'turma']
    if g: yield No('llms', [], 0, None), g

def trata(p, arruma):
    t = ler(p); fora = []; trocas = []
    for n, g in listas_txt(t) if p.endswith('.txt') else listas(Arvore(t).raiz):
        certo = sorted(g, key=lambda x: TODOS.index(x[1]))
        if certo == g: continue
        fora.append(f'{p}: <{n.tag} class="{n.at.get("class", "")}" id="{n.at.get("id", "")}"> {" ".join(j.split("-")[0] for _, j in g)}')
        trocas += [(a[0].ini, a[0].fim, t[b[0].ini:b[0].fim]) for a, b in zip(g, certo) if a[0] is not b[0]]
    if arruma and trocas:
        usados = sorted(trocas); assert all(a[1] <= b[0] for a, b in zip(usados, usados[1:])), f'{p}: lista dentro de lista, rodar de novo depois de arrumar uma'
        for i, f, novo in reversed(usados): t = t[:i] + novo + t[f:]
        grava(p, t)
    return fora

ARTIGO = r'(?<!\w)(?:(?:do|da|dos|das|o|a|os|as|del|de|el|la|du|le|dem|der|die|das|il|the)\s+|l’|d’)?'
COLADO = re.compile(r'\s?\([^)]*\)|（[^）]*）|\s?[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]+')
def frase(peca):  # devolve a frase com os jogos na ordem, ou None quando não dá para trocar com segurança (aí é à mão)
    ach = sorted((m.start(), m.end(), j) for j, n in NOMES.items() for m in re.finditer(ARTIGO + re.escape(n) + (r'(?: Arial)?' if j == 'estilo-moda-arial' else r'(?: Total)?' if j == 'golaco' else ''), peca))
    if len(ach) < 4 or len({j for *_, j in ach}) != len(ach): return None
    itens = []
    for i, f, j in ach: m = COLADO.match(peca, f); itens.append((i, m.end() if m else f, j))
    if any(b[0] - a[1] > 24 for a, b in zip(itens, itens[1:]) if b[2] != 'turma'): return None
    if itens[-1][2] != 'turma' and any(j == 'turma' for *_, j in itens): itens = itens if itens[-1][0] - itens[0][1] < 400 and not re.search(r'[.!?。]', peca[itens[0][1]:itens[-1][0]]) else None
    if not itens: return None
    novos = [peca[i:f] for i, f, _ in sorted(itens, key=lambda x: ORDEM.index(x[2]))]; r, k = '', 0
    for (i, f, _), n in zip(itens, novos): r += peca[k:i] + n; k = f
    return r + peca[k:]
def textos(p, arruma):
    t = ler(p); r = []; out = []
    for peca in re.split(r'([\n<>])', t):
        a = sorted((peca.find(n), j) for j, n in NOMES.items() if n in peca); novo = peca
        if len(a) >= 4 and [j for _, j in a] != sorted((j for _, j in a), key=ORDEM.index):
            novo = frase(peca); r.append(('  troco ' if novo else '  À MÃO ') + f'{p}: "{(novo or peca).strip()[:400]}"'); novo = novo or peca
        out.append(novo)
    if arruma and ''.join(out) != t: grava(p, ''.join(out))
    return r

if __name__ == '__main__':
    arruma = '--arruma' in sys.argv
    arqs = [f for f in subprocess.run(['git', 'ls-files'], capture_output=True, text=True, encoding='utf-8').stdout.split('\n') if f and not f.startswith(('_paginas', 'divulgacao', 'play-dev-page'))]
    paginas = [f for f in arqs if f.endswith('.html') or f == 'llms.txt']; fora = [x for p in paginas for x in trata(p, arruma)]
    print(f'{len(paginas)} páginas; listas fora da ordem: {len(fora)}{" (arrumadas)" if arruma and fora else ""}'); [print('  ' + x) for x in fora[:60]]
    falta = []
    for i in IDI:  # o leque do topo tem de ter todos os jogos
        s = ler(i + 'index.html'); a = s.index('<div class="fan"'); b = s.index('</section>', a); leque = s[a:b]
        falta += [f'{i}index.html: falta {NOMES[j]} no leque' for j in ORDEM if f'aria-label="{NOMES[j]}' not in leque]
        n = re.search(r'<div class="nums"><div class="num"><strong>(\d+)</strong>', s)  # "Quem faz": o número de jogos tem de ser o da lista
        if not n or int(n.group(1)) != len(ORDEM): falta.append(f'{i}index.html: "Quem faz" diz {n and n.group(1)} jogos, e são {len(ORDEM)}')
    for i in IDI:  # Imprensa: a caixa "Jogos" começa pelo número de jogos
        p = 'imprensa/index.html' if not i else 'press/index.html' if i == 'en/' else i + 'press/index.html'
        if f'<dd>{len(ORDEM)}' not in ler(p): falta.append(f'{p}: a caixa "Jogos" não diz {len(ORDEM)}')
    print(f'leque do topo: {"todos os jogos, nos 8 idiomas" if not falta else "faltam jogos"}'); [print('  ' + x) for x in falta]
    av = [x for p in arqs if p.endswith(('.html', '.txt', '.js', '.json')) and p != 'mascote.js' for x in textos(p, arruma)]
    print(f'frases com vários jogos em outra ordem: {len(av)}{" (arrumadas as que dava)" if arruma and av else ""}'); [print(x) for x in av]
    rd = [x for p in arqs if p.endswith('.html') or p == 'llms.txt' for x in trata_redes(p, arruma)]
    print(f'redes sociais fora da ordem: {len(rd)}{" (arrumadas)" if arruma and rd else ""}'); [print('  ' + x) for x in rd[:40]]
    sys.exit(1 if ((fora or av or rd) and not arruma) or falta else 0)
