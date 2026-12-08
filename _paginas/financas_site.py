# Põe o Finanças: Gastos por Voz em todo o site, nos 8 idiomas, do mesmo jeito que o Acervo aparece:
#  - páginas dos jogos: menu (depois do Acervo), "Também da Arial Gamer", foto no "Siga" e rodapé (jogos e apps + privacidade);
#  - página inicial: menu, cartão em "Aplicativos" (Google Play já; App Store em breve), JSON-LD, números e preços do "Sobre"
#    e os textos que citam os apps (descrição, título de compartilhar, texto do topo, botão Compartilhar);
#  - páginas do Acervo (menu e "Também da Arial Gamer"), kit de imprensa (8 idiomas e zip), /baixar/, 404, llms.txt e sitemap.
# O app tem os mesmos 8 idiomas do site: a foto do "Siga" e o vídeo do cartão da inicial saem no idioma da página, e o link da
# política de privacidade (/financas-privacidade/) vai para a parte do idioma (#es, #de…; o português não tem âncora).
# Pode rodar mais de uma vez: cada troca confere se já foi feita. Depois rode financas_paginas.py (a página do Finanças copia a do Acervo).
#   python _paginas/financas_site.py && python _paginas/financas_paginas.py
import glob, json, os, re, sys, zipfile
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from financas_textos import LANGS, T

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://arialgamer.com.br/"
PLAY = "https://play.google.com/store/apps/details?id=com.arial.financas"
HL = {"pt": "", "en": "&amp;hl=en", "es": "&amp;hl=es", "de": "&amp;hl=de", "fr": "&amp;hl=fr", "it": "&amp;hl=it", "ja": "&amp;hl=ja", "zh": "&amp;hl=zh-CN"}
HOJE = "2026-12-07"
FEITO = Counter()


def ler(rel):
    return open(os.path.join(RAIZ, rel), encoding="utf-8", newline="").read()


def gravar(rel, s, antes):
    if s != antes:
        open(os.path.join(RAIZ, rel), "w", encoding="utf-8", newline="").write(s)
        FEITO["arquivos alterados"] += 1


def lang_de(rel):
    p = rel.split("/")[0]
    return p if p in LANGS[1:] else "pt"


def sfx(lang):  # telas e vídeos do app no idioma da página
    return "" if lang == "pt" else "-" + lang


def anc(lang):  # parte da política do Finanças no idioma da página
    return "" if lang == "pt" else "#" + lang


TROCAS_VELHAS = {  # textos da inicial da versão anterior, já com o nome do idioma, que repetiriam o nome do app
 "de": [("Finanças: Ausgaben per Sprache, um Ausgaben per Sprache einzutragen.", "Finanças: Ausgaben per Sprache, das Haushaltsbuch mit KI-Assistent.")],
 "fr": [("Finanças : Dépenses à la voix, pour noter vos dépenses à la voix.", "Finanças : Dépenses à la voix, pour tenir votre budget en parlant.")],
 "it": [("Finanças: Spese a voce, per registrare le spese a voce.", "Finanças: Spese a voce, per gestire il budget parlando.")],
}


def no_idioma(s, lang):
    """Até 07/12/2026 o app só tinha português e inglês: as páginas dos outros idiomas usavam o nome em inglês, a foto, o vídeo
    e a política em inglês. Troca tudo pelo do idioma da página (não faz nada se já estiver trocado)."""
    if lang in ("pt", "en"):
        return s
    s2 = re.sub(r"Finanças ?: Expenses by Voice", lambda _: T[lang]["nome"], s)
    for velho, novo in TROCAS_VELHAS.get(lang, []):
        s2 = s2.replace(velho, novo)
    s2 = re.sub(r'(/media/(?:fotos/)?financas-[a-z-]+?)-en\.(jpg|mp4)"', rf'\g<1>-{lang}.\g<2>"', s2)
    s2 = s2.replace('financas-privacidade/#en"', f'financas-privacidade/#{lang}"')
    if s2 != s:
        FEITO["nome, foto, vídeo e política no idioma"] += 1
    return s2


def depois(s, rx, novo, onde=None, nome=""):
    """Põe `novo` logo depois do que casar com rx (dentro de onde=(ini, fim)), com a mesma quebra de linha e recuo."""
    ini, fim = onde or (0, len(s))
    m = re.compile(rx, re.S).search(s, ini, fim)
    if not m:
        print(f"  aviso: não achei {nome or rx[:60]!r}")
        return s
    nl, ind = m.group("nl"), m.group("ind")
    FEITO[nome] += 1
    return s[:m.end()] + nl + ind + novo.format(**m.groupdict()) + s[m.end():]


def bloco(s, ini_rx, fim_txt):
    m = re.search(ini_rx, s)
    if not m:
        return None
    return m.start(), s.index(fim_txt, m.end()) + len(fim_txt)


# ---------------------------------------------------------------- páginas dos jogos e páginas iniciais (rodapé, Siga, menu, outros)

