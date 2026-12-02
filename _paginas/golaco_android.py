# Golaço Total já no Google Play (02/12/2026): botão do Google Play ativo, textos, FAQ, dados para buscadores,
# cartões "outros jogos", tabela "Onde jogar" da home, /baixar, llms.txt e sitemap, nos 8 idiomas.
# Pode rodar de novo (não duplica).   python _paginas/golaco_android.py
import json, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PLAY = "https://play.google.com/store/apps/details?id=com.arial.golacototal"
LANGS = ["pt", "en", "es", "de", "fr", "it", "ja", "zh"]

# rótulo dos cartões "outros jogos": antes -> depois (igual ao do Vôlei Total)
CARTAO = {
    "pt": ("Novo no iPhone", "Já no iPhone e no Android"),
    "en": ("New on iPhone", "Out now on iPhone and Android"),
    "es": ("Nuevo en iPhone", "Ya en iPhone y Android"),
    "de": ("Neu auf dem iPhone", "Jetzt für iPhone und Android"),
    "fr": ("Nouveau sur iPhone", "Disponible sur iPhone et Android"),
    "it": ("Nuovo su iPhone", "Già su iPhone e Android"),
    "ja": ("iPhone で配信開始", "iPhone・Android で配信中"),
    "zh": ("已登陆 iPhone", "已登陆 iPhone 和 Android"),
}
# texto do botão do Google Play (igual ao das outras páginas)
BOTAO = {"pt": "Disponível no", "en": "Get it on", "es": "Disponible en", "de": "Jetzt bei", "fr": "Disponible sur",
         "it": "Disponibile su", "ja": "入手先", "zh": "获取于"}
