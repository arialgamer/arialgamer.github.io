# Mascote Arial nos 8 idiomas:
#  1) mascote.js fala o idioma da página (lang do <html>) e o "Ver o jogo" abre a página do jogo naquele idioma;
#  2) as homes en/es/de/fr/it/ja/zh ganham o robozinho no topo (ao lado do leque), a seção "O Mascote joga" e o item no menu;
#  3) /xx/mascote/ em cada idioma (a partir de /mascote/), com hreflang entre as 8 versões;
#  4) sitemap.        python _paginas/mascote_idiomas.py
import os, re, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mascote_textos import IDS, NOMES, GOSTO_IDS, FALAS, UI, HOME, PAGINA

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
LS = ["en", "es", "de", "fr", "it", "ja", "zh"]
LANG = {"pt": "pt-BR", "en": "en", "es": "es", "de": "de", "fr": "fr", "it": "it", "ja": "ja", "zh": "zh-Hans"}
SLUG = {"gol": "gol-de-placa", "golaco": "golaco", "volei": "volei-total", "deicida": "deicida", "rota": "rota-estelar",
        "xodo": "xodo", "esconde": "esconde-esconde", "turma": "turma", "acervo": "acervo"}
SITE = "https://arialgamer.com.br"

def ler(p): return open(p, encoding="utf8", newline="").read()
def gravar(p, s):
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
    open(p, "w", encoding="utf8", newline="").write(s)
def troca(s, a, b, n=1):
    assert s.count(a) == n, (a[:70], s.count(a))
    return s.replace(a, b)
def nl_em(s, i):
    j = s.index("\n", i)
    return "\r\n" if s[j - 1] == "\r" else "\n"

# ---------- 1) mascote.js ----------
js = ler("mascote.js")
if "const I18N" not in js:
    nl = "\r\n" if "\r\n" in js else "\n"
    i18n = {}
    for lg in ["pt"] + LS:
        f = FALAS[lg]
        i18n[lg] = {"ui": UI[lg],
                    "jogos": {k: {"nome": NOMES[k], "dica": f[k][0], "rec": f[k][1]} for k in IDS},
                    "gostos": [[f["gostos"][i], GOSTO_IDS[i]] for i in range(len(GOSTO_IDS))]}
    bloco = ("  // falas nos 8 idiomas (gerado por _paginas/mascote_idiomas.py a partir de _paginas/mascote_textos.py)" + nl +
             "  const I18N = {" + nl +
             ("," + nl).join(f"    {lg}: " + json.dumps(i18n[lg], ensure_ascii=False) for lg in i18n) + nl + "  };" + nl +
             "  const LG = (() => { const l = (document.documentElement.lang || 'pt').slice(0, 2).toLowerCase(); return I18N[l] ? l : 'pt'; })();" + nl +
             "  const T = I18N[LG];" + nl +
             "  const SLUG = " + json.dumps(SLUG) + ";" + nl +
             "  const link = (id) => (LG === 'pt' ? '/' : `/${LG}/`) + SLUG[id] + '/';" + nl + nl +
             "  const JOGOS = T.jogos;" + nl + "  const GOSTOS = T.gostos;" + nl)
    a = js.index("  const naHome")
    b = js.index("  ];", js.index("const GOSTOS")) + len("  ];") + len(nl)
    js = js[:a] + bloco + js[b:]
    js = troca(js, 'aria-label="Fechar o vídeo">', 'aria-label="\' + T.ui.fechar + \'">')
    js = troca(js, "const nome = id === 'apresenta' ? 'Prazer, Mascote Arial!' : `O Mascote joga ${JOGOS[id] ? JOGOS[id].nome : ''}`;",
               "const nome = id === 'apresenta' ? T.ui.apresenta : T.ui.joga.replace('{n}', JOGOS[id] ? JOGOS[id].nome : '');")
    js = troca(js, "a.textContent = 'Ver o jogo →';", "a.textContent = T.ui.verSeta;")
    js = troca(js, 'aria-label="Conversar com o Mascote Arial"', 'aria-label="${T.ui.conversar}"')
    js = troca(js, "ancora('Ver o jogo', link(id))", "ancora(T.ui.ver, link(id))", 2)
    js = troca(js, "'▶ Me ver jogando'", "T.ui.meVer", 2)
    js = troca(js, "'💬 Me indica um jogo'", "T.ui.indica", 2)
    js = troca(js, "diz('Bora! Que tipo de jogo você curte?');", "diz(T.ui.pergunta);")
    js = troca(js, "diz(`Então o seu é o <b>${j.nome}</b>! ${j.rec}`);", "diz(T.ui.seu.replace('{n}', j.nome).replace('{r}', j.rec));")
    js = troca(js, "botao('Outro',", "botao(T.ui.outro,")
    js = troca(js, "'↺ Recomeçar'", "T.ui.recomecar")
    js = troca(js, "diz(`Oi! Eu sou o <b>Mascote Arial</b> e jogo todos os jogos daqui. Quer uma dica?`);", "diz(T.ui.oi);")
    js = troca(js, "'▶ Me conhecer'", "T.ui.conhecer")
    js = troca(js, "// - #mascote-topo:", "// Fala o idioma da página; \"Ver o jogo\" abre a página do jogo naquele idioma." + nl + "// - #mascote-topo:")
    gravar("mascote.js", js)
    print("ok mascote.js")

