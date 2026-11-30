# Home repaginada (opção A) — ver _paginas/specs/2026-11-29-home-repaginada-design.md
# Lê a home atual de cada idioma, extrai os dados de cada jogo e reescreve o miolo:
#   topo (texto + leque + mascote, sem chips e sem abas) → Deicida em destaque → cartões dos jogos → cartões dos apps
#   → Siga, Sobre (tabela de preços recolhida), Apoie, Comentários, rodapé. Menu do topo com "Jogos ▾".
#   python _paginas/home_nova.py            (todos os idiomas)
#   python _paginas/home_nova.py pt en      (só os idiomas pedidos)
import os, re, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mascote_textos import UI, HOME as MASC_HOME

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
TODOS = ["pt", "en", "es", "de", "fr", "it", "ja", "zh"]
SLUG = {"deicida": "deicida", "golaco": "golaco", "rota": "rota-estelar", "volei": "volei-total", "gol": "gol-de-placa", "xodo": "xodo",
        "esconde": "esconde-esconde", "gelada": "gelada", "turma": "turma", "acervo": "acervo"}
JOGOS = ["golaco", "rota", "volei", "gol", "xodo", "esconde", "gelada"]          # cartões, nesta ordem
APPS = ["turma", "acervo"]
NOME = {"deicida": "Deicida", "golaco": "Golaço Total", "rota": "Rota Estelar", "volei": "Vôlei Total", "gol": "Gol de Placa", "xodo": "Xodó",
        "esconde": "Esconde-Esconde", "gelada": "Gelada", "turma": "Turma Arial", "acervo": "Acervo"}
# imagem e vídeo curto do cartão (os mesmos do leque do topo)
MIDIA = {"golaco": ("golaco-topo-video", "topo/golaco-gols"), "rota": ("rota-nave", "topo/rota-nave"), "volei": ("volei-topo", "topo/volei-quadra-2"),
         "gol": ("gol-adulta", "topo/gol-adulta"), "xodo": ("xodo-topo", "topo/xodo-retro-2"), "esconde": ("esconde-lua", "topo/esconde-lua"),
         "gelada": ("gelada-saude", "topo/gelada-saude"), "turma": ("turma-topo", "topo/turma"), "acervo": ("fotos/acervo-colecao", "fotos/acervo-colecao")}
CLIPES_DESTAQUE = ["deicida-batalha", "deicida-sobek", "deicida-barca"]
MENU = {"pt": ("Sobre", "Apoie"), "en": ("About", "Support"), "es": ("Sobre nosotros", "Apoya"), "de": ("Über uns", "Unterstützen"),
        "fr": ("À propos", "Soutenir"), "it": ("Chi siamo", "Sostienici"), "ja": ("私たちについて", "応援する"), "zh": ("关于我们", "支持我们")}
MASC_MENU = {"pt": "🤖 Mascote", **{k: v["menu"] for k, v in MASC_HOME.items()}}

def ler(p): return open(p, encoding="utf8", newline="").read()
def gravar(p, s): open(p, "w", encoding="utf8", newline="").write(s)
def fim_do_bloco(s, i, tag):
    """índice logo depois do </tag> que fecha o elemento que abre em s[i]"""
    abre, fecha = re.compile(r"<%s[\s>]" % tag), "</%s>" % tag
    n, k = 0, i
    while True:
        a = abre.search(s, k); f = s.index(fecha, k)
        if a and a.start() < f: n += 1; k = a.end()
        else:
            n -= 1; k = f + len(fecha)
            if n == 0: return k
def tira(s, inicio):
    """remove o elemento que começa em `inicio` (com a quebra de linha e o recuo que o antecedem)"""
    i = s.index(inicio); tag = re.match(r"<(\w+)", inicio).group(1)
    j = fim_do_bloco(s, i, tag)
    i0 = s.rindex("\n", 0, i) + 1
    if s[i0:i].strip() == "": i = i0
    if s[j:j + 2] == "\r\n": j += 2
    elif s[j:j + 1] == "\n": j += 1
    return s[:i] + s[j:]