# tabela "Onde jogar" da home
ONDE = {
    "pt": ("iPhone e iPad; Android em breve. Jogo completo, sem compras dentro do app.", "iPhone, iPad e Android. Jogo completo, sem compras dentro do app."),
    "en": ("iPhone and iPad; Android coming soon. Full game, no in-app purchases.", "iPhone, iPad and Android. Full game, no in-app purchases."),
    "es": ("iPhone y iPad; Android muy pronto. Juego completo, sin compras dentro de la app.", "iPhone, iPad y Android. Juego completo, sin compras dentro de la app."),
    "de": ("iPhone und iPad; Android bald. Vollversion, ohne In-App-Käufe.", "iPhone, iPad und Android. Vollversion, ohne In-App-Käufe."),
    "fr": ("iPhone et iPad ; Android bientôt. Jeu complet, sans achats intégrés.", "iPhone, iPad et Android. Jeu complet, sans achats intégrés."),
    "it": ("iPhone e iPad; Android presto. Gioco completo, senza acquisti in-app.", "iPhone, iPad e Android. Gioco completo, senza acquisti in-app."),
    "ja": ("iPhone・iPad、Android は近日。完全版、アプリ内課金なし。", "iPhone・iPad・Android。完全版、アプリ内課金なし。"),
    "zh": ("iPhone 和 iPad；Android 即将推出。完整版，无内购。", "iPhone、iPad 和 Android。完整版，无内购。"),
}
# página do jogo: (antes, depois). Cada "antes" precisa aparecer pelo menos uma vez.
PAGINA = {
    "pt": [
        ("Já na App Store; em breve no Google Play.", "Já na App Store e no Google Play."),
        ("Já na App Store para iPhone e iPad; em breve no Android.", "Já na App Store e no Google Play, para iPhone, iPad e Android."),
        ("Já está na App Store, para iPhone e iPad, por R$ 4,90. A versão para Android chega em breve ao Google Play. Siga @arial.gamer no Instagram ou no TikTok para saber quando sair.",
         "Já está na App Store, para iPhone e iPad, e no Google Play, para Android, por R$ 4,90. Siga @arial.gamer no Instagram ou no TikTok para ver as novidades."),
        ("Novo no iPhone · em breve no Android", "Novo no iPhone e no Android"),
        ("<b>Já na App Store</b>, para iPhone e iPad, por R$ 4,90: jogo completo, sem anúncios e sem compras dentro do app. No Google Play, em breve.",
         "<b>Já na App Store e no Google Play</b>, para iPhone, iPad e Android, por R$ 4,90: jogo completo, sem anúncios e sem compras dentro do app."),
    ],
    "en": [
        ("Now on the App Store; coming soon to Google Play.", "Now on the App Store and Google Play."),
        ("Now on the App Store for iPhone and iPad; coming soon to Android.", "Now on the App Store and Google Play, for iPhone, iPad and Android."),
        ("It's on the App Store for iPhone and iPad. The Android version is coming soon to Google Play. Follow @arial.gamer on Instagram or TikTok to know when it's out.",
         "It's on the App Store for iPhone and iPad, and on Google Play for Android. Follow @arial.gamer on Instagram or TikTok for news."),
        ("New on iPhone · Android soon", "New on iPhone and Android"),
        ("<b>Now on the App Store</b>, for iPhone and iPad: the full game, no ads and no in-app purchases. Coming soon to Google Play.",
         "<b>Now on the App Store and Google Play</b>, for iPhone, iPad and Android: the full game, no ads and no in-app purchases."),
    ],
    "es": [
        ("Ya en la App Store; muy pronto en Google Play.", "Ya en la App Store y en Google Play."),
        ("Ya en la App Store para iPhone y iPad; muy pronto en Android.", "Ya en la App Store y en Google Play, para iPhone, iPad y Android."),
        ("Ya está en la App Store para iPhone y iPad. La versión para Android llega muy pronto a Google Play. Sigue a @arial.gamer en Instagram o TikTok para enterarte.",
         "Ya está en la App Store para iPhone y iPad, y en Google Play para Android. Sigue a @arial.gamer en Instagram o TikTok para ver las novedades."),
        ("Nuevo en iPhone · pronto en Android", "Nuevo en iPhone y Android"),
        ("<b>Ya en la App Store</b>, para iPhone y iPad: el juego completo, sin anuncios y sin compras dentro de la app. Muy pronto en Google Play.",
         "<b>Ya en la App Store y en Google Play</b>, para iPhone, iPad y Android: el juego completo, sin anuncios y sin compras dentro de la app."),
    ],
    "de": [
        ("Jetzt im App Store; bald bei Google Play.", "Jetzt im App Store und bei Google Play."),
        ("Jetzt im App Store für iPhone und iPad; bald für Android.", "Jetzt im App Store und bei Google Play, für iPhone, iPad und Android."),
        ("Es ist im App Store für iPhone und iPad. Die Android-Version kommt bald zu Google Play. Folge @arial.gamer auf Instagram oder TikTok, um es zu erfahren.",
         "Es ist im App Store für iPhone und iPad und bei Google Play für Android. Folge @arial.gamer auf Instagram oder TikTok für Neuigkeiten."),
        ("Neu auf dem iPhone · bald auf Android", "Neu auf iPhone und Android"),
        ("<b>Jetzt im App Store</b>, für iPhone und iPad: das komplette Spiel, ohne Werbung und ohne In-App-Käufe. Bald auch bei Google Play.",
         "<b>Jetzt im App Store und bei Google Play</b>, für iPhone, iPad und Android: das komplette Spiel, ohne Werbung und ohne In-App-Käufe."),
    ],
    "fr": [
        ("Déjà sur l'App Store ; bientôt sur Google Play.", "Déjà sur l'App Store et Google Play."),
        ("Déjà sur l'App Store pour iPhone et iPad ; bientôt sur Android.", "Déjà sur l'App Store et Google Play, pour iPhone, iPad et Android."),
        ("Il est sur l'App Store pour iPhone et iPad. La version Android arrive bientôt sur Google Play. Suis @arial.gamer sur Instagram ou TikTok pour le savoir.",
         "Il est sur l'App Store pour iPhone et iPad, et sur Google Play pour Android. Suis @arial.gamer sur Instagram ou TikTok pour les nouveautés."),
        ("Nouveau sur iPhone · bientôt sur Android", "Nouveau sur iPhone et Android"),
        ("<b>Déjà sur l'App Store</b>, pour iPhone et iPad : le jeu complet, sans pub et sans achats intégrés. Bientôt sur Google Play.",
         "<b>Déjà sur l'App Store et Google Play</b>, pour iPhone, iPad et Android : le jeu complet, sans pub et sans achats intégrés."),
    ],
    "it": [
        ("Già su App Store; presto su Google Play.", "Già su App Store e Google Play."),
        ("Già su App Store per iPhone e iPad; presto su Android.", "Già su App Store e Google Play, per iPhone, iPad e Android."),
        ("È su App Store per iPhone e iPad. La versione Android arriva presto su Google Play. Segui @arial.gamer su Instagram o TikTok per saperlo.",
         "È su App Store per iPhone e iPad e su Google Play per Android. Segui @arial.gamer su Instagram o TikTok per le novità."),
        ("Nuovo su iPhone · presto su Android", "Nuovo su iPhone e Android"),
        ("<b>Già su App Store</b>, per iPhone e iPad: il gioco completo, senza pubblicità e senza acquisti in-app. Presto su Google Play.",
         "<b>Già su App Store e Google Play</b>, per iPhone, iPad e Android: il gioco completo, senza pubblicità e senza acquisti in-app."),
    ],
    "ja": [
        ("App Store で配信中、Google Play は近日公開。", "App Store と Google Play で配信中。"),
        ("iPhone・iPad 向けに App Store で配信中、Android は近日公開。", "App Store と Google Play で配信中（iPhone・iPad・Android）。"),
        ("iPhone・iPad 向けに App Store で配信中です。Android 版は近日 Google Play で公開予定。最新情報は Instagram か TikTok の @arial.gamer で。",
         "iPhone・iPad 向けに App Store、Android 向けに Google Play で配信中です。最新情報は Instagram か TikTok の @arial.gamer で。"),
        ("iPhone で配信開始・Android は近日", "iPhone・Android で配信開始"),
        ("<b>App Store で配信中</b>。iPhone と iPad 向けの完全版で、広告もアプリ内課金もありません。Google Play は近日公開。",
         "<b>App Store と Google Play で配信中</b>。iPhone・iPad・Android 向けの完全版で、広告もアプリ内課金もありません。"),
    ],
    "zh": [
        ("已登陆 App Store，即将登陆 Google Play。", "已登陆 App Store 和 Google Play。"),
        ("已登陆 App Store（iPhone 和 iPad），即将登陆 Android。", "已登陆 App Store 和 Google Play（iPhone、iPad 和 Android）。"),
        ("已登陆 App Store，支持 iPhone 和 iPad。Android 版即将登陆 Google Play。关注 Instagram 或 TikTok 上的 @arial.gamer 获取消息。",
         "已登陆 App Store（iPhone 和 iPad）和 Google Play（Android）。关注 Instagram 或 TikTok 上的 @arial.gamer 获取最新消息。"),
        ("已登陆 iPhone · Android 即将推出", "已登陆 iPhone 和 Android"),
        ("<b>已登陆 App Store</b>，支持 iPhone 和 iPad：完整游戏，无广告，无应用内购买。即将登陆 Google Play。",
         "<b>已登陆 App Store 和 Google Play</b>，支持 iPhone、iPad 和 Android：完整游戏，无广告，无应用内购买。"),
    ],
}