# ---------- 2) homes nos outros idiomas ----------
def secao(lg, nl):
    h = HOME[lg]
    cards = [("apresenta", UI[lg]["apresenta"])] + [(k, NOMES[k]) for k in IDS]
    linhas = [f"  <!-- ================= MASCOTE ARIAL ================= -->",
              f'  <section class="mascote-sec" data-vista="jogos" id="mascote">',
              f'    <div class="wrap">',
              f'      <p class="eyebrow">{h["eyebrow"]}</p>',
              f'      <h2>{h["h2"]}</h2>',
              f'      <p class="sub">{h["sub"]}</p>',
              f'      <div class="masc-videos">']
    linhas += [f'        <button class="masc-card" type="button" data-mascote-video="{k}"><img src="/media/mascote/{"" if lg not in ("en", "es") else lg + "/"}{k}.jpg" alt="" loading="lazy" width="540" height="960"><span>{r}</span></button>' for k, r in cards]
    linhas += [f'      </div>', f'      <a class="btn ghost" href="/{lg}/mascote/">{h["btn"]}</a>', f'    </div>', f'  </section>', "", ""]
    return nl.join(linhas)

for lg in LS:
    arq = f"{lg}/index.html"
    s = ler(arq)
    if 'data-mascote' in s: print("já tem", arq); continue
    m = re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', s)
    s = s[:m.end()] + nl_em(s, m.end()) + '<link rel="stylesheet" href="/mascote.css">' + s[m.end():]
    i = s.index('<ul id="nav-menu">'); j = s.index('<li><a href="#turma">', i)
    s = s[:j] + f'<li><a href="#mascote">{HOME[lg]["menu"]}</a></li>' + nl_em(s, i) + "      " + s[j:]
    i = s.index('      <div class="fan"'); nl = nl_em(s, i)
    k = s.index("</section>", i); w = s.rindex("    </div>", i, k)
    s = s[:i] + '      <div class="lado">' + nl + '      <div class="mascote-topo" data-mascote></div>' + nl + s[i:w] + "      </div>" + nl + s[w:]
    i = s.index("  <!-- ================= TURMA ARIAL (vitrine)")
    s = s[:i] + secao(lg, nl_em(s, i)) + s[i:]
    s = troca(s, '<script src="/galeria.js" defer></script>', '<script src="/galeria.js" defer></script>' + nl_em(s, s.index('<script src="/galeria.js"')) + '<script src="/mascote.js" defer></script>')
    gravar(arq, s)
    print("ok", arq)

# ---------- 3) /xx/mascote/ ----------
pt = ler("mascote/index.html")
nl = "\r\n" if "\r\n" in pt else "\n"
alt = nl.join(f'<link rel="alternate" hreflang="{LANG[l]}" href="{SITE}{"/" if l == "pt" else f"/{l}/"}mascote/">' for l in ["pt"] + LS)
alt += nl + f'<link rel="alternate" hreflang="x-default" href="{SITE}/mascote/">'
if 'hreflang' not in pt:
    pt = troca(pt, f'<link rel="canonical" href="{SITE}/mascote/">', f'<link rel="canonical" href="{SITE}/mascote/">' + nl + alt)
    gravar("mascote/index.html", pt)
    print("ok mascote/index.html (hreflang)")