CSS = """/* Finanças no site: 11 fotos no "Siga" (6 por linha, a última linha no meio e a letra um pouco menor para os nomes caberem) e dois apps seguidos no menu */
.grid6 { display: flex; flex-wrap: wrap; justify-content: center }
.grid6 a { flex: 0 0 calc((100% - 60px) / 6) }
@media (min-width: 561px) { .grid6 span { font-size: 12px; padding: 24px 6px 8px } }
@media (max-width: 560px) { .grid6 a { flex-basis: calc((100% - 12px) / 2) } }
.nav ul li.app + li.app { margin-left: 0; padding-left: 0 }
.nav.aberto ul li.app + li.app { margin-top: 0; padding-top: 0; border-top: 0 }
/* menu dos jogos aberto entre 1261 e 1365 px: o "Seguir" fica só com o ícone (como no celular) e os itens mais juntos, para tudo caber */
@media (min-width: 1261px) and (max-width: 1365px) { .nav:has(li.app) ul a { padding-inline: 5px } .nav:has(li.app) .pill { font-size: 0; gap: 0; width: 42px; height: 42px; padding: 0; justify-content: center; flex-shrink: 0 } .nav:has(li.app) .pill svg { margin: 0 } }
"""


def outro_item(lang, pre):
    t = T[lang]
    return f'<a href="{pre}financas/"><img src="/financas.png" alt="" width="72" height="72"><span><b>Finanças</b>{t["ja_no"]} · {t["curto"]}</span></a>'


def pagina_comum(rel, s):
    lang = lang_de(rel)
    # rodapé: jogos e apps
    b = bloco(s, r'<div class="fjogos">', "</nav>")
    if b and 'financas/">Finanças</a>' not in s[b[0]:b[1]]:
        s = depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<a href="(?P<pre>[^"]*)acervo/">Acervo</a>', '<a href="{pre}financas/">Finanças</a>', b, "rodapé: jogos e apps")
    # rodapé: privacidade (mesmo jeito de escrever do Deicida)
    b = bloco(s, r'<div class="fpriv">', "</nav>")
    if b and "financas-privacidade/" not in s[b[0]:b[1]]:
        rot = re.search(r'<a href="[^"]*deicida-privacidade/[^"]*">([^<]*)</a>', s[b[0]:b[1]]).group(1).replace("Deicida", "Finanças")
        s = depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<a href="(?P<pre>[^"]*)acervo/privacidade/[^"]*">[^<]*</a>',
                   '<a href="{pre}financas-privacidade/' + anc(lang) + '">' + rot + "</a>", b, "rodapé: privacidade")
    # Siga a Arial Gamer
    b = bloco(s, r'<div class="grid6">', "</div>")
    if b and "financas/" not in s[b[0]:b[1]]:
        s = depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<a href="(?P<pre>[^"]*)acervo/"><img [^>]*><span>Acervo</span></a>',
                   '<a href="{pre}financas/"><img src="/media/financas-shot-assistente' + sfx(lang) + '.jpg" alt="" loading="lazy"><span>Finanças</span></a>', b, "Siga")
    if 'class="grid6"' in s:
        nl = "\r\n" if "\r\n" in s else "\n"
        novo = CSS.replace("\n", nl)
        if "/* Finanças no site" in s:  # versão anterior do bloco: troca pela atual
            a = s.index("/* Finanças no site"); i = s.index("</style>", a)
            if s[a:i] != novo:
                s = s[:a] + novo + s[i:]
                FEITO["CSS (versão nova)"] += 1
        else:
            i = s.index("</style>", s.index(".grid6 {"))
            s = s[:i] + novo + s[i:]
            FEITO["CSS"] += 1
    # menu das páginas de jogo
    if '<li class="app">' in s and 'financas/">Finanças</a></li>' not in s:
        s = depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<li class="app"><a href="(?P<pre>[^"]*)acervo/">Acervo</a></li>',
                   '<li class="app"><a href="{pre}financas/">Finanças</a></li>', None, "menu dos jogos")
    # Também da Arial Gamer
    b = bloco(s, r'<div class="others">', "</div>")
    if b and "financas/" not in s[b[0]:b[1]]:
        if re.search(r'acervo/"><img src="/acervo.png"', s[b[0]:b[1]]):
            s = depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<a href="(?P<pre>[^"]*)acervo/"><img src="/acervo.png"[^>]*><span>.*?</span></a>',
                       outro_item(lang, "{pre}"), b, "Também da Arial Gamer")
        else:  # página do Acervo: o Finanças entra primeiro
            s = depois(s, r'<div class="others">(?=(?P<nl>\r?\n)(?P<ind>[ \t]*)<a href="(?P<pre>[^"]*)turma/")',
                       outro_item(lang, "{pre}"), b, "Também da Arial Gamer (Acervo)")
    return s


# ---------------------------------------------------------------- páginas do Acervo: menu

def pagina_acervo(rel, s):
    if 'financas/">Finanças</a></li>' in s or 'id="nav-menu"' not in s:
        return s
    return depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<li><a href="(?P<pre>[^"]*)acervo/">Acervo</a></li>(?=\s*<li><a href="[^"]*#jogos">)',
                  '<li><a href="{pre}financas/">Finanças</a></li>', None, "menu do Acervo")


# ---------------------------------------------------------------- página inicial

