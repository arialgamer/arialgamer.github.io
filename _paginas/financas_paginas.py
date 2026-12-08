# Gera a página do Finanças: Gastos por Voz nos 8 idiomas (/financas/, /en/financas/…) e o endereço curto /financas/baixar/
# (no Android abre o Google Play; no iPhone e no computador mostra a página com o QR code, porque a App Store ainda não liberou).
# Textos em financas_textos.py. Visual, ícones, cabeçalho, scripts e a lista "Também da Arial Gamer" vêm da página do Acervo
# do mesmo idioma, para as duas ficarem iguais. Rode de novo depois de mudar os textos ou a página do Acervo:
#   python _paginas/financas_paginas.py
# Quando a App Store aprovar: ponha o link em IOS e rode de novo (o botão "Em breve" vira link, o /financas/baixar/ passa a abrir a loja
# no iPhone e a página ganha o banner do Safari).
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from financas_textos import LANGS, T

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://arialgamer.com.br/"
PLAY = "https://play.google.com/store/apps/details?id=com.arial.financas"
IOS = None  # ex.: "https://apps.apple.com/app/id0000000000" quando a Apple aprovar
HL = {"pt": "", "en": "&hl=en", "es": "&hl=es", "de": "&hl=de", "fr": "&hl=fr", "it": "&hl=it", "ja": "&hl=ja", "zh": "&hl=zh-CN"}
VIDEOS = ["assistente", "inicio", "lancamento", "relatorios"]          # /media/fotos/financas-<nome>(-<idioma>).mp4 e .jpg
TELAS = ["assistente", "planejamento", "cartoes", "lancamentos"]       # /media/financas-shot-<nome>(-<idioma>).jpg
# Telas, vídeos e a imagem de destaque saem do próprio app, no idioma da página (o app tem os mesmos 8 idiomas do site):
# telas de store/capturas/iphone/<idioma>/ (600 × 1300), vídeos de store/videos-site.spec.ts e destaque de store/graficos/.
e = html.escape


def ler(p):
    return open(os.path.join(RAIZ, p), encoding="utf-8").read()


def pre(cod):
    return "" if cod == "pt" else cod + "/"


def url(cod):
    return f"{SITE}{pre(cod)}financas/"


def sfx(cod):
    """Fim do nome das telas, dos vídeos e da imagem de destaque do idioma ("" no português)."""
    return "" if cod == "pt" else "-" + cod


def priv(cod):
    """A política do Finanças tem uma parte para cada idioma (a do português é a primeira, sem âncora)."""
    return "/financas-privacidade/" + ("" if cod == "pt" else "#" + cod)


def um(rx, s, flags=re.S):
    m = re.search(rx, s, flags)
    if not m:
        raise SystemExit(f"não achei {rx!r} na página do Acervo: o modelo mudou, ajuste o gerador")
    return m


def modelo(cod):
    """Pedaços da página do Acervo (e do Golaço, para o resumo do Acervo) no idioma."""
    p = pre(cod)
    a = ler(f"{p}acervo/index.html")
    g = ler(f"{p}golaco/index.html")
    ld = json.loads(um(r'<script type="application/ld\+json">(.*?)</script>', a).group(1))
    hdr = um(r'<header class="nav" id="nav">.*?</header>', a).group(0)
    jogos = um(rf'<li><a href="/{re.escape(p)}#jogos">(.*?)</a></li>', hdr).group(1)
    idiomas = re.findall(r'<a href="/(?:(\w\w)/)?acervo/" hreflang="([^"]+)" lang="[^"]+"(?: aria-current="page")?>(.*?)</a>',
                         um(r'<nav aria-label="Idioma / Language">.*?</nav>', a).group(0))
    return {
        "lang": um(r'<html lang="([^"]+)"', a).group(1),
        "og": um(r'<meta property="og:locale" content="([^"]+)"', a).group(1),
        "css": um(r"<style>(.*?)</style>", a).group(1),
        "sprite": um(r'<svg width="0".*?</svg>', a).group(0),
        "org": next(x for x in ld["@graph"] if x["@type"] == "Organization"),
        "header": hdr,
        "jogos": jogos,
        "idiomas": [(c or "pt", hl, nome) for c, hl, nome in idiomas],
        # sem o próprio Finanças, que financas_site.py põe na lista do Acervo
        "outros": "\n".join(l for l in um(r'<div class="others">\n(.*?)\n      </div>', a).group(1).split("\n") if 'financas/"' not in l),
        "acervo": um(rf'<a href="/{re.escape(p)}acervo/"><img src="/acervo.png"[^>]*><span>.*?</span></a>', g).group(0),
        "scripts": um(r"<script>\ndocument\.body\.classList\.remove\('no-js'\);.*?(?=</body>)", a).group(0),
        "baixar_ios": um(r'<use href="#i-apple"/></svg><span><small>(.*?)</small>', a).group(1),
    }