for lg in LS:
    p, u = PAGINA[lg], UI[lg]
    s = pt
    s = troca(s, '<html lang="pt-BR">', f'<html lang="{LANG[lg]}">')
    s = re.sub(r"<title>[^<]*</title>", f"<title>{p['title']}</title>", s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{p["desc"]}">', s, count=1)
    s = troca(s, f'<link rel="canonical" href="{SITE}/mascote/">', f'<link rel="canonical" href="{SITE}/{lg}/mascote/">')
    s = troca(s, f'<meta property="og:url" content="{SITE}/mascote/">', f'<meta property="og:url" content="{SITE}/{lg}/mascote/">')
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{p["ogt"]}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{p["ogd"]}">', s, count=1)
    s = troca(s, '<a class="brand" href="/">', f'<a class="brand" href="/{lg}/">')
    s = troca(s, '<a class="voltar" href="/">← Todos os jogos</a>', f'<a class="voltar" href="/{lg}/">{p["voltar"]}</a>')
    s = troca(s, '<p class="eyebrow">🤖 O robozinho da Arial Gamer</p>', f'<p class="eyebrow">{p["eyebrow"]}</p>')
    s = re.sub(r'<p class="lead">[^<]*</p>', f'<p class="lead">{p["lead"]}</p>', s, count=1)
    s = troca(s, "<li>🎮 Joga 9 jogos e apps</li>", f"<li>{p['f1']}</li>")
    s = troca(s, "<li>📺 Vídeos novos nas redes</li>", f"<li>{p['f2']}</li>")
    s = troca(s, "<li>💬 Indica um jogo para você</li>", f"<li>{p['f3']}</li>")
    s = troca(s, "<span>Prazer, Mascote Arial!</span>", f"<span>{u['apresenta']}</span>")
    s = troca(s, '<p class="eyebrow">Apresentação</p>', f'<p class="eyebrow">{p["ap_eyebrow"]}</p>')
    s = troca(s, "<h2>Prazer, Mascote Arial!</h2>", f"<h2>{u['apresenta']}</h2>")
    s = re.sub(r"<p>Em poucos segundos[^<]*</p>", f"<p>{p['ap_p1']}</p>", s, count=1)
    s = troca(s, "<p>Toque no vídeo para assistir com som.</p>", f"<p>{p['ap_p2']}</p>")
    s = troca(s, '<p class="eyebrow">📺 Vídeos curtos</p>', f'<p class="eyebrow">{p["v_eyebrow"]}</p>')
    s = troca(s, "<h2>O Mascote joga</h2>", f"<h2>{HOME[lg]['h2']}</h2>")
    s = re.sub(r'<p class="sub">Um vídeo para cada jogo[^<]*</p>', f'<p class="sub">{p["v_sub"]}</p>', s, count=1)
    s = troca(s, '<p class="eyebrow">Novos vídeos toda semana</p>', f'<p class="eyebrow">{p["s_eyebrow"]}</p>')
    s = troca(s, "<h2>Siga o Mascote nas redes</h2>", f"<h2>{p['s_h2']}</h2>")
    s = troca(s, '<a href="/">arialgamer.com.br</a> · Jogos para celular feitos no Brasil, sem anúncios', f'<a href="/{lg}/">arialgamer.com.br</a> · {p["rodape"]}')
    for resto in ["Prazer", "Toque", "Vídeos", "robozinho", "Todos os jogos", "Siga o", "Conheça"]:
        assert resto not in s, (lg, resto)
    gravar(f"{lg}/mascote/index.html", s)
    print("ok", f"{lg}/mascote/index.html")

# ---------- 4) sitemap ----------
sm = ler("sitemap.xml")
if "/en/mascote/" not in sm:
    nl = "\r\n" if "\r\n" in sm else "\n"
    i = sm.index(f"<loc>{SITE}/mascote/</loc>"); fim = sm.index("</url>", i) + len("</url>")
    novas = "".join(f"{nl}  <url><loc>{SITE}/{lg}/mascote/</loc><lastmod>2026-11-29</lastmod><priority>0.7</priority></url>" for lg in LS)
    sm = sm[:fim] + novas + sm[fim:]
    gravar("sitemap.xml", sm)
    print("ok sitemap.xml")