TEXTOS_HOME = {  # (antes, depois): descrição, título e descrição de compartilhar, texto do topo, botão Compartilhar
 "pt": [("E o Acervo: Sua Coleção, app grátis para catalogar e avaliar coleções.", "E o Acervo: Sua Coleção, app grátis para catalogar e avaliar coleções, e o novo Finanças: Gastos por Voz, para lançar os gastos falando."),
        ("Gelada e Acervo", "Gelada, Acervo e Finanças"),
        ("E o Acervo 📦, para a sua coleção.", "E o Acervo 📦, para a sua coleção, e o Finanças 💸, para os seus gastos."),
        ("e do app Acervo.", "e dos apps Acervo e Finanças."),
        (", e o Acervo, para catalogar a sua coleção.", ", o Acervo, para catalogar a sua coleção, e o Finanças, para lançar os gastos falando."),
        ("Gol de Placa e o Acervo, para a sua coleção 🎮📦", "Gol de Placa, o Acervo, para a sua coleção, e o Finanças, para os seus gastos 🎮📦💸")],
 "en": [("Plus Acervo: Your Collection, a free app to catalog and value collections.", "Plus Acervo: Your Collection, a free app to catalog and value collections, and the new Finanças: Expenses by Voice, to log your spending by talking."),
        ("Gelada and Acervo", "Gelada, Acervo and Finanças"),
        ("Plus Acervo 📦 for your collection.", "Plus Acervo 📦 for your collection and Finanças 💸 for your spending."),
        (", and Acervo, to catalog your collection.", ", Acervo, to catalog your collection, and Finanças, to log your spending by voice."),
        ("Gol de Placa and Acervo, for your collection 🎮📦", "Gol de Placa, Acervo, for your collection, and Finanças, for your spending 🎮📦💸")],
 "es": [("Y Acervo: Tu Colección, app gratis para catalogar y valorar colecciones.", "Y Acervo: Tu Colección, app gratis para catalogar y valorar colecciones, y la nueva Finanças: Gastos por Voz, para registrar tus gastos hablando."),
        ("Gelada y Acervo", "Gelada, Acervo y Finanças"),
        ("Y Acervo 📦, para tu colección.", "Y Acervo 📦, para tu colección, y Finanças 💸, para tus gastos."),
        (", y Acervo, para catalogar tu colección.", ", Acervo, para catalogar tu colección, y Finanças, para registrar tus gastos hablando."),
        ("Gol de Placa y Acervo, para tu colección 🎮📦", "Gol de Placa, Acervo, para tu colección, y Finanças, para tus gastos 🎮📦💸")],
 "de": [("Dazu Acervo: Deine Sammlung, eine kostenlose App zum Erfassen und Bewerten von Sammlungen.", "Dazu Acervo: Deine Sammlung, eine kostenlose App zum Erfassen und Bewerten von Sammlungen, und neu Finanças: Ausgaben per Sprache, das Haushaltsbuch mit KI-Assistent."),
        ("Gelada und Acervo", "Gelada, Acervo und Finanças"),
        ("Dazu Acervo 📦 für deine Sammlung.", "Dazu Acervo 📦 für deine Sammlung und Finanças 💸 für deine Ausgaben."),
        ("für deine Clique und Acervo, um deine Sammlung zu erfassen.", "für deine Clique, Acervo, um deine Sammlung zu erfassen, und Finanças, um Ausgaben per Sprache einzutragen."),
        ("Gol de Placa und Acervo für deine Sammlung 🎮📦", "Gol de Placa, Acervo für deine Sammlung und Finanças für deine Ausgaben 🎮📦💸")],
 "fr": [("Et Acervo : Votre Collection, une app gratuite pour cataloguer et estimer vos collections.", "Et Acervo : Votre Collection, une app gratuite pour cataloguer et estimer vos collections, et la nouvelle Finanças : Dépenses à la voix, pour tenir votre budget en parlant."),
        ("Gelada et Acervo", "Gelada, Acervo et Finanças"),
        ("Et Acervo 📦 pour votre collection.", "Et Acervo 📦 pour votre collection, et Finanças 💸 pour vos dépenses."),
        (", et Acervo, pour cataloguer votre collection.", ", Acervo, pour cataloguer votre collection, et Finanças, pour noter vos dépenses à la voix."),
        ("Gol de Placa et Acervo, pour ta collection 🎮📦", "Gol de Placa, Acervo, pour ta collection, et Finanças, pour tes dépenses 🎮📦💸")],
 "it": [("E Acervo: La Tua Collezione, app gratuita per catalogare e valutare le collezioni.", "E Acervo: La Tua Collezione, app gratuita per catalogare e valutare le collezioni, e la nuova Finanças: Spese a voce, per gestire il budget parlando."),
        ("Gelada e Acervo", "Gelada, Acervo e Finanças"),
        ("E Acervo 📦 per la tua collezione.", "E Acervo 📦 per la tua collezione e Finanças 💸 per le tue spese."),
        ("da usare con gli amici e Acervo, per catalogare la tua collezione.", "da usare con gli amici, Acervo, per catalogare la tua collezione, e Finanças, per registrare le spese a voce."),
        ("Gol de Placa e Acervo, per la tua collezione 🎮📦", "Gol de Placa, Acervo, per la tua collezione, e Finanças, per le tue spese 🎮📦💸")],
 "ja": [("コレクション管理アプリ Acervo も無料で始められます。", "コレクション管理アプリ Acervo も無料で始められます。話すだけで支出を記録できる新しいアプリ Finanças も登場。"),
        ("Gelada、Acervo", "Gelada、Acervo、Finanças"),
        ("コレクション用の Acervo 📦 も。", "コレクション用の Acervo 📦、家計簿の Finanças 💸 も。"),
        ("そして、コレクションを整理する Acervo。", "コレクションを整理する Acervo。そして、話すだけで支出を記録できる Finanças。"),
        ("コレクション管理の Acervo 🎮📦", "コレクション管理の Acervo、家計簿の Finanças 🎮📦💸")],
 "zh": [("还有收藏管理应用 Acervo，可免费开始。", "还有收藏管理应用 Acervo，可免费开始；以及说一句就能记账的新应用 Finanças。"),
        ("Gelada 和 Acervo", "Gelada、Acervo 和 Finanças"),
        ("还有 Acervo 📦，管理你的收藏。", "还有 Acervo 📦，管理你的收藏；以及 Finanças 💸，帮你记账。"),
        ("以及帮你登记收藏的 Acervo。", "帮你登记收藏的 Acervo，以及说一句就能记账的 Finanças。"),
        ("以及管理收藏的 Acervo 🎮📦", "管理收藏的 Acervo，以及记账应用 Finanças 🎮📦💸")],
}
PRECO_ONDE = {  # coluna "Onde jogar" da tabela de preços do Sobre
 "pt": "Android (Google Play). Em breve no iPhone e iPad. Premium opcional: R$ 12,90/mês ou R$ 99,90/ano, com 7 dias grátis para quem assina pela primeira vez.",
 "en": "Android (Google Play). Coming soon to iPhone and iPad. Optional Premium subscription, with 7 days free for first-time subscribers.",
 "es": "Android (Google Play). Muy pronto en iPhone y iPad. Suscripción Premium opcional, con 7 días gratis para quien se suscribe por primera vez.",
 "de": "Android (Google Play). Bald für iPhone und iPad. Optionales Premium-Abo, mit 7 Tagen gratis beim ersten Abo.",
 "fr": "Android (Google Play). Bientôt sur iPhone et iPad. Abonnement Premium facultatif, avec 7 jours gratuits pour un premier abonnement.",
 "it": "Android (Google Play). Presto su iPhone e iPad. Abbonamento Premium facoltativo, con 7 giorni gratis per chi si abbona per la prima volta.",
 "ja": "Android（Google Play）。iPhone・iPad 版は近日公開。プレミアムは任意のサブスクリプション（初めての方は 7 日間無料）。",
 "zh": "Android（Google Play）。iPhone 和 iPad 版即将推出。可选高级订阅（首次订阅免费试用 7 天）。",
}


