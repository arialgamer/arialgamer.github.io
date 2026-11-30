# Páginas de download das figurinhas de WhatsApp do Mascote Arial, em português, inglês e espanhol
# (as figurinhas têm texto no idioma: cada idioma tem a sua pasta em media/mascote/figurinhas/).
# Lê lista.json de cada idioma e grava mascote/figurinhas/index.html, en/mascote/figurinhas/ e es/mascote/figurinhas/.
# Também põe a chamada "Figurinhas do Mascote" nas páginas /xx/mascote/ (a de /mascote/ já está no HTML):
# en e es levam às suas figurinhas; de, fr, it, ja e zh levam às figurinhas em inglês.
#   python _paginas/figurinhas.py
import json, os
from html import escape
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
SITE = "https://arialgamer.com.br"
LGS = ["pt", "en", "es"]
HREFLANG = {"pt": "pt-BR", "en": "en", "es": "es"}
TOPO = ["oi", "gol", "kkkk"]                       # as 3 grandes do topo
MINIS = ["oi", "gol", "kkkk", "bora-jogar"]        # as 4 da chamada em /xx/mascote/

TX = {
 "pt": dict(
  title="Figurinhas do Mascote Arial para WhatsApp | Arial Gamer",
  desc="{n} figurinhas grátis do Mascote Arial, o robozinho da Arial Gamer, para usar no WhatsApp. Baixe e veja como pôr no seu celular.",
  ogt="Figurinhas do Mascote Arial para WhatsApp",
  ogd="{n} figurinhas grátis do robozinho da Arial Gamer: Oi!, GOL!, GG, Bora jogar?, Kkkk e muito mais.",
  crumb="Figurinhas", eyebrow="💬 Para o WhatsApp", h1="Figurinhas do <span>Mascote Arial</span>",
  lead="{n} figurinhas grátis do robozinho da Arial Gamer para animar as suas conversas: Oi!, GOL!, GG, Bora jogar?, Kkkk e muito mais.",
  zip="⬇ Baixar todas (ZIP)", virgula=True, como_link="Como pôr no WhatsApp",
  g_eyebrow="🤖 {n} figurinhas", g_h2="Escolha as suas",
  g_sub="Toque numa figurinha para ver grande, ou em <b>Baixar</b> para salvar. Todas já vêm sem fundo, prontas para o WhatsApp.",
  baixar="⬇ Baixar", aria="Baixar a figurinha {nome}",
  p_eyebrow="Passo a passo", p_h2="Como pôr no seu WhatsApp",
  cel_h3="📱 No celular (Android ou iPhone)", cel=[
   "Toque na figurinha que você quer e depois em <b>Baixar</b>. No iPhone, toque e segure a figurinha grande e escolha <b>Salvar em Fotos</b>.",
   "No WhatsApp, abra uma conversa, toque no ícone de figurinhas e depois em <b>Criar</b>.",
   "Escolha a imagem que você salvou. Ela já vem sem fundo: é só enviar.",
   "Toque na figurinha que você enviou e escolha <b>Adicionar às favoritas</b>. Pronto: ela fica na estrela das suas figurinhas."],
  pc_h3="💻 No computador (WhatsApp Web ou o app)", pc=[
   "Baixe a figurinha ou o ZIP com todas.",
   "Na conversa, clique no ícone de emoji, vá em <b>Figurinhas</b> e clique em <b>Criar</b>.",
   "Escolha o arquivo e envie. Depois, no celular, toque nela e escolha <b>Adicionar às favoritas</b>."],
  dica="<b>Dica:</b> se a opção <b>Criar</b> não aparecer, atualize o WhatsApp. No iPhone, ela precisa do iOS 17 ou mais novo.",
  fecho="Grátis para usar nas suas conversas. Mande para os amigos! 🤖",
  share="📤 Mandar esta página", copiado="✔ Link copiado",
  share_title="Figurinhas do Mascote Arial", share_text="Figurinhas grátis do Mascote Arial para o WhatsApp 🤖",
  conheca="Conheça o Mascote Arial",
  dlg="Figurinha", fechar="Fechar", ant="Figurinha anterior", prox="Próxima figurinha",
  ver_btn="⬇ Baixar figurinha", ver_dica="No celular, também dá para tocar e segurar a imagem para salvar.",
  rodape="Jogos para celular feitos no Brasil, sem anúncios",
  ch_eyebrow="💬 Para o WhatsApp", ch_h2="Figurinhas do Mascote",
  ch_p="26 figurinhas grátis do robozinho para animar as suas conversas: Oi!, GOL!, GG, Bora jogar?, Kkkk e muito mais.",
  ch_btn="Ver as figurinhas →"),
 "en": dict(
  title="Mascote Arial Stickers for WhatsApp | Arial Gamer",
  desc="{n} free stickers of Mascote Arial, the Arial Gamer robot, for WhatsApp. Download them and see how to add them to your phone.",
  ogt="Mascote Arial Stickers for WhatsApp",
  ogd="{n} free stickers of the Arial Gamer robot: Hi!, GOAL!, GG, Wanna play?, LOL and more.",
  crumb="Stickers", eyebrow="💬 For WhatsApp", h1="Mascote Arial <span>Stickers</span>",
  lead="{n} free stickers of the Arial Gamer robot to liven up your chats: Hi!, GOAL!, GG, Wanna play?, LOL and more.",
  zip="⬇ Download all (ZIP)", virgula=False, como_link="How to add them to WhatsApp",
  g_eyebrow="🤖 {n} stickers", g_h2="Pick yours",
  g_sub="Tap a sticker to see it big, or tap <b>Download</b> to save it. They all have a transparent background, ready for WhatsApp.",
  baixar="⬇ Download", aria="Download the {nome} sticker",
  p_eyebrow="Step by step", p_h2="How to add them to your WhatsApp",
  cel_h3="📱 On your phone (Android or iPhone)", cel=[
   "Tap the sticker you want and then <b>Download</b>. On iPhone, tap and hold the big sticker and choose <b>Save to Photos</b>.",
   "In WhatsApp, open a chat, tap the sticker icon and then <b>Create</b>.",
   "Pick the image you saved. It already has a transparent background: just send it.",
   "Tap the sticker you sent and choose <b>Add to Favorites</b>. Done: it stays under the star in your stickers."],
  pc_h3="💻 On a computer (WhatsApp Web or the app)", pc=[
   "Download the sticker, or the ZIP with all of them.",
   "In the chat, click the emoji icon, go to <b>Stickers</b> and click <b>Create</b>.",
   "Pick the file and send it. Then, on your phone, tap it and choose <b>Add to Favorites</b>."],
  dica="<b>Tip:</b> if <b>Create</b> doesn't show up, update WhatsApp. On iPhone, it needs iOS 17 or later.",
  fecho="Free to use in your chats. Share them with your friends! 🤖",
  share="📤 Send this page", copiado="✔ Link copied",
  share_title="Mascote Arial Stickers", share_text="Free Mascote Arial stickers for WhatsApp 🤖",
  conheca="Meet Mascote Arial",
  dlg="Sticker", fechar="Close", ant="Previous sticker", prox="Next sticker",
  ver_btn="⬇ Download sticker", ver_dica="On a phone, you can also tap and hold the image to save it.",
  rodape="Mobile games made in Brazil, with no ads",
  ch_eyebrow="💬 For WhatsApp", ch_h2="Mascote Arial Stickers",
  ch_p="26 free stickers of the robot to liven up your chats: Hi!, GOAL!, GG, Wanna play?, LOL and more.",
  ch_btn="See the stickers →"),
 "es": dict(
  title="Stickers del Mascote Arial para WhatsApp | Arial Gamer",
  desc="{n} stickers gratis del Mascote Arial, el robotito de Arial Gamer, para usar en WhatsApp. Descárgalos y mira cómo ponerlos en tu celular.",
  ogt="Stickers del Mascote Arial para WhatsApp",
  ogd="{n} stickers gratis del robotito de Arial Gamer: ¡Hola!, ¡GOL!, GG, ¿Jugamos?, Jajaja y mucho más.",
  crumb="Stickers", eyebrow="💬 Para WhatsApp", h1="Stickers del <span>Mascote Arial</span>",
  lead="{n} stickers gratis del robotito de Arial Gamer para animar tus chats: ¡Hola!, ¡GOL!, GG, ¿Jugamos?, Jajaja y mucho más.",
  zip="⬇ Descargar todos (ZIP)", virgula=True, como_link="Cómo ponerlos en WhatsApp",
  g_eyebrow="🤖 {n} stickers", g_h2="Elige los tuyos",
  g_sub="Toca un sticker para verlo en grande, o toca <b>Descargar</b> para guardarlo. Todos vienen sin fondo, listos para WhatsApp.",
  baixar="⬇ Descargar", aria="Descargar el sticker {nome}",
  p_eyebrow="Paso a paso", p_h2="Cómo ponerlos en tu WhatsApp",
  cel_h3="📱 En el celular (Android o iPhone)", cel=[
   "Toca el sticker que quieras y luego <b>Descargar</b>. En iPhone, mantén presionado el sticker grande y elige <b>Guardar en Fotos</b>.",
   "En WhatsApp, abre un chat, toca el ícono de stickers y luego <b>Crear</b>.",
   "Elige la imagen que guardaste. Ya viene sin fondo: solo envíala.",
   "Toca el sticker que enviaste y elige <b>Añadir a Favoritos</b>. Listo: queda en la estrella de tus stickers."],
  pc_h3="💻 En la computadora (WhatsApp Web o la app)", pc=[
   "Descarga el sticker o el ZIP con todos.",
   "En el chat, haz clic en el ícono de emoji, ve a <b>Stickers</b> y haz clic en <b>Crear</b>.",
   "Elige el archivo y envíalo. Después, en el celular, tócalo y elige <b>Añadir a Favoritos</b>."],
  dica="<b>Consejo:</b> si la opción <b>Crear</b> no aparece, actualiza WhatsApp. En iPhone, necesita iOS 17 o posterior.",
  fecho="Gratis para usar en tus chats. ¡Compártelos con tus amigos! 🤖",
  share="📤 Enviar esta página", copiado="✔ Enlace copiado",
  share_title="Stickers del Mascote Arial", share_text="Stickers gratis del Mascote Arial para WhatsApp 🤖",
  conheca="Conoce al Mascote Arial",
  dlg="Sticker", fechar="Cerrar", ant="Sticker anterior", prox="Siguiente sticker",
  ver_btn="⬇ Descargar sticker", ver_dica="En el celular, también puedes mantener presionada la imagen para guardarla.",
  rodape="Juegos para celular hechos en Brasil, sin anuncios",
  ch_eyebrow="💬 Para WhatsApp", ch_h2="Stickers del Mascote",
  ch_p="26 stickers gratis del robotito para animar tus chats: ¡Hola!, ¡GOL!, GG, ¿Jugamos?, Jajaja y mucho más.",
  ch_btn="Ver los stickers →"),
}