M = {cod: modelo(cod) for cod in LANGS}

CSS_EXTRA = """
.financas { --c: #2DD4BF; --c-ink: #042F2E; --glow: rgba(45,212,191,.2); --gx: 28% }
.financas.solo .lead { color: var(--muted); font-size: 18px; max-width: 52ch; margin: 0 0 22px }
.financas.solo .more { margin-right: 18px }
.financas.solo .info h1 { font-size: clamp(38px, 4.8vw, 60px); line-height: 1.04 }
@media (max-width: 860px) { .financas.solo .head { align-items: flex-start } .financas.solo .head img { width: 64px; height: 64px } .financas.solo .info h1 { font-size: 34px } }
.financas.solo .info h1 .inteiro { white-space: nowrap }
"""


def nome_h1(cod):
    """No japonês e no chinês a linha quebra entre quaisquer letras ("声で家 / 計簿"): o nome depois do "：" fica inteiro."""
    nome = T[cod]["nome"]
    if cod in ("ja", "zh") and "：" in nome:
        antes, depois = nome.split("：", 1)
        return f'{e(antes)}：<span class="inteiro">{e(depois)}</span>'
    return e(nome)


def lojas(cod):
    t = T[cod]
    play = f'<a class="store" href="{e(PLAY + HL[cod])}" target="_blank" rel="noopener"><svg><use href="#i-play"/></svg><span><small>{e(t["play_small"])}</small><strong>Google Play</strong></span></a>'
    if IOS:
        ios = f'<a class="store" href="{e(IOS)}" target="_blank" rel="noopener"><svg><use href="#i-apple"/></svg><span><small>{M[cod]["baixar_ios"]}</small><strong>App Store</strong></span></a>'
    else:
        ios = f'<span class="store outline wait"><svg><use href="#i-apple"/></svg><span><small>{e(t["ios_small"])}</small><strong>App Store</strong></span></span>'
    return f"""<div class="stores">
          {play}
          {ios}
        </div>"""


def jsonld(cod):
    t = T[cod]; m = M[cod]
    app = {"@type": "MobileApplication", "@id": SITE + "financas/#app", "name": t["nome"], "description": t["desc"],
           "url": url(cod), "image": SITE + "financas.png", "applicationCategory": "FinanceApplication",
           "operatingSystem": "Android" + (", iOS" if IOS else ""), "installUrl": [PLAY] + ([IOS] if IOS else []),
           "inLanguage": [hl for _, hl, _ in m["idiomas"]], "author": {"@id": SITE + "#org"}, "publisher": {"@id": SITE + "#org"},
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL", "availability": "https://schema.org/InStock"},
           "sameAs": [PLAY] + ([IOS] if IOS else [])}
    migalhas = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Arial Gamer", "item": f"{SITE}{pre(cod)}"},
        {"@type": "ListItem", "position": 2, "name": "Finanças", "item": url(cod)}]}
    faq = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in t["faq"]]}
    return json.dumps({"@context": "https://schema.org", "@graph": [m["org"], app, migalhas, faq]}, ensure_ascii=False, indent=1)


def cabecalho(cod):
    m = M[cod]; p = pre(cod)
    menu = (f'<ul id="nav-menu">\n      <li><a href="/{p}financas/">Finanças</a></li>\n      <li><a href="/{p}acervo/">Acervo</a></li>\n'
            f'      <li><a href="/{p}#jogos">{m["jogos"]}</a></li>\n    </ul>')
    h = re.sub(r'<ul id="nav-menu">.*?</ul>', lambda _: menu, m["header"], flags=re.S)
    antes = h
    h = h.replace('<a class="pill" href="/acervo/baixar/"><img src="/acervo.png"', '<a class="pill" href="/financas/baixar/"><img src="/financas.png"')
    if h == antes:
        raise SystemExit("o botão Baixar do cabeçalho do Acervo mudou: ajuste o gerador")
    return h