def json_home(s, lang):
    """Acrescenta o Finanças (MobileApplication #financas) no JSON-LD, logo depois do Acervo."""
    m = re.search(r'(<script type="application/ld\+json">\r?\n)(.*?)(\r?\n</script>)', s, re.S)
    if not m:
        print("  aviso: não achei o JSON-LD da página inicial")
        return s
    if "#financas" in m.group(2):
        return s
    nl = "\r\n" if m.group(1).endswith("\r\n") else "\n"
    bruto = m.group(2).replace("\r\n", "\n")
    dados = json.loads(bruto)
    if json.dumps(dados, ensure_ascii=False, indent=1) != bruto:
        print("  aviso: o JSON-LD da página inicial não está no formato de sempre; não mexi")
        return s
    g = dados["@graph"]
    i = next(k for k, x in enumerate(g) if str(x.get("@id", "")).endswith("#acervo"))
    t = T[lang]; pre = "" if lang == "pt" else lang + "/"
    app = {"@type": "MobileApplication", "@id": f"{SITE}{pre}#financas", "name": t["nome"], "description": re.sub(r"\s*[🎙️💸]+$", "", t["curto"]),
           "url": f"{SITE}{pre}financas/", "image": SITE + "financas.png", "applicationCategory": "FinanceApplication", "operatingSystem": "Android",
           "installUrl": [PLAY], "downloadUrl": [PLAY], "author": {"@id": SITE + "#org"}, "publisher": {"@id": SITE + "#org"},
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, "sameAs": [PLAY]}
    g.insert(i + 1, app)
    FEITO["JSON-LD da inicial"] += 1
    return s[:m.start(2)] + json.dumps(dados, ensure_ascii=False, indent=1).replace("\n", nl) + s[m.end(2):]