def raiz(lg): return "/" if lg == "pt" else f"/{lg}/"          # /, /en/, /es/
def pasta(lg): return "media/mascote/figurinhas/" + ("" if lg == "pt" else f"{lg}/")
def url_fig(lg): return f"{SITE}{raiz(lg)}mascote/figurinhas/"

HREF_ALT = "\n".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{url_fig(l)}">' for l in LGS) + \
           f'\n<link rel="alternate" hreflang="x-default" href="{url_fig("pt")}">'

CSS = """:root {{ --bg: #0d0a20; --ink: #f6f2ff; --muted: #b8b0d6; --line: rgba(255,255,255,.1); --glass: rgba(255,255,255,.055); --gold: #ffd23f; --pink: #ff4fa3;
  --display: "Baloo 2", "Trebuchet MS", system-ui, sans-serif; --body: "Figtree", system-ui, -apple-system, "Segoe UI", sans-serif; color-scheme: dark }}
* {{ box-sizing: border-box }}
html {{ background: var(--bg) }}
body {{ margin: 0; color: var(--ink); font: 17px/1.55 var(--body); background: radial-gradient(1200px 700px at 50% -10%, #2b3a86 0%, #121640 45%, var(--bg) 80%) no-repeat; min-height: 100vh }}
h1, h2, h3 {{ font-family: var(--display); line-height: 1.05; margin: 0 }}
a {{ color: inherit }}
.wrap {{ width: min(1120px, 100% - 40px); margin: 0 auto }}
.nav {{ position: sticky; top: 0; z-index: 20; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); background: rgba(13,10,32,.62); border-bottom: 1px solid var(--line); padding-top: env(safe-area-inset-top, 0px) }}
.nav .wrap {{ display: flex; align-items: center; gap: 16px; min-height: 68px }}
.brand {{ display: flex; align-items: center; gap: 10px; font: 800 21px/1 var(--display); text-decoration: none }}
.brand img {{ width: 38px; height: 38px; border-radius: 10px }}
.nav .voltar {{ margin-left: auto; font-weight: 600; font-size: 15px; color: var(--muted); text-decoration: none }}
.nav .voltar:hover {{ color: var(--ink) }}
.eyebrow {{ font-weight: 700; font-size: 13px; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); margin: 0 0 10px }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 52px; padding: 0 22px; border-radius: 16px; font-weight: 700; text-decoration: none; background: var(--glass); border: 1px solid var(--line); color: var(--ink); font-size: 16px; cursor: pointer; transition: transform .2s }}
.btn:hover {{ transform: translateY(-2px) }}
.btn.forte {{ background: linear-gradient(90deg, #ffd23f, #ff8a1f); color: #1b1238; border: 0 }}
.btn small {{ font-weight: 600; opacity: .75 }}
/* topo */
.topo {{ display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; padding: 60px 0 30px }}
.topo h1 {{ font-size: clamp(44px, 6.4vw, 84px); font-weight: 800 }}
.topo h1 span {{ color: var(--gold) }}
.topo .lead {{ color: var(--muted); font-size: clamp(18px, 2vw, 21px); max-width: 38ch; margin: 18px 0 26px }}
.acoes {{ display: flex; flex-wrap: wrap; gap: 12px }}
.trio {{ display: flex; align-items: flex-start; justify-content: center; gap: 2% }}
.trio img {{ width: 32%; height: auto; filter: drop-shadow(0 18px 30px rgba(0,0,0,.45)) }}
.trio .t0 {{ margin-top: 9%; transform: rotate(-7deg) }}
.trio .t1 {{ width: 36% }}
.trio .t2 {{ margin-top: 9%; transform: rotate(7deg) }}
/* grade */
.grade-sec {{ padding: 40px 0 10px; text-align: center }}
.grade-sec h2, .como h2 {{ font-size: clamp(32px, 4.4vw, 52px); font-weight: 800; margin-bottom: 8px }}
.grade-sec .sub {{ color: var(--muted); margin: 0 auto 28px; max-width: 52ch }}
/* linhas incompletas ficam centralizadas (26 = 4 x 6 + 2) */
.grade {{ --n: 6; --g: 14px; list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; justify-content: center; gap: var(--g) }}
.fig {{ flex: 0 0 calc((100% - (var(--n) - 1) * var(--g)) / var(--n)); min-width: 0; display: flex; flex-direction: column; border-radius: 22px; background: var(--glass); border: 1px solid var(--line); overflow: hidden; transition: transform .2s, border-color .2s }}
.fig:hover, .fig:focus-within {{ transform: translateY(-3px); border-color: rgba(255,210,63,.55) }}
.fig-ver {{ display: block; padding: 14px 14px 4px; text-decoration: none }}
.fig-ver img {{ display: block; width: 100%; height: auto; aspect-ratio: 1; transition: transform .2s }}
.fig-ver:hover img {{ transform: scale(1.05) rotate(-2deg) }}
.fig-nome {{ display: block; margin-top: 4px; font: 700 16px/1.2 var(--display) }}
.fig-baixar {{ display: block; margin: 8px 10px 10px; padding: 8px 0; border-radius: 12px; background: rgba(255,210,63,.14); color: #ffd98a; font-weight: 700; font-size: 14.5px; text-decoration: none }}
.fig-baixar:hover {{ background: var(--gold); color: #1b1238 }}
.fig a:focus-visible, .btn:focus-visible {{ outline: 3px solid var(--gold); outline-offset: 3px }}
/* como usar */
.como {{ padding: 80px 0 20px; scroll-margin-top: 70px }}
.como > .eyebrow, .como > h2 {{ text-align: center }}
.passos {{ display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-top: 26px }}
.passo {{ padding: 26px 26px 18px; border-radius: 24px; background: var(--glass); border: 1px solid var(--line) }}
.passo h3 {{ font-size: 25px; margin-bottom: 12px }}
.passo ol {{ margin: 0; padding-left: 22px }}
.passo li {{ margin: 0 0 10px; color: #ddd6f5 }}
.passo li::marker {{ color: var(--gold); font-weight: 800 }}
.dica {{ margin: 18px auto 0; max-width: 70ch; text-align: center; color: var(--muted) }}
.fecho {{ text-align: center; padding: 50px 0 60px }}
.fecho p {{ font: 700 clamp(22px, 3vw, 30px)/1.25 var(--display); margin: 0 0 18px }}
footer {{ text-align: center; color: var(--muted); font-size: 14px; padding: 30px 0 calc(40px + env(safe-area-inset-bottom, 0px)); border-top: 1px solid var(--line) }}
footer img {{ display: block; width: 150px; margin: 0 auto 10px; opacity: .9 }}
/* figurinha grande */
.ver {{ padding: 0; border: 0; background: transparent; color: var(--ink); max-width: none; max-height: none; overflow: visible; text-align: center }}
.ver::backdrop {{ background: rgba(8,6,22,.86); backdrop-filter: blur(4px) }}
.ver-caixa {{ position: relative; width: min(420px, 88vw); padding: 22px 22px 20px; border-radius: 28px; background: #1a1640; border: 1px solid var(--line); box-shadow: 0 30px 80px rgba(0,0,0,.6) }}
.ver-caixa img {{ display: block; width: 100%; height: auto; aspect-ratio: 1; -webkit-touch-callout: default; user-select: auto }}
.ver-caixa h3 {{ font-size: 26px; margin: 6px 0 12px }}
.ver-caixa .btn {{ width: 100% }}
.ver-dica {{ color: var(--muted); font-size: 14px; margin: 10px 0 0 }}
.ver-fechar, .ver-seta {{ position: absolute; display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; border: 3px solid #1b1238; background: var(--gold); color: #1b1238; font: 800 24px/1 system-ui, sans-serif; cursor: pointer }}
.ver-fechar {{ top: -14px; right: -14px }}
.ver-seta {{ top: 42%; background: #fff }}
.ver-seta.ant {{ left: -22px }} .ver-seta.prox {{ right: -22px }}
@media (max-width: 900px) {{
  .topo {{ grid-template-columns: 1fr; text-align: center; padding-top: 34px; gap: 10px }}
  .topo .lead {{ margin-inline: auto }}
  .acoes {{ justify-content: center }}
  .trio {{ order: -1; width: min(400px, 100%); margin: 0 auto }}
  .passos {{ grid-template-columns: 1fr }}
  .grade {{ --n: 4 }}
}}
@media (max-width: 520px) {{
  .grade {{ --n: 3; --g: 8px }}
  .fig {{ border-radius: 16px }}
  .fig-ver {{ padding: 8px 6px 2px }}
  .fig-nome {{ font-size: 13.5px }}
  .fig-baixar {{ margin: 6px 6px 7px; padding: 6px 0; font-size: 12.5px; border-radius: 10px }}
  .acoes .btn {{ width: 100% }}
  .passo {{ padding: 22px 18px 12px }}
  .ver-seta.ant {{ left: -8px }} .ver-seta.prox {{ right: -8px }}
  .ver-fechar {{ top: -16px; right: -6px }}
}}
@media (prefers-reduced-motion: reduce) {{ .btn, .fig, .fig-ver img {{ transition: none }} .btn:hover, .fig:hover {{ transform: none }} }}""".replace("{{", "{").replace("}}", "}")