def secao(s, id_):
    m = re.search(r'<section class="[^"]*"[^>]* id="%s">' % id_, s)
    return m.start(), fim_do_bloco(s, m.start(), "section")
def texto(h): return html.unescape(re.sub(r"<[^>]+>", "", h)).strip()

def dados(s, lg):
    pre = "/" if lg == "pt" else f"/{lg}/"
    D = {}
    fatos = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(r'<a class="fact" href="#(\w+)"[^>]*>.*?<b>([^<]*)</b><span>([^<]*)</span></a>', s, re.S)}
    for id_ in JOGOS + ["acervo"]:
        a, b = secao(s, id_); sec = s[a:b]
        D[id_] = dict(
            tag=re.search(r'<p class="tag">(.*?)</p>', sec, re.S).group(1).strip(),
            preco=re.search(r'<span class="price">(.*?)</span>', sec, re.S).group(1).strip(),
            lojas=re.findall(r'<a class="store" href="(https?://[^"]+)"[^>]*><svg><use href="#i-(apple|play)"/>', sec))
    a, b = secao(s, "turma"); sec = s[a:b]
    D["turma"] = dict(tag=re.search(r'<p class="tv-lead">(.*?)</p>', sec, re.S).group(1).strip(),
                      preco="⭐ " + re.search(r'<p class="tv-note"><b>([^<]*)</b>', sec).group(1).strip(),
                      lojas=re.findall(r'<a class="store" href="(https?://[^"]+)"[^>]*><svg><use href="#i-(apple|play)"/>', sec))
    for id_ in D:
        D[id_]["fato"] = fatos.get(id_)
        D[id_]["link"] = pre + SLUG[id_] + "/"
    return D

def cartao(id_, d, lg, nl, ind):
    img, vid = MIDIA[id_]
    lojas = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{"App Store" if k == "apple" else "Google Play"}"><svg><use href="#i-{k}"/></svg></a>' for u, k in d["lojas"])
    fato = f'<p class="card-num"><b>{d["fato"][0]}</b>{d["fato"][1]}</p>' if d["fato"] else ""
    ver = UI[lg]["verSeta"]
    return (f'{ind}<article class="card {id_}" id="{id_}" data-video="/media/{vid}.mp4">{nl}'
            f'{ind}  <div class="card-img"><img src="/media/{img}.jpg" alt="" loading="lazy" width="540" height="1170"></div>{nl}'
            f'{ind}  <div class="card-body">{nl}'
            f'{ind}    <div class="card-head"><img src="/{id_}.png" alt="" width="58" height="58" loading="lazy"><h3><a href="{d["link"]}">{NOME[id_]}</a></h3></div>{nl}'
            f'{ind}    <p class="card-tag">{d["tag"]}</p>{nl}'
            + (f'{ind}    {fato}{nl}' if fato else "") +
            f'{ind}    <div class="card-pe"><span class="card-preco">{d["preco"]}</span><span class="lojas">{lojas}</span></div>{nl}'
            f'{ind}    <span class="ver" aria-hidden="true">{ver}</span>{nl}'
            f'{ind}  </div>{nl}'
            f'{ind}</article>{nl}')