def pagina_inicial(rel, s):
    lang = lang_de(rel); t = T[lang]; pre = "/" if lang == "pt" else f"/{lang}/"
    for velho, novo in TEXTOS_HOME[lang]:
        if novo in s:
            continue
        if velho not in s:
            print(f"  aviso ({rel}): não achei o texto {velho[:50]!r}")
            continue
        FEITO["textos da inicial"] += s.count(velho)
        s = s.replace(velho, novo)
    s = json_home(s, lang)
    # menu (lista dos jogos e apps)
    if 'financas/"><img src="/financas.png"' not in s:
        s = depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<li><a href="(?P<pre>[^"]*)acervo/"><img src="/acervo.png" alt="" width="30" height="30" loading="lazy">Acervo</a></li>',
                   '<li><a href="{pre}financas/"><img src="/financas.png" alt="" width="30" height="30" loading="lazy">Finanças</a></li>', None, "menu da inicial")
    # cartão em Aplicativos
    if 'class="card financas"' not in s:
        a = s.index('<article class="card acervo"'); b = s.index("</article>", a) + len("</article>")
        acervo = s[a:b]
        preco = re.search(r'<span class="card-preco">([^<]*)</span>', acervo).group(1)
        ind = re.search(r"\n([ \t]*)<article", s[a - 40:a + 9]).group(1)
        card = f"""<article class="card financas" id="financas" data-video="/media/fotos/financas-assistente{sfx(lang)}.mp4">
          <div class="card-img"><img src="/media/fotos/financas-assistente{sfx(lang)}.jpg" alt="" loading="lazy" width="540" height="1170"></div>
          <div class="card-body">
            <div class="card-head"><img src="/financas.png" alt="" width="58" height="58" loading="lazy"><h3><a href="{pre}financas/">Finanças</a></h3></div>
            <p class="card-tag">{t["curto"]}</p>
            <div class="card-pe"><span class="card-preco">{preco}</span><span class="lojas"><span class="breve" role="img" aria-label="{t["breve_ios"]}" title="{t["breve_ios"]}"><svg><use href="#i-apple"/></svg></span><a href="{PLAY}{HL[lang]}" target="_blank" rel="noopener" aria-label="Google Play"><svg><use href="#i-play"/></svg></a></span></div>
            <span class="ver" aria-hidden="true">{t["ver_app"]}</span>
          </div>
        </article>"""
        s = s[:b] + "\n" + ind + card + s[b:]
        FEITO["cartão da inicial"] += 1
    # Sobre: números e tabela de preços
    s2 = re.sub(r'<div class="num"><strong>2</strong><span>[^<]*Acervo[^<]*</span></div>', f'<div class="num"><strong>3</strong><span>{t["apps_num"]}</span></div>', s)
    if s2 != s:
        FEITO["números do Sobre"] += 1; s = s2
    t0 = s.index('class="precos"'); t1 = s.index("</table>", t0)
    if "financas-privacidade/" not in s[t0:t1]:
        lin = re.search(r'<tr><td><a href="([^"]*)acervo/">Acervo</a></td><td class="pr">([^<]*)</td><td class="pf">[^<]*</td><td class="pv"><a href="([^"]*)acervo/privacidade/[^"]*">([^<]*)</a></td></tr>', s[t0:t1])
        apre, pr, ppre, pol = lin.groups()
        nova = (f'<tr><td><a href="{apre}financas/">Finanças</a></td><td class="pr">{pr}</td><td class="pf">{PRECO_ONDE[lang]}</td>'
                f'<td class="pv"><a href="{ppre}financas-privacidade/{anc(lang)}">{pol}</a></td></tr>')
        s = s[:t0 + lin.end()] + nova + s[t0 + lin.end():]
        FEITO["preços do Sobre"] += 1
    return s


HOME_CSS = """
/* Finanças: cor do cartão e a App Store ainda "em breve" (ícone apagado, sem link) */
.cards .card.financas { --c: #2DD4BF; --c-ink: #042F2E; --glow: rgba(45,212,191,.25) }
.card .lojas .breve { display: inline-flex; align-items: center; justify-content: center; width: 36px; height: 36px; border-radius: 11px; background: rgba(255,255,255,.12); color: rgba(255,255,255,.45); cursor: default }
"""


# ---------------------------------------------------------------- kit de imprensa