def pagina(lg):
    t = TX[lg]
    lista = json.load(open(pasta(lg) + "lista.json", encoding="utf8"))
    n = len(lista)
    M = "/" + pasta(lg)
    por_chave = {f["chave"]: f for f in lista}
    zip_mb = os.path.getsize(pasta(lg) + "figurinhas-mascote-arial.zip") / 1e6
    zip_txt = f"{zip_mb:.1f}".replace(".", ",") if t["virgula"] else f"{zip_mb:.1f}"
    baixa = lambda f: f'download="{escape(f["baixar_como"])}"' if f.get("baixar_como") else "download"

    def cartao(i, f):
        return (f'        <li class="fig"><a class="fig-ver" href="{M}{f["png"]}" data-i="{i}">'
                f'<img src="{M}{f["mini"]}" alt="{escape(f["alt"])}" width="256" height="256" loading="lazy" decoding="async">'
                f'<span class="fig-nome">{escape(f["nome"])}</span></a>'
                f'<a class="fig-baixar" href="{M}{f["png"]}" {baixa(f)} aria-label="{escape(t["aria"].format(nome=f["nome"]))}">{t["baixar"]}</a></li>')

    topo = "\n".join(f'      <img class="t{k}" src="{M}{por_chave[c]["png"]}" alt="{escape(por_chave[c]["alt"])}" width="512" height="512">'
                     for k, c in enumerate(TOPO))
    cartoes = "\n".join(cartao(i, f) for i, f in enumerate(lista))
    dados = json.dumps([[M + f["png"], f["nome"], f["alt"], f.get("baixar_como", "")] for f in lista], ensure_ascii=False)
    ui = json.dumps({"aria": t["aria"], "share": t["share"], "copiado": t["copiado"], "title": t["share_title"], "text": t["share_text"]}, ensure_ascii=False)
    ld = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Arial Gamer", "item": f"{SITE}{raiz(lg)}"},
        {"@type": "ListItem", "position": 2, "name": "Mascote Arial", "item": f"{SITE}{raiz(lg)}mascote/"},
        {"@type": "ListItem", "position": 3, "name": t["crumb"], "item": url_fig(lg)}]}, ensure_ascii=False)
    passos = lambda itens: "\n".join(f"          <li>{x}</li>" for x in itens)

    return f"""<!doctype html>
<html lang="{HREFLANG[lg]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"].format(n=n)}">
<link rel="canonical" href="{url_fig(lg)}">
{HREF_ALT}
<meta property="og:type" content="website">
<meta property="og:url" content="{url_fig(lg)}">
<meta property="og:title" content="{t["ogt"]}">
<meta property="og:description" content="{t["ogd"].format(n=n)}">
<meta property="og:image" content="{SITE}{M}capa.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121640">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Figtree:wght@400;500;600;700&display=swap">
<script type="application/ld+json">{ld}</script>
<style>
{CSS}
</style>
</head>
<body>
<header class="nav">
  <div class="wrap">
    <a class="brand" href="{raiz(lg)}"><img src="/logo.png" alt="" width="38" height="38">Arial Gamer</a>
    <a class="voltar" href="{raiz(lg)}mascote/">← Mascote Arial</a>
  </div>
</header>

<main>
  <section class="wrap topo">
    <div>
      <p class="eyebrow">{t["eyebrow"]}</p>
      <h1>{t["h1"]}</h1>
      <p class="lead">{t["lead"].format(n=n)}</p>
      <div class="acoes">
        <a class="btn forte" href="{M}figurinhas-mascote-arial.zip" download>{t["zip"]} <small>{zip_txt} MB</small></a>
        <a class="btn" href="#como-usar">{t["como_link"]}</a>
      </div>
    </div>
    <div class="trio" aria-hidden="true">
{topo}
    </div>
  </section>

  <section class="wrap grade-sec" id="figurinhas">
    <p class="eyebrow">{t["g_eyebrow"].format(n=n)}</p>
    <h2>{t["g_h2"]}</h2>
    <p class="sub">{t["g_sub"]}</p>
    <ul class="grade">
{cartoes}
    </ul>
  </section>

  <section class="wrap como" id="como-usar">
    <p class="eyebrow">{t["p_eyebrow"]}</p>
    <h2>{t["p_h2"]}</h2>
    <div class="passos">
      <div class="passo">
        <h3>{t["cel_h3"]}</h3>
        <ol>
{passos(t["cel"])}
        </ol>
      </div>
      <div class="passo">
        <h3>{t["pc_h3"]}</h3>
        <ol>
{passos(t["pc"])}
        </ol>
      </div>
    </div>
    <p class="dica">{t["dica"]}</p>
  </section>

  <section class="wrap fecho">
    <p>{t["fecho"]}</p>
    <div class="acoes" style="justify-content:center">
      <button class="btn forte" type="button" id="compartilhar">{t["share"]}</button>
      <a class="btn" href="{raiz(lg)}mascote/">{t["conheca"]}</a>
    </div>
  </section>
</main>

<dialog class="ver" aria-label="{t["dlg"]}">
  <div class="ver-caixa">
    <button class="ver-fechar" type="button" aria-label="{t["fechar"]}">×</button>
    <button class="ver-seta ant" type="button" aria-label="{t["ant"]}">‹</button>
    <button class="ver-seta prox" type="button" aria-label="{t["prox"]}">›</button>
    <img alt="" width="512" height="512">
    <h3></h3>
    <a class="btn forte" download>{t["ver_btn"]}</a>
    <p class="ver-dica">{t["ver_dica"]}</p>
  </div>
</dialog>

<footer>
  <img src="/assinatura.svg" alt="Arial" width="150" height="52">
  <a href="{raiz(lg)}">arialgamer.com.br</a> · {t["rodape"]}
</footer>
<script src="/contador.js" defer></script>
<script>
(() => {{
  const F = {dados}, T = {ui};
  const d = document.querySelector('.ver'), img = d.querySelector('img'), tit = d.querySelector('h3'), baixar = d.querySelector('.btn');
  let i = 0;
  const mostra = (k) => {{ i = (k + F.length) % F.length; const [png, nome, alt, arq] = F[i]; img.src = png; img.alt = alt; tit.textContent = nome; baixar.href = png; baixar.setAttribute('download', arq); baixar.setAttribute('aria-label', T.aria.replace('{{nome}}', nome)); }};
  if (typeof d.showModal === 'function') {{
    document.querySelectorAll('.fig-ver').forEach((a) => a.addEventListener('click', (e) => {{ e.preventDefault(); mostra(+a.dataset.i); d.showModal(); }}));
    d.querySelector('.ver-fechar').addEventListener('click', () => d.close());
    d.querySelector('.ant').addEventListener('click', () => mostra(i - 1));
    d.querySelector('.prox').addEventListener('click', () => mostra(i + 1));
    d.addEventListener('click', (e) => {{ if (e.target === d) d.close(); }});
    d.addEventListener('keydown', (e) => {{ if (e.key === 'ArrowLeft') mostra(i - 1); if (e.key === 'ArrowRight') mostra(i + 1); }});
  }}
  const b = document.getElementById('compartilhar'), url = '{url_fig(lg)}';
  b.addEventListener('click', async () => {{
    if (navigator.share) {{ try {{ await navigator.share({{ title: T.title, text: T.text, url }}); }} catch (e) {{}} return; }}
    try {{ await navigator.clipboard.writeText(url); b.textContent = T.copiado; setTimeout(() => (b.textContent = T.share), 2500); }} catch (e) {{ location.href = url; }}
  }});
}})();
</script>
</body>
</html>
""", n, zip_mb


