# Acervo, 28/11/2026: o plano grátis passa a ter também 1 identificação pelas fotos (além de 1 item e 1 avaliação completa).
# Mesmos lugares da avaliação completa (acervo_planos_281126.py), nos 8 idiomas.
import glob, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
TROCAS = {
 "pt": [("nuvem e 1 avaliação completa", "nuvem, 1 identificação pelas fotos e 1 avaliação completa")],
 "en": [("cloud and 1 full valuation", "cloud, 1 photo identification and 1 full valuation")],
 "es": [("nube y 1 valoración completa", "nube, 1 identificación por fotos y 1 valoración completa")],
 "de": [("Cloud und 1 vollständige Bewertung", "Cloud, 1 Erkennung per Foto und 1 vollständige Bewertung")],
 "fr": [("cloud et 1 estimation complète", "cloud, 1 identification par photo et 1 estimation complète")],
 "it": [("cloud e 1 valutazione completa", "cloud, 1 identificazione dalle foto e 1 valutazione completa")],
 "ja": [("クラウド、価値がわかる完全な評価 1 回", "クラウド、写真での識別 1 回、価値がわかる完全な評価 1 回"),
        ("クラウド、完全な評価 1 回", "クラウド、写真での識別 1 回、完全な評価 1 回")],
 "zh": [("云端和 1 次完整估值", "云端、1 次照片识别和 1 次完整估值")],
}
LANGS = ["en", "es", "de", "fr", "it", "ja", "zh"]
usadas = {l: [0] * len(t) for l, t in TROCAS.items()}; n = 0
for arq in sorted(set(glob.glob("index.html") + glob.glob("*/index.html") + glob.glob("*/*/index.html") + glob.glob("*/*/*/index.html"))):
    arq = arq.replace(os.sep, "/")
    if arq.startswith(("_paginas", "play-dev-page", "divulgacao")) or "privacidade" in arq: continue
    top = arq.split("/")[0]; l = top if top in LANGS else "pt"
    s = open(arq, encoding="utf8", newline=""), None
    s = s[0].read(); o = s
    for k, (a, b) in enumerate(TROCAS[l]):
        c = s.count(a)
        if c: s = s.replace(a, b); usadas[l][k] += c
    if s != o: open(arq, "w", encoding="utf8", newline="").write(s); n += 1
for l, us in usadas.items():
    for k, c in enumerate(us): print(l, k, c)
print(n, "páginas")

# destaque "Identificação pelas fotos": deixa de ser só Premium
import re
MARCA = {"pt": "(Premium; 1 vez no plano grátis)", "en": "(Premium; once on the free plan)", "es": "(Premium; 1 vez en el plan gratis)",
         "de": "(Premium; einmal im kostenlosen Tarif)", "fr": "(Premium ; une fois avec l’offre gratuite)", "it": "(Premium; una volta con il piano gratis)",
         "ja": "（Premium、無料プランでも 1 回）", "zh": "（Premium；免费版也可用 1 次）"}
PADROES = [re.compile(r'(<div class="em">✨</div><h3>[^<]*</h3><p>[^<]*?)\s?[(（]Premium[)）]'),
           re.compile(r'(<li><i>✨</i><span><b>(?:Identifica|Erkennung|写真|通过)[^<]*</b>[^<]*?)\s?[(（]Premium[)）]')]
m = 0
for arq in sorted(set(glob.glob("index.html") + glob.glob("*/index.html") + glob.glob("*/*/index.html") + glob.glob("*/*/*/index.html"))):
    arq = arq.replace(os.sep, "/")
    if arq.startswith(("_paginas", "play-dev-page", "divulgacao")) or "privacidade" in arq: continue
    top = arq.split("/")[0]; l = top if top in LANGS else "pt"
    s = open(arq, encoding="utf8", newline="").read(); o = s
    sep = "" if l in ("ja", "zh") else " "
    for p in PADROES: s = p.sub(lambda x: x.group(1).rstrip() + sep + MARCA[l], s)
    if s != o: open(arq, "w", encoding="utf8", newline="").write(s); m += 1
print(m, "páginas com o destaque ajustado")