PRESS = {  # descrição (antes, depois), fato "Apps", texto de apresentação (antes, depois), sobrancelha, plataformas, categoria, legendas das telas
 "pt": dict(desc=("Xodó e o app Acervo)", "Xodó e os apps Acervo e Finanças)"), fato="Finanças (Android; iPhone em breve)",
            lead=("Em 2026 também lançamos o Acervo, um app para catalogar e avaliar coleções.", "Em 2026 também lançamos o Acervo, um app para catalogar e avaliar coleções, e o Finanças, um app para controlar os gastos falando."),
            eyebrow="Controle de gastos por voz", plat="Android (iPhone em breve)", cat="Finanças pessoais",
            telas=("Finanças: o assistente lança um gasto e responde quanto foi gasto no mês", "Finanças: orçamentos do mês por categoria")),
 "en": dict(desc=("Gelada and Acervo, plus the new Vôlei Total and Xodó)", "Gelada and Acervo, plus the new Vôlei Total, Xodó and Finanças)"),
            og=("Gol de Placa and the Acervo collection app.", "Gol de Placa, the Acervo collection app and the Finanças expense app."), fato="Finanças (Android; iPhone coming soon)",
            lead=("In 2026 we also launched Acervo, an app to catalog and value collections.", "In 2026 we also launched Acervo, an app to catalog and value collections, and Finanças, an app to track your spending by voice."),
            eyebrow="Voice expense tracker", plat="Android (iPhone coming soon)", cat="Finance, personal budgeting",
            telas=("Finanças: the assistant logs an expense and answers how much was spent this month", "Finanças: this month’s budgets by category")),
 "es": dict(desc=("Xodó y la app Acervo)", "Xodó y las apps Acervo y Finanças)"), fato="Finanças (Android; iPhone muy pronto)",
            lead=("En 2026 también lanzamos Acervo, una app para catalogar y valorar colecciones.", "En 2026 también lanzamos Acervo, una app para catalogar y valorar colecciones, y Finanças, una app para controlar los gastos hablando."),
            eyebrow="Control de gastos por voz", plat="Android (iPhone muy pronto)", cat="Finanzas personales",
            telas=("Finanças: el asistente registra un gasto y responde cuánto se gastó en el mes", "Finanças: presupuestos del mes por categoría")),
 "de": dict(desc=("Xodó und die App Acervo)", "Xodó und die Apps Acervo und Finanças)"), fato="Finanças (Android; iPhone bald)",
            lead=("2026 haben wir außerdem Acervo veröffentlicht, eine App, um Sammlungen zu katalogisieren und zu bewerten.", "2026 haben wir außerdem Acervo veröffentlicht, eine App, um Sammlungen zu katalogisieren und zu bewerten, und Finanças, eine App, um Ausgaben per Sprache zu erfassen."),
            eyebrow="Ausgaben per Sprache", plat="Android (iPhone bald)", cat="Finanzen, Haushaltsbuch",
            telas=("Finanças: der Assistent trägt eine Ausgabe ein und sagt, wie viel im Monat ausgegeben wurde", "Finanças: Budgets des Monats nach Kategorie")),
 "fr": dict(desc=("Xodó et l’app Acervo)", "Xodó et les apps Acervo et Finanças)"), fato="Finanças (Android ; iPhone bientôt)",
            lead=("En 2026, nous avons aussi lancé Acervo, une app pour cataloguer et estimer des collections.", "En 2026, nous avons aussi lancé Acervo, une app pour cataloguer et estimer des collections, et Finanças, une app pour suivre ses dépenses à la voix."),
            eyebrow="Dépenses à la voix", plat="Android (iPhone bientôt)", cat="Finances personnelles",
            telas=("Finanças : l’assistant enregistre une dépense et indique combien a été dépensé dans le mois", "Finanças : budgets du mois par catégorie")),
 "it": dict(desc=("Xodó e l’app Acervo)", "Xodó e le app Acervo e Finanças)"), fato="Finanças (Android; iPhone presto)",
            lead=("Nel 2026 abbiamo lanciato anche Acervo, un’app per catalogare e valutare le collezioni.", "Nel 2026 abbiamo lanciato anche Acervo, un’app per catalogare e valutare le collezioni, e Finanças, un’app per tenere traccia delle spese a voce."),
            eyebrow="Spese a voce", plat="Android (iPhone presto)", cat="Finanza personale",
            telas=("Finanças: l’assistente registra una spesa e risponde quanto si è speso nel mese", "Finanças: budget del mese per categoria")),
 "ja": dict(desc=("Xodó、アプリ Acervo）", "Xodó、アプリ Acervo と Finanças）"), fato="Finanças（Android、iPhone は近日公開）",
            lead=("2026年にはコレクションを記録して評価するアプリ Acervo もリリースしました。", "2026年にはコレクションを記録して評価するアプリ Acervo と、話すだけで支出を記録できるアプリ Finanças もリリースしました。"),
            eyebrow="話して記録する家計簿", plat="Android（iPhone は近日公開）", cat="ファイナンス・家計簿",
            telas=("Finanças: アシスタントが支出を記録し、今月の合計を答える画面", "Finanças: カテゴリ別の今月の予算")),
 "zh": dict(desc=("Xodó 和应用 Acervo）", "Xodó，以及应用 Acervo 和 Finanças）"), fato="Finanças（Android，iPhone 即将推出）",
            lead=("2026 年我们还推出了 Acervo，一款用来整理和估价收藏品的应用。", "2026 年我们还推出了 Acervo，一款用来整理和估价收藏品的应用，以及 Finanças，一款说一句就能记账的应用。"),
            eyebrow="语音记账", plat="Android（iPhone 即将推出）", cat="财务、记账",
            telas=("Finanças：助手记下一笔支出并回答本月花了多少", "Finanças：本月按类别的预算")),
}
PRESS_ARQ = {"pt": "imprensa/index.html", "en": "press/index.html", **{l: f"{l}/press/index.html" for l in LANGS[2:]}}