def gravar(arq, txt):
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    open(arq, "w", encoding="utf8", newline="").write(txt.replace("\n", "\r\n"))


for lg in LGS:
    html, n, zip_mb = pagina(lg)
    arq = ("" if lg == "pt" else f"{lg}/") + "mascote/figurinhas/index.html"
    gravar(arq, html)
    print("ok", arq, n, "figurinhas, ZIP %.1f MB" % zip_mb)

# Chamada das figurinhas nas outras línguas: de, fr, it, ja e zh levam às figurinhas em inglês (como os vídeos)
CH = {
 "de": dict(ch_eyebrow="💬 Für WhatsApp", ch_h2="Sticker von Mascote Arial",
            ch_p="26 kostenlose Sticker des kleinen Roboters für deine Chats: Hi!, GOAL!, GG, Wanna play?, LOL und mehr (auf Englisch).",
            ch_btn="Zu den Stickern →"),
 "fr": dict(ch_eyebrow="💬 Pour WhatsApp", ch_h2="Les stickers de Mascote Arial",
            ch_p="26 stickers gratuits du petit robot pour animer tes discussions : Hi!, GOAL!, GG, Wanna play?, LOL et plus encore (en anglais).",
            ch_btn="Voir les stickers →"),
 "it": dict(ch_eyebrow="💬 Per WhatsApp", ch_h2="Gli sticker di Mascote Arial",
            ch_p="26 sticker gratuiti del robottino per animare le tue chat: Hi!, GOAL!, GG, Wanna play?, LOL e tanto altro (in inglese).",
            ch_btn="Vedi gli sticker →"),
 "ja": dict(ch_eyebrow="💬 WhatsApp用", ch_h2="Mascote Arialのステッカー",
            ch_p="チャットが楽しくなる、小さなロボットの無料ステッカー26種類。Hi!、GOAL!、GG、Wanna play?、LOLなど（英語）。",
            ch_btn="ステッカーを見る →"),
 "zh": dict(ch_eyebrow="💬 WhatsApp 专用", ch_h2="Mascote Arial 贴纸",
            ch_p="26 款免费的小机器人贴纸，让聊天更有趣：Hi!、GOAL!、GG、Wanna play?、LOL 等（英语）。",
            ch_btn="查看贴纸 →"),
}