def ler(p): return p.read_bytes().decode("utf-8")
def gravar(p, s): p.write_bytes(s.encode("utf-8"))
def esc(t): return t.replace("'", "&#x27;")  # forma escapada usada em alguns atributos e respostas


def lang_de(p):
    rel = p.relative_to(RAIZ).parts
    return rel[0] if rel[0] in LANGS[1:] else "pt"


mudou = []

# 1) página do Golaço Total nos 8 idiomas
for lang in LANGS:
    arq = RAIZ / ("golaco/index.html" if lang == "pt" else f"{lang}/golaco/index.html")
    s = ler(arq); o = s
    for antes, depois in PAGINA[lang]:
        achou = False
        for a, d in {(antes, depois), (esc(antes), esc(depois))}:
            if a in s: s = s.replace(a, d); achou = True
        if not achou and depois not in s and esc(depois) not in s:
            sys.exit(f"{arq}: não achei: {antes[:70]}")
    s = re.sub(r'<span class="store outline wait"><svg><use href="#i-play"/></svg><span><small>[^<]*</small><strong>Google Play</strong></span></span>',
               f'<a class="store" href="{PLAY}" target="_blank" rel="noopener"><svg><use href="#i-play"/></svg><span><small>{BOTAO[lang]}</small><strong>Google Play</strong></span></a>', s)
    if PLAY not in s.split('class="store"', 1)[-1]: sys.exit(f"{arq}: botão do Google Play")
    # dados para buscadores: Android no app do Golaço (troca só as linhas, sem reescrever o bloco)
    def no_golaco(m):
        t = m.group(0)
        t = t.replace('"operatingSystem": "iOS",', '"operatingSystem": "iOS, Android",')
        t = re.sub(r'("(?:installUrl|downloadUrl|sameAs)": \[(\r?\n)(\s*)"https://apps\.apple\.com/[^"]*id6839199363")(\r?\n)',
                   lambda x: x.group(1) + ',' + x.group(2) + x.group(3) + '"' + PLAY + '"' + x.group(4) if PLAY not in t else x.group(0), t)
        return t
    s = re.sub(r'\{\r?\n\s*"@type": \[\r?\n\s*"MobileApplication",.*?"name": "Golaço Total",', no_golaco, s, count=1, flags=re.S)
    for bloco in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S): json.loads(bloco)
    if '"iOS, Android"' not in s: sys.exit(f"{arq}: operatingSystem")
    if s != o: gravar(arq, s); mudou.append(arq)