def cartao_imprensa(lang, s):
    """Cartão do Finanças no kit de imprensa, logo depois do Acervo (troca o de uma versão anterior, de quando o app tinha 2 idiomas)."""
    P = PRESS[lang]; t = T[lang]; pre = "" if lang == "pt" else lang + "/"
    a = s.index('<h2 id="acervo">'); a = s.index('<article class="pk-game">', a); b = s.index("</article>", a) + len("</article>")
    art = s[a:b]
    icone = re.search(r'<img src="([^"]*)acervo-icon.png" alt="([^"]*)"', art)
    img, alt = icone.group(1), icone.group(2).replace("Acervo", "Finanças")
    fatos = re.findall(r"<div><dt>([^<]*)</dt><dd>([^<]*)</dd></div>", re.search(r'<dl class="pk-facts">.*?</dl>', art, re.S).group(0))
    (plat_t, _), (cat_t, _), (idi_t, _), (anu_t, anu_v) = fatos[:4]
    btn = re.search(r'<a class="btn primary" href="[^"]*">([^<]*)</a>', art).group(1)
    hl = re.search(r'details\?id=com\.arial\.acervo([^"]*)"', art).group(1)
    novo = f"""<article class="pk-game" id="financas">
      <div class="pk-head"><img src="{img}financas-icon.png" alt="{alt}" width="72" height="72"><div><p class="eyebrow">{P["eyebrow"]}</p><h3>{t["nome"]}</h3></div></div>
      <p>{t["desc"]}</p>
      <dl class="pk-facts"><div><dt>{plat_t}</dt><dd>{P["plat"]}</dd></div><div><dt>{cat_t}</dt><dd>{P["cat"]}</dd></div><div><dt>{idi_t}</dt><dd>8</dd></div><div><dt>{anu_t}</dt><dd>{anu_v}</dd></div></dl>
      <div class="pk-acts"><a class="btn primary" href="/{pre}financas/">{btn}</a> <a class="btn ghost" href="{PLAY}{hl}" target="_blank" rel="noopener">Google Play</a></div>
    </article>"""
    m = re.search(r'<article class="pk-game" id="financas">.*?</article>', s, re.S)
    if not m:
        FEITO["imprensa: cartão"] += 1
        return s[:b] + "\n\n    " + novo + s[b:]
    if m.group(0) != novo:
        FEITO["imprensa: cartão (versão nova)"] += 1
        return s[:m.start()] + novo + s[m.end():]
    return s


def imprensa(lang, s):
    P = PRESS[lang]
    for chave in ("desc", "og", "lead"):
        if chave in P and P[chave][1] not in s and P[chave][0] in s:
            FEITO["imprensa: textos"] += s.count(P[chave][0]); s = s.replace(P[chave][0], P[chave][1])
    if '<li><a href="#financas">' not in s:
        s = depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<li><a href="#acervo">[^<]*</a></li>', '<li><a href="#financas">Finanças</a></li>', None, "imprensa: menu")
    s2 = re.sub(r'(<div><dt>[^<]*</dt><dd>Acervo[^<]*)(</dd></div>)', lambda m: m.group(1) + ("、" if lang in ("ja", "zh") else ", ") + P["fato"] + m.group(2) if "Finanças" not in m.group(1) else m.group(0), s, count=1)
    if s2 != s:
        FEITO["imprensa: fatos"] += 1; s = s2
    s = cartao_imprensa(lang, s)
    if "financas-assistant.jpg" not in s:
        m = re.search(r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<a href="(?P<img>[^"]*)acervo-report.jpg" download>.*?</a>', s)
        g = re.search(r'<a href="[^"]*acervo-icon.png" download><img src="[^"]*" alt="([^"]*)"', s).group(1).replace("Acervo", "Finanças")
        img, nl, ind = m.group("img"), m.group("nl"), m.group("ind")
        itens = [("financas-icon.png", g), ("financas-assistant.jpg", P["telas"][0]), ("financas-budgets.jpg", P["telas"][1])]
        novo = "".join(f'{nl}{ind}<a href="{img}{arq}" download><img src="{img}{arq}" alt="{a}" loading="lazy"><span>{a}</span></a>' for arq, a in itens)
        s = s[:m.end()] + novo + s[m.end():]
        FEITO["imprensa: imagens"] += 1
    return s


def zip_imprensa():
    caminho = os.path.join(RAIZ, "press", "arialgamer-presskit.zip")
    with zipfile.ZipFile(caminho) as z:
        nomes = set(z.namelist()); leia = z.read("arialgamer-presskit/README.txt").decode("utf-8")
    novos = [n for n in ("financas-icon.png", "financas-assistant.jpg", "financas-budgets.jpg") if "arialgamer-presskit/" + n not in nomes]
    if not novos and "Finanças" in leia:
        return
    # refaz o zip (o README muda) com os arquivos de antes, na mesma ordem
    tmp = caminho + ".tmp"
    with zipfile.ZipFile(caminho) as velho, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for info in velho.infolist():
            dados = velho.read(info.filename)
            if info.filename.endswith("README.txt"):
                dados = leia.replace("Gelada and Acervo.", "Gelada, Acervo and Finanças.").encode("utf-8")
            z.writestr(info, dados)
        for n in novos:
            z.write(os.path.join(RAIZ, "press", "img", n), "arialgamer-presskit/" + n)
    os.replace(tmp, caminho)
    FEITO["zip da imprensa"] += 1


# ---------------------------------------------------------------- /baixar/, 404, llms.txt e sitemap