# chamada "Figurinhas do Mascote" em /xx/mascote/, igual à de /mascote/ (CSS e seção tirados de lá)
pt = open("mascote/index.html", encoding="utf8", newline="").read().replace("\r\n", "\n")
css_base = [l for l in pt.split("\n") if l.startswith((".figurinhas-chamada", ".fig-mini"))]
css_cel = [l for l in pt.split("\n") if l.startswith(("  .figurinhas-chamada", "  .fig-mini"))]
assert len(css_base) == 6 and len(css_cel) == 3, (len(css_base), len(css_cel))
for lg in ["en", "es", "de", "fr", "it", "ja", "zh"]:
    arq = f"{lg}/mascote/index.html"
    s = open(arq, encoding="utf8", newline="").read()
    crlf = "\r\n" in s
    s = s.replace("\r\n", "\n")
    if "figurinhas-chamada" in s:
        print("já tem a chamada:", arq); continue
    alvo = lg if lg in TX else "en"                 # página e miniaturas no idioma, ou as em inglês
    t, M = TX[lg] if lg in TX else CH[lg], f"/media/mascote/figurinhas/{alvo}/"
    a = "@media (max-width: 900px) {\n"
    assert s.count(a) == 1
    s = s.replace(a, "\n".join(css_base) + "\n" + a, 1)
    a = "  .destaque p { margin-inline: auto }\n}\n</style>"
    assert s.count(a) == 1
    s = s.replace(a, "  .destaque p { margin-inline: auto }\n" + "\n".join(css_cel) + "\n}\n</style>", 1)
    minis = "".join(f'<img src="{M}mini/{c}.webp" alt="" width="256" height="256" loading="lazy">' for c in MINIS)
    secao = (f'  <section class="wrap figurinhas-chamada" id="figurinhas">\n'
             f'    <div>\n'
             f'      <p class="eyebrow">{t["ch_eyebrow"]}</p>\n'
             f'      <h2>{t["ch_h2"]}</h2>\n'
             f'      <p>{t["ch_p"]}</p>\n'
             f'      <a class="btn forte" href="/{alvo}/mascote/figurinhas/"{"" if alvo == lg else f" hreflang={chr(34)}{alvo}{chr(34)}"}>{t["ch_btn"]}</a>\n'
             f'    </div>\n'
             f'    <div class="fig-mini" aria-hidden="true">{minis}</div>\n'
             f'  </section>\n\n')
    a = '  <section class="wrap siga">'
    assert s.count(a) == 1
    s = s.replace(a, secao + a, 1)
    open(arq, "w", encoding="utf8", newline="").write(s.replace("\n", "\r\n") if crlf else s)
    print("ok chamada em", arq)