# 2) cartões "outros jogos" e tabela "Onde jogar", em todas as páginas
for arq in sorted(RAIZ.rglob("*.html")):
    if "_paginas" in arq.parts: continue
    lang = lang_de(arq); s = ler(arq); o = s
    a, d = CARTAO[lang]
    s = s.replace(f"<b>Golaço Total</b>{a} · ", f"<b>Golaço Total</b>{d} · ")
    a, d = ONDE[lang]
    s = re.sub(r'(golaco/">Golaço Total</a></td><td class="pr">[^<]*</td><td class="pf">)' + re.escape(a), lambda m: m.group(1) + d, s)
    # cartão da home: ícone do Google Play ao lado do da App Store
    s = re.sub(r'(id="golaco".*?<span class="lojas"><a href="https://apps\.apple\.com/[^"]*id6839199363"[^>]*><svg><use href="#i-apple"/></svg></a>)(</span>)',
               lambda m: m.group(1) + (f'<a href="{PLAY}" target="_blank" rel="noopener" aria-label="Google Play"><svg><use href="#i-play"/></svg></a>' if PLAY not in m.group(0) else "") + m.group(2),
               s, count=1, flags=re.S)
    if s != o: gravar(arq, s); mudou.append(arq)

# 3) /baixar
arq = RAIZ / "baixar/index.html"; s = ler(arq); o = s
s = s.replace('<span class="loja and breve">Android em breve</span></div>',
              f'<a class="loja and" href="{PLAY}">Google Play</a></div>', 1) if "id6839199363" in s else s
if s != o: gravar(arq, s); mudou.append(arq)

# 4) llms.txt
arq = RAIZ / "llms.txt"; s = ler(arq); o = s
s = s.replace("On the App Store for iPhone and iPad; coming soon to Android (paid, no in-app purchases).",
              "On the App Store and Google Play, for iPhone, iPad and Android (paid, no in-app purchases).")
if s != o: gravar(arq, s); mudou.append(arq)

# 5) sitemap: data das páginas do Golaço
arq = RAIZ / "sitemap.xml"; s = ler(arq); o = s
s = re.sub(r'(<loc>https://arialgamer\.com\.br/(?:[a-z]{2}/)?golaco/</loc><lastmod>)[^<]*', r'\g<1>2026-12-02', s)
if s != o: gravar(arq, s); mudou.append(arq)

print(len(set(mudou)), "arquivos mudaram")