def destaque(s, nl):
    a, b = secao(s, "deicida"); sec = s[a:b]
    sec = re.sub(r'<section class="game deicida wide"[^>]*>', '<section class="game deicida wide destaque" id="deicida">', sec, count=1)
    # até 4 pontos fortes (2 linhas de 2)
    m = re.search(r'(<ul class="feats">)(.*?)(\s*</ul>)', sec, re.S)
    lis = re.findall(r"\s*<li>.*?</li>", m.group(2), re.S)
    sec = sec[:m.start()] + m.group(1) + "".join(lis[:4]) + m.group(3) + sec[m.end():]
    sec = tira(sec, '<div class="soon">')
    sec = sec.replace('<p class="eyebrow">', '<p class="eyebrow selo">', 1)
    # player com 3 clipes, começando pela batalha
    clipes = {re.search(r'data-src="/?media/([\w-]+)"', c).group(1): c for c in re.findall(r'<button class="clip".*?</button>', sec, re.S)}
    novos = [re.sub(r'aria-pressed="\w+"', f'aria-pressed="{"true" if k == 0 else "false"}"', clipes[c]) for k, c in enumerate(CLIPES_DESTAQUE)]
    m = re.search(r'(<div class="clips"[^>]*>)(.*?)(\s*</div>)', sec, re.S)
    ind = re.search(r"\n([ \t]*)<button", m.group(2)).group(1)
    sec = sec[:m.start()] + m.group(1) + "".join(nl + ind + c for c in novos) + m.group(3) + sec[m.end():]
    pr = CLIPES_DESTAQUE[0]
    sec = re.sub(r'(<video[^>]*poster=")/?media/[\w-]+\.jpg("[^>]*><source src=")/?media/[\w-]+\.mp4', rf'\1/media/{pr}.jpg\2/media/{pr}.mp4', sec, count=1)
    # fotos e a faixa das mitologias ficam na página do jogo
    for bloco in ['<div class="wrap shots">', '<div class="wrap places mitos reveal">']:
        if bloco in sec: sec = tira(sec, bloco)
    sec = sec.replace('src="media/', 'src="/media/').replace('poster="media/', 'poster="/media/').replace('data-src="media/', 'data-src="/media/').replace('src="deicida.png"', 'src="/deicida.png"')
    return sec

def menu(s, lg, D, nl):
    i = s.index('<ul id="nav-menu">'); j = fim_do_bloco(s, i, "ul")
    antigo = s[i:j]
    jogos_txt = texto(re.search(r'<div class="divisao" id="jogos"[^>]*>.*?<h2>(.*?)</h2>', s, re.S).group(1))
    redes = re.search(r'<li><a href="#siga">.*?</li>', antigo).group(0)
    ind = "      "
    itens = ["deicida"] + JOGOS + APPS
    sub = "".join(f'{nl}{ind}    <li{" class=\"sep\"" if k == "turma" else ""}><a href="{D[k]["link"] if k in D else ("/" if lg == "pt" else f"/{lg}/") + SLUG[k] + "/"}"><img src="/{k}.png" alt="" width="30" height="30" loading="lazy">{NOME[k]}</a></li>' for k in itens)
    sobre, apoie = MENU[lg]
    novo = (f'<ul id="nav-menu">{nl}'
            f'{ind}<li class="drop"><button class="drop-btn" type="button" aria-expanded="false" aria-controls="menu-jogos">🎮 {jogos_txt}</button>{nl}'
            f'{ind}  <ul class="sub" id="menu-jogos">{sub}{nl}{ind}  </ul>{nl}{ind}</li>{nl}'
            f'{ind}<li><a href="{"/" if lg == "pt" else f"/{lg}/"}mascote/">{MASC_MENU[lg]}</a></li>{nl}'
            f'{ind}<li><a href="#sobre">{sobre}</a></li>{nl}'
            f'{ind}<li><a href="#apoie">{apoie}</a></li>{nl}'
            f'{ind}{redes}{nl}    </ul>')
    return s[:i] + novo + s[j:]

def json_ld(s):
    def limpa(m):
        try: dado = json.loads(m.group(2))
        except Exception: return m.group(0)
        if "@graph" not in dado: return m.group(0)
        dado["@graph"] = [x for x in dado["@graph"] if x.get("@type") != "VideoObject"]
        q = "\r\n" if "\r\n" in m.group(0) else "\n"
        return m.group(1) + q + json.dumps(dado, ensure_ascii=False, indent=1).replace("\n", q) + q + m.group(3)
    return re.sub(r'(<script type="application/ld\+json">)\s*(.*?)\s*(</script>)', limpa, s, count=1, flags=re.S)

def sobre(s):
    m = re.search(r'<h3>([^<]*)</h3>(\s*)(<table class="precos">.*?</table>)(\s*<p class="nota">.*?</p>)?', s, re.S)
    if not m: raise SystemExit("tabela de preços não achada")
    return s[:m.start()] + f'<details class="precos-box"><summary>{m.group(1)}</summary>{m.group(2)}{m.group(3)}{m.group(4) or ""}</details>' + s[m.end():]

