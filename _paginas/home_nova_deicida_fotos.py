# Antes de enxugar a home: as fotos do Deicida que só existiam na home (Morrígan e Júpiter) passam para /xx/deicida/,
# com o texto alternativo e a legenda de cada idioma.   python _paginas/home_nova_deicida_fotos.py
import os, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
FOTOS = ["deicida-foto-morrigan", "deicida-foto-jupiter"]
for lg in ["", "en/", "es/", "de/", "fr/", "it/", "ja/", "zh/"]:
    home = open(lg + "index.html", encoding="utf8", newline="").read()
    arq = lg + "deicida/index.html"
    s = open(arq, encoding="utf8", newline="").read()
    if FOTOS[0] in s: print("já tem", arq); continue
    figs = []
    for f in FOTOS:
        m = re.search(r'<figure class="reveal"><img src="/?media/%s\.jpg"[^>]*>.*?</figure>' % f, home, re.S)
        figs.append(m.group(0).replace('<figure class="reveal">', "<figure>").replace('src="media/', 'src="/media/'))
    i = s.index('<div class="wrap shots">'); j = s.index("</div>", i)
    k = s.rindex("\n", i, j) + 1          # início da linha do </div> que fecha as fotos
    nl = "\r\n" if s[k - 2] == "\r" else "\n"
    s = s[:k] + "".join("      " + f + nl for f in figs) + s[k:]
    open(arq, "w", encoding="utf8", newline="").write(s)
    print("ok", arq)