def pagina(cod):
    t = T[cod]; m = M[cod]; p = pre(cod); s = sfx(cod)
    alternos = "".join(f'<link rel="alternate" hreflang="{hl}" href="{url(c)}">\n' for c, hl, _ in m["idiomas"])
    alternos += f'<link rel="alternate" hreflang="x-default" href="{url("pt")}">\n'
    banner = f'<meta name="apple-itunes-app" content="app-id={IOS.rsplit("id", 1)[1]}">\n' if IOS else ""
    chips = "".join(f'<span class="price{" free" if i else ""}">{e(c)}</span>' for i, c in enumerate(t["chips"]))
    clips = "\n".join(
        f'          <button class="clip" type="button" aria-pressed="{"true" if i == 0 else "false"}" data-src="/media/fotos/financas-{v}{s}">'
        f'<img src="/media/fotos/financas-{v}{s}.jpg" alt="" loading="lazy"><span class="bar"><span></span></span>{e(nome)}</button>'
        for i, (v, nome) in enumerate(zip(VIDEOS, t["clips"])))
    telas = "\n".join(
        f'      <figure class="reveal"><img src="/media/financas-shot-{tela}{s}.jpg" alt="{e(alt)}" loading="lazy"><figcaption>{e(leg)}</figcaption></figure>'
        for tela, (leg, alt) in zip(TELAS, t["shots"]))
    cards = "\n".join(f'        <article class="reveal"><div class="em">{em}</div><h3>{e(h)}</h3><p>{e(d)}</p></article>' for em, h, d in t["cards"])
    faq = "\n".join(f'        <details><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in t["faq"])
    idiomas = "\n".join(f'      <a href="/{pre(c)}financas/" hreflang="{hl}" lang="{hl}"{" aria-current=\"page\"" if c == cod else ""}>{nome}</a>'
                        for c, hl, nome in m["idiomas"])
    scripts = m["scripts"].replace("// Player do Acervo:", "// Player do Finanças:")
    titulo = t["title"]
    return f"""<!doctype html>
<html lang="{m["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(t["desc"])}">
<meta name="robots" content="index, follow, max-image-preview:large">
{banner}<link rel="canonical" href="{url(cod)}">
{alternos}<meta name="theme-color" content="#0d0a20">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Arial Gamer">
<meta property="og:locale" content="{m["og"]}">
<meta property="og:url" content="{url(cod)}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{SITE}media/financas-destaque{s}.jpg">
<meta property="og:image:width" content="1024">
<meta property="og:image:height" content="500">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{jsonld(cod)}
</script>
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/financas.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Figtree:wght@400;500;600;700&display=swap">
<style>{m["css"]}{CSS_EXTRA}</style>
</head>
<body class="no-js">
<!-- Página gerada por _paginas/financas_paginas.py. Não edite à mão. -->

{m["sprite"]}
{cabecalho(cod)}

<main id="topo">
  <nav class="crumbs" aria-label="Arial Gamer"><div class="wrap"><ol><li><a href="/{p}">Arial Gamer</a></li><li aria-current="page">Finanças</li></ol></div></nav>

  <section class="game financas solo" id="financas">
    <div class="wrap">
      <div class="info">
        <div class="head">
          <img src="/financas.png" alt="" width="84" height="84">
          <div><p class="eyebrow">{e(t["eyebrow"])}</p><h1>{nome_h1(cod)}</h1></div>
        </div>
        <p class="tag">{e(t["tag"])}</p>
        <p class="lead">{e(t["lead"])}</p>
        {chips}
        {lojas(cod)}
        <a class="more" href="{priv(cod)}">{e(t["priv"])} →</a>
      </div>
      <div class="player" data-player>
        <div class="phone"><div class="screen">
          <video muted playsinline preload="none" poster="/media/fotos/financas-{VIDEOS[0]}{s}.jpg"><source src="/media/fotos/financas-{VIDEOS[0]}{s}.mp4" type="video/mp4"></video>
        </div></div>
        <div class="clips" role="group" aria-label="{e(t["clips_aria"])}">
{clips}
        </div>
      </div>
    </div>
    <div class="wrap shots">
{telas}
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{e(t["faz_h2"])}</h2>
      <p class="sub">{e(t["faz_sub"])}</p>
      <div class="cards">
{cards}
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{e(t["planos_h2"])}</h2>
      <p class="sub">{e(t["planos_sub"])}</p>
      <div class="planos">
        <article><h3>{e(t["gratis_h3"])}</h3><p>{e(t["gratis_p"])}</p></article>
        <article class="pro"><h3>✨ Premium</h3><p>{e(t["premium_p"])}</p></article>
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{e(t["faq_h2"])}</h2>
      <div class="faq">
{faq}
      </div>
    </div>
  </section>

  <section class="block">
    <div class="wrap">
      <h2>{e(t["outros_h2"])}</h2>
      <p class="sub">{e(t["outros_sub"])}</p>
      <div class="others">
        {m["acervo"]}
{m["outros"]}
      </div>
    </div>
  </section>
</main>

<footer>
  <div class="wrap">
    <img class="sig" src="/assinatura.svg" alt="Arial">
    <nav aria-label="Finanças">
      <a href="/{p}financas/">Finanças</a>
      <a href="/financas/baixar/">{e(t["baixar_app"])}</a>
      <a href="{priv(cod)}">{e(t["priv"])}</a>
      <a href="/{p}acervo/">Acervo</a>
      <a href="/{p}#jogos">{m["jogos"]}</a>
    </nav>
    <nav aria-label="Idioma / Language">
{idiomas}
    </nav>
  </div>
</footer>

{scripts}</body>
</html>
"""


def baixar():
    t = T["pt"]
    ios_js = f"\n  if (/iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1)) location.replace('{IOS}');" if IOS else ""
    ios_html = (f'<a class="loja" href="{e(IOS)}">App Store</a>' if IOS else
                '<span class="breve">App Store: em breve · Coming soon</span>')
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Baixar o {e(t["nome"])}</title>
<meta name="description" content="Baixe o {e(t["nome"])} no Google Play.{"" if IOS else " Em breve na App Store."}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{url("pt")}">
<meta property="og:title" content="{e(t["nome"])}">
<meta property="og:description" content="{e(t["curto"])} Grátis para começar, sem anúncios.">
<meta property="og:image" content="{SITE}media/financas-destaque.jpg">
<link rel="icon" href="/favicon.png">
<script>
// Abre direto a loja do celular{"" if IOS else " (por enquanto só o Google Play: no iPhone a página avisa que a App Store vem em breve)"}; no computador, mostra os botões e o QR code.
(function () {{
  var ua = navigator.userAgent;{ios_js}
  if (/Android/.test(ua)) location.replace('{PLAY}');
}})();
</script>
<style>
:root {{ color-scheme: dark }}
body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; background: #042F2E; color: #F0FDFA; font: 17px/1.5 system-ui, -apple-system, 'Segoe UI', sans-serif; text-align: center; padding: 24px 16px; box-sizing: border-box }}
main {{ max-width: 420px }}
img.icone {{ width: 96px; height: 96px; border-radius: 22px }}
h1 {{ font-size: 26px; margin: 14px 0 4px }}
p {{ margin: 0 0 22px; color: #5EEAD4 }}
a.loja {{ display: block; margin: 10px 0; padding: 14px 18px; border-radius: 14px; background: #F0FDFA; color: #042F2E; font-weight: 700; text-decoration: none }}
.breve {{ display: block; margin: 10px 0; padding: 12px 18px; border-radius: 14px; border: 1.5px dashed rgba(240,253,250,.45); color: #CCFBF1; font-weight: 700 }}
img.qr {{ width: 180px; height: 180px; margin-top: 18px; border-radius: 12px; background: #fff; padding: 8px }}
small {{ display: block; color: #9aa5b1; margin-top: 6px }}
small a {{ color: #CCFBF1 }}
</style>
</head>
<body>
<main>
  <img class="icone" src="/financas.png" alt="">
  <h1>{e(t["nome"])}</h1>
  <p>{e(t["curto"])}</p>
  <a class="loja" href="{e(PLAY)}">Google Play</a>
  {ios_html}
  <img class="qr" src="/financas/baixar/qr.png" alt="QR code para baixar o Finanças">
  <small>Aponte a câmera do celular · Point your phone camera</small>
  <small><a href="/financas/">Conheça o Finanças →</a></small>
</main>
</body>
</html>
"""


def salvar(rel, conteudo):
    d = os.path.join(RAIZ, *rel.strip("/").split("/")); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8", newline="\n").write(conteudo)
    return rel


if __name__ == "__main__":
    feitas = [salvar(f"/{pre(cod)}financas/", pagina(cod)) for cod in LANGS]
    feitas.append(salvar("/financas/baixar/", baixar()))
    try:
        import qrcode
        qrcode.make(SITE + "financas/baixar/", border=2).save(os.path.join(RAIZ, "financas", "baixar", "qr.png"))
    except ImportError:
        print("aviso: sem a biblioteca qrcode, o qr.png não foi refeito (pip install qrcode)")
    print("\n".join(feitas))