def refazer(lg):
    arq = "index.html" if lg == "pt" else f"{lg}/index.html"
    s = ler(arq)
    if 'class="vitrine"' in s: print("já está nova:", arq); return
    nl = "\r\n" if s.count("\r\n") > s.count("\n") / 2 else "\n"
    D = dados(s, lg)
    s = menu(s, lg, D, nl)
    # topo: sem abas, sem chips; o mascote recebe o id "mascote"; "Conhecer os jogos" vai ao destaque
    s = tira(s, '<nav class="abas"')
    s = tira(s, '<div class="chipgroups">')
    s = s.replace('<div class="wrap" data-vista="jogos">', '<div class="wrap">', 1)
    s = s.replace('<div class="mascote-topo" data-mascote></div>', '<div class="mascote-topo" id="mascote" data-mascote></div>', 1)
    s = re.sub(r'(<a class="btn primary" href=")#jogos(")', r'\1#deicida\2', s, count=1)
    # miolo: do fim do topo até o início da seção "Siga"
    ini = fim_do_bloco(s, s.index('<section class="hero">'), "section")
    fim = s.rindex("\n", 0, s.index('<section class="social" id="siga">')) + 1
    miolo = s[ini:fim]
    divj = re.search(r'<div class="divisao" id="jogos"[^>]*><div class="wrap">(.*?)</div></div>', miolo, re.S).group(1)
    diva = re.search(r'<div class="divisao" id="apps"[^>]*><div class="wrap">(.*?)</div></div>', miolo, re.S).group(1)
    diva = re.sub(r'<p class="sub">.*?</p>', "", diva)
    dest = destaque(s, nl)
    ind = "        "
    novo = (nl + nl + "  <!-- ================= DESTAQUE: DEICIDA ================= -->" + nl + "  " + dest + nl + nl +
            "  <!-- ================= JOGOS E APPS (cartões; tudo de cada um fica na página dele) ================= -->" + nl +
            '  <section class="vitrine" id="jogos">' + nl + '    <div class="wrap">' + nl +
            f'      <div class="vitrine-head">{divj}</div>' + nl +
            '      <div class="cards">' + nl + "".join(cartao(k, D[k], lg, nl, ind) for k in JOGOS) + "      </div>" + nl +
            f'      <div class="vitrine-head apps" id="apps">{diva}</div>' + nl +
            '      <div class="cards apps">' + nl + "".join(cartao(k, D[k], lg, nl, ind) for k in APPS) + "      </div>" + nl +
            "    </div>" + nl + "  </section>" + nl + nl)
    s = s[:ini] + novo + s[fim:]
    s = sobre(s)
    s = json_ld(s)
    # script das abas Jogos | Aplicativos não é mais usado
    a = s.index("// Abas Jogos | Aplicativos"); b = s.index("abrirHash();", a) + len("abrirHash();")
    b = s.index("\n", b) + 1
    s = s[:a] + s[b:].lstrip("\r\n")
    # estilo e script da home nova
    s = s.replace('<link rel="stylesheet" href="/mascote.css">', '<link rel="stylesheet" href="/mascote.css">' + nl + '<link rel="stylesheet" href="/home.css">', 1) \
        if '<link rel="stylesheet" href="/mascote.css">' in s else \
        s.replace('<link rel="stylesheet" href="mascote.css">', '<link rel="stylesheet" href="/mascote.css">' + nl + '<link rel="stylesheet" href="/home.css">', 1)
    s = s.replace('<script src="/mascote.js" defer></script>', '<script src="/mascote.js" defer></script>' + nl + '<script src="/home.js" defer></script>', 1)
    s = re.sub(r'[^\n]*(\[data-vista="apps"\]|^\.vista-apps )[^\n]*\n', "", s, flags=re.M)   # regras de CSS das abas
    for resto in ['class="facts"', 'class="mascote-sec"', 'class="turma-vitrine"', 'class="divisao"', 'data-vista=', 'class="chipgroups"', 'vista-apps']:
        assert resto not in s, (lg, resto)
    gravar(arq, s)
    print("ok", arq, f"{len(s)//1024} KB")

for lg in (sys.argv[1:] or TODOS):
    refazer(lg)