def baixar(s):
    # o Google Play, que já está no ar, vem primeiro; o "em breve" da App Store desce para a linha de baixo (como foi com o Golaço)
    linha = (f'<div class="app"><img src="/financas.png" alt=""><b>{T["pt"]["nome"]}</b><a class="loja and" href="{PLAY}">Google Play</a>'
             '<span class="loja ios breve">App Store: em breve</span></div>')
    m = re.search(r'<div class="app"><img src="/financas.png".*?</div>', s)
    if m:  # versão anterior da linha: troca pela atual
        if m.group(0) != linha:
            s = s[:m.start()] + linha + s[m.end():]
            FEITO["/baixar/ (versão nova)"] += 1
        return s
    s = s.replace("Gelada e Acervo", "Gelada, Acervo e Finanças")
    return depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<div class="app"><img src="/acervo.png".*?</div>', linha, None, "/baixar/")


def pagina_404(s):
    if "/financas/" in s:
        return s
    return depois(s, r'(?P<nl>\r?\n)(?P<ind>[ \t]*)<a href="/acervo/"><img src="/acervo.png"[^>]*>Acervo</a>',
                  '<a href="/financas/"><img src="/financas.png" alt="" width="56" height="56">Finanças</a>', None, "404")


LLMS = ("- [Finanças: Expenses by Voice](https://arialgamer.com.br/en/financas/): expense tracker you can talk to: say what you spent and the AI assistant logs it. "
        "Accounts, cards, installments, budgets, reports and family sharing, offline and in the cloud, no ads. "
        "In English, Portuguese, Spanish, German, French, Italian, Japanese and Chinese. On Google Play; coming soon to the App Store.")


def llms(s):
    m = re.search(r"- \[Finanças: [^\]]*\]\(https://arialgamer\.com\.br/en/financas/\)[^\r\n]*", s)
    if m:  # linha de uma versão anterior (o app tinha 2 idiomas): troca pela atual
        if m.group(0) != LLMS:
            s = s[:m.start()] + LLMS + s[m.end():]
            FEITO["llms.txt (versão nova)"] += 1
        return s
    return depois(s, r'(?P<nl>\r?\n)(?P<ind>)- \[Acervo: Your Collection\][^\r\n]*', LLMS.replace("{", "{{").replace("}", "}}"), None, "llms.txt")


def sitemap(s):
    if "/financas/</loc>" not in s:
        nl = "\r\n" if "\r\n" in s else "\n"
        linhas = [f"  <url><loc>{SITE}{'' if l == 'pt' else l + '/'}financas/</loc><lastmod>{HOJE}</lastmod><priority>0.8</priority></url>" for l in LANGS]
        linhas.append(f"  <url><loc>{SITE}financas-privacidade/</loc><lastmod>{HOJE}</lastmod><priority>0.2</priority></url>")
        s = depois(s, r"(?P<nl>\r?\n)(?P<ind>)  <url><loc>https://arialgamer\.com\.br/acervo/privacidade/</loc>[^\r\n]*", nl.join(l for l in linhas), None, "sitemap")
    # data das páginas que mudaram de verdade (iniciais e kit de imprensa)
    for l in LANGS:
        for u in [SITE + ("" if l == "pt" else l + "/"), SITE + ("imprensa/" if l == "pt" else "press/" if l == "en" else l + "/press/")]:
            s = re.sub(rf"(<url><loc>{re.escape(u)}</loc><lastmod>)[^<]*(</lastmod>)", rf"\g<1>{HOJE}\g<2>", s)
    return s


# ---------------------------------------------------------------- tudo

def main():
    todas = sorted(f.replace(os.sep, "/") for f in glob.glob(os.path.join(RAIZ, "**", "index.html"), recursive=True))
    todas = [os.path.relpath(f, RAIZ).replace(os.sep, "/") for f in todas]
    todas = [f for f in todas if not f.startswith(("play-dev-page/", "_paginas/", ".claude/", "node_modules/")) and "/financas/" not in "/" + f]
    iniciais = {("" if l == "pt" else l + "/") + "index.html" for l in LANGS}
    for rel in todas:
        s0 = ler(rel); s = no_idioma(s0, lang_de(rel))
        if 'class="fjogos"' in s or 'class="others"' in s or '<li class="app">' in s:
            s = pagina_comum(rel, s)
        if re.match(r"(\w\w/)?acervo/", rel):
            s = pagina_acervo(rel, s)
        if rel in iniciais:
            s = pagina_inicial(rel, s)
        gravar(rel, s, s0)
    for lang, rel in PRESS_ARQ.items():
        s0 = ler(rel); gravar(rel, imprensa(lang, no_idioma(s0, lang)), s0)
    zip_imprensa()
    s0 = ler("home.css")
    if ".card.financas" not in s0:
        gravar("home.css", s0.rstrip("\n") + "\n" + HOME_CSS, s0); FEITO["home.css"] += 1
    for rel, f in (("baixar/index.html", baixar), ("404.html", pagina_404), ("llms.txt", llms), ("sitemap.xml", sitemap)):
        s0 = ler(rel); gravar(rel, f(s0), s0)
    for k, v in FEITO.items():
        print(f"{v:4d}  {k}")


if __name__ == "__main__":
    main()
