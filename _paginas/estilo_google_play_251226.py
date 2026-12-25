# Estilo e Moda Arial saiu no Google Play (25/12/2026, pedido do dono): troca o "em breve" da Google pelo botão e pelo link
# nos 8 idiomas. A App Store continua "em breve" (a página da Apple ainda não existe em 25/12).
# Mexe em: página do jogo (textos, botões, perguntas e dados para buscadores), cartão e tabela da home, "outros jogos" de todas
# as páginas, kit de imprensa, /baixar/, llms.txt e sitemap. Pode rodar de novo (não duplica).
# Nos outros idiomas o preço em reais sai do texto, como no Xodó: a loja mostra o preço na moeda de cada país.
# Quando a Apple liberar: trocar o "em breve" da App Store do mesmo jeito.    python _paginas/estilo_google_play_251226.py
import glob, io, os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HOJE = '2026-12-25'
PLAY = 'https://play.google.com/store/apps/details?id=com.arial.estilo'
NOME = 'Estilo e Moda Arial'
mudadas = []

# pagina: (de, para, vezes); botao: rótulo do botão da Google e do "em breve" da Apple (iguais aos do Finanças)
L = {
 'pt': dict(dir='', hl='', kit='imprensa/',
  pagina=[('Em breve na App Store e no Google Play. Sem anúncios.', 'Já no Google Play para Android; em breve na App Store. Sem anúncios.', 2),
          ('Em breve para iPhone e Android, sem anúncios.', 'Já no Android, em breve no iPhone, sem anúncios.', 1),
          ('Em breve, para iPhone e iPad na App Store e para Android no Google Play, por R$ 2,90.', 'Já saiu para Android no Google Play, por R$ 2,90. A versão para iPhone e iPad chega em breve à App Store.', 2),
          ('<b>Em breve na App Store e no Google Play</b>, para iPhone, iPad e Android, por R$ 2,90: jogo completo, sem anúncios e sem compras dentro do app.', '<b>Já no Google Play</b>, para Android, por R$ 2,90: jogo completo, sem anúncios e sem compras dentro do app. Em breve também no iPhone e no iPad.', 1)],
  botao=('Disponível no', 'Em breve na'),
  tabela=('iPhone, iPad e Android. Em breve nas lojas.', 'Android (Google Play). Em breve no iPhone e iPad.'),
  outros=('Em breve', 'Já no Android'),
  imprensa=[('e, em breve, ' + NOME, 'e ' + NOME, 2), ('Em breve nas lojas: ' + NOME, 'Já no Android e em breve no iPhone: ' + NOME, 1),
            ('<dt>Em breve</dt><dd>' + NOME + ' (iPhone e Android)</dd>', '<dt>Novo jogo</dt><dd>' + NOME + ' (Android; iPhone em breve)</dd>', 1),
            ('Em breve no iPhone e no Android</p>', 'Já no Android, em breve no iPhone</p>', 1),
            ('Em breve na App Store para iPhone e iPad e no Google Play.', 'Já no Google Play; em breve na App Store para iPhone e iPad.', 1),
            ('<dd>iPhone, Android (em breve)</dd>', '<dd>Android (iPhone em breve)</dd>', 1)]),
 'en': dict(dir='en/', hl='en', kit='press/',
  pagina=[('Coming soon to the App Store and Google Play. No ads.', 'Out now on Google Play for Android; coming soon to the App Store. No ads.', 2),
          ('Coming soon to iPhone and Android, no ads.', 'Out now on Android, coming soon to iPhone, no ads.', 1),
          ('Soon, for iPhone and iPad on the App Store and for Android on Google Play, for R$ 2.90.', 'It’s out now for Android on Google Play. The iPhone and iPad version is coming soon to the App Store.', 2),
          ('<b>Coming soon to the App Store and Google Play</b>, for iPhone, iPad and Android, for R$ 2.90: the full game, no ads and no in-app purchases.', '<b>Out now on Google Play</b>, for Android: the full game, no ads and no in-app purchases. Coming soon to iPhone and iPad.', 1)],
  botao=('Get it on', 'Coming soon on'),
  tabela=('iPhone, iPad and Android. Coming soon to the stores.', 'Android (Google Play). Coming soon to iPhone and iPad.'),
  outros=('Coming soon', 'Now on Android'),
  imprensa=[('and, coming soon, ' + NOME, 'and ' + NOME, 2), ('Coming soon to the stores: ' + NOME, 'Out now on Android and coming soon to iPhone: ' + NOME, 1),
            ('<dt>Coming soon</dt><dd>' + NOME + ' (iPhone and Android)</dd>', '<dt>New game</dt><dd>' + NOME + ' (Android; iPhone coming soon)</dd>', 1),
            ('Coming soon to iPhone and Android</p>', 'Out now on Android, coming soon to iPhone</p>', 1),
            ('Coming soon to the App Store for iPhone and iPad and to Google Play for Android.', 'Out now on Google Play for Android; coming soon to the App Store for iPhone and iPad.', 1),
            ('<dd>iPhone, Android (coming soon)</dd>', '<dd>Android (iPhone coming soon)</dd>', 1)]),
 'es': dict(dir='es/', hl='es', kit='es/press/',
  pagina=[('Muy pronto en la App Store y en Google Play. Sin anuncios.', 'Ya en Google Play para Android; muy pronto en la App Store. Sin anuncios.', 2),
          ('Muy pronto en iPhone y Android, sin anuncios.', 'Ya en Android, muy pronto en iPhone, sin anuncios.', 1),
          ('Muy pronto, para iPhone y iPad en la App Store y para Android en Google Play, por R$ 2,90.', 'Ya salió para Android en Google Play. La versión para iPhone y iPad llegará pronto a la App Store.', 2),
          ('<b>Muy pronto en la App Store y en Google Play</b>, para iPhone, iPad y Android, por R$ 2,90: juego completo, sin anuncios y sin compras dentro de la app.', '<b>Ya en Google Play</b>, para Android: juego completo, sin anuncios y sin compras dentro de la app. Muy pronto también en iPhone y iPad.', 1)],
  botao=('Disponible en', 'Muy pronto en'),
  tabela=('iPhone, iPad y Android. Muy pronto en las tiendas.', 'Android (Google Play). Muy pronto en iPhone y iPad.'),
  outros=('Muy pronto', 'Ya en Android'),
  imprensa=[('y, muy pronto, ' + NOME, 'y ' + NOME, 2), ('Muy pronto en las tiendas: ' + NOME, 'Ya en Android y muy pronto en iPhone: ' + NOME, 1),
            ('<dt>Muy pronto</dt><dd>' + NOME + ' (iPhone y Android)</dd>', '<dt>Juego nuevo</dt><dd>' + NOME + ' (Android; iPhone muy pronto)</dd>', 1),
            ('Muy pronto en iPhone y Android</p>', 'Ya en Android, muy pronto en iPhone</p>', 1),
            ('Muy pronto en la App Store para iPhone y iPad y en Google Play.', 'Ya en Google Play; muy pronto en la App Store para iPhone y iPad.', 1),
            ('<dd>iPhone, Android (muy pronto)</dd>', '<dd>Android (iPhone muy pronto)</dd>', 1)]),
 'de': dict(dir='de/', hl='de', kit='de/press/',
  pagina=[('Bald im App Store und bei Google Play. Ohne Werbung.', 'Jetzt bei Google Play für Android, bald im App Store. Ohne Werbung.', 2),
          ('Bald für iPhone und Android, ohne Werbung.', 'Jetzt für Android, bald für iPhone, ohne Werbung.', 1),
          ('Bald, für iPhone und iPad im App Store und für Android bei Google Play, für R$ 2,90.', 'Es ist jetzt für Android bei Google Play erhältlich. Die Version für iPhone und iPad kommt bald in den App Store.', 2),
          ('<b>Bald im App Store und bei Google Play</b>, für iPhone, iPad und Android, für R$ 2,90: vollständiges Spiel, ohne Werbung und ohne In-App-Käufe.', '<b>Jetzt bei Google Play</b>, für Android: vollständiges Spiel, ohne Werbung und ohne In-App-Käufe. Bald auch für iPhone und iPad.', 1)],
  botao=('Jetzt bei', 'Bald im'),
  tabela=('iPhone, iPad und Android. Bald in den Stores.', 'Android (Google Play). Bald für iPhone und iPad.'),
  outros=('Bald', 'Jetzt für Android'),
  imprensa=[('und demnächst ' + NOME, 'und ' + NOME, 2), ('Demnächst in den Stores: ' + NOME, 'Jetzt für Android und bald für iPhone: ' + NOME, 1),
            ('<dt>Demnächst</dt><dd>' + NOME + ' (iPhone und Android)</dd>', '<dt>Neues Spiel</dt><dd>' + NOME + ' (Android; iPhone bald)</dd>', 1),
            ('Bald für iPhone und Android</p>', 'Jetzt für Android, bald für iPhone</p>', 1),
            ('Bald im App Store für iPhone und iPad und bei Google Play.', 'Jetzt bei Google Play; bald im App Store für iPhone und iPad.', 1),
            ('<dd>iPhone, Android (bald)</dd>', '<dd>Android (iPhone bald)</dd>', 1)]),
 'fr': dict(dir='fr/', hl='fr', kit='fr/press/',
  pagina=[("Bientôt sur l'App Store et Google Play. Sans pub.", "Déjà sur Google Play pour Android ; bientôt sur l'App Store. Sans pub.", 2),
          ('Bientôt sur iPhone et Android, sans pub.', 'Déjà sur Android, bientôt sur iPhone, sans pub.', 1),
          ("Bientôt, pour iPhone et iPad sur l'App Store et pour Android sur Google Play, à R$ 2,90.", "Il est déjà sorti pour Android sur Google Play. La version iPhone et iPad arrive bientôt sur l'App Store.", 2),
          ("<b>Bientôt sur l'App Store et Google Play</b>, pour iPhone, iPad et Android, à R$ 2,90 : jeu complet, sans pub et sans achats intégrés.", '<b>Déjà sur Google Play</b>, pour Android : jeu complet, sans pub et sans achats intégrés. Bientôt aussi sur iPhone et iPad.', 1)],
  botao=('Disponible sur', 'Bientôt sur l’'),
  tabela=('iPhone, iPad et Android. Bientôt dans les stores.', 'Android (Google Play). Bientôt sur iPhone et iPad.'),
  outros=('Bientôt', 'Déjà sur Android'),
  imprensa=[('et, bientôt, ' + NOME, 'et ' + NOME, 2), ('Bientôt disponible : ' + NOME, 'Déjà sur Android et bientôt sur iPhone : ' + NOME, 1),
            ('<dt>Bientôt</dt><dd>' + NOME + ' (iPhone et Android)</dd>', '<dt>Nouveau jeu</dt><dd>' + NOME + ' (Android ; iPhone bientôt)</dd>', 1),
            ('Bientôt sur iPhone et Android</p>', 'Déjà sur Android, bientôt sur iPhone</p>', 1),
            ('Bientôt sur l’App Store pour iPhone et iPad et sur Google Play.', 'Déjà sur Google Play ; bientôt sur l’App Store pour iPhone et iPad.', 1),
            ('<dd>iPhone, Android (bientôt)</dd>', '<dd>Android (iPhone bientôt)</dd>', 1)]),
 'it': dict(dir='it/', hl='it', kit='it/press/',
  pagina=[('Presto su App Store e Google Play. Senza pubblicità.', 'Già su Google Play per Android; presto su App Store. Senza pubblicità.', 2),
          ('Presto su iPhone e Android, senza pubblicità.', 'Già su Android, presto su iPhone, senza pubblicità.', 1),
          ('Presto, per iPhone e iPad su App Store e per Android su Google Play, a R$ 2,90.', 'È già uscito per Android su Google Play. La versione per iPhone e iPad arriva presto su App Store.', 2),
          ('<b>Presto su App Store e Google Play</b>, per iPhone, iPad e Android, a R$ 2,90: gioco completo, senza pubblicità e senza acquisti in-app.', '<b>Già su Google Play</b>, per Android: gioco completo, senza pubblicità e senza acquisti in-app. Presto anche su iPhone e iPad.', 1)],
  botao=('Disponibile su', 'Presto su'),
  tabela=('iPhone, iPad e Android. Presto negli store.', 'Android (Google Play). Presto su iPhone e iPad.'),
  outros=('Presto', 'Già su Android'),
  imprensa=[('e, presto, ' + NOME, 'ed ' + NOME, 2), ('Presto negli store: ' + NOME, 'Già su Android e presto su iPhone: ' + NOME, 1),
            ('<dt>In arrivo</dt><dd>' + NOME + ' (iPhone e Android)</dd>', '<dt>Nuovo gioco</dt><dd>' + NOME + ' (Android; iPhone presto)</dd>', 1),
            ('Presto su iPhone e Android</p>', 'Già su Android, presto su iPhone</p>', 1),
            ('Presto sull’App Store per iPhone e iPad e su Google Play.', 'Già su Google Play; presto sull’App Store per iPhone e iPad.', 1),
            ('<dd>iPhone, Android (presto)</dd>', '<dd>Android (iPhone presto)</dd>', 1)]),
 'ja': dict(dir='ja/', hl='ja', kit='ja/press/',
  pagina=[('App Store と Google Play で近日公開。広告なし。', 'Android 版は Google Play で配信中、iPhone 版は App Store で近日公開。広告なし。', 2),
          ('iPhone と Android で近日公開、広告なし。', 'Android で配信中、iPhone 版は近日公開、広告なし。', 1),
          ('近日公開です。iPhone・iPad は App Store、Android は Google Play で、R$ 2,90 です。', 'Android 版は Google Play で配信中です。iPhone・iPad 版はまもなく App Store に登場します。', 2),
          ('<b>App Store と Google Play で近日公開</b>。iPhone・iPad・Android 向け、R$ 2,90（買い切り）：完全版、広告なし、アプリ内課金なし。', '<b>Google Play で配信中</b>。Android 向け（買い切り）：完全版、広告なし、アプリ内課金なし。iPhone・iPad 版は近日公開。', 1)],
  botao=('入手先', '近日公開'),
  tabela=('iPhone・iPad・Android。ストアで近日公開。', 'Android（Google Play）。iPhone・iPad 版は近日公開。'),
  outros=('近日公開', 'Android で配信中'),
  imprensa=[('、近日公開の ' + NOME, '、' + NOME, 2), ('近日公開：3〜10歳向けのファッションゲーム ' + NOME + '。', 'Android で配信中、iPhone 版は近日公開：3〜10歳向けのファッションゲーム ' + NOME + '。', 1),
            ('<dt>近日公開</dt><dd>' + NOME + '（iPhone と Android）</dd>', '<dt>新作</dt><dd>' + NOME + '（Android、iPhone は近日公開）</dd>', 1),
            ('iPhone と Android で近日公開</p>', 'Android で配信中、iPhone 版は近日公開</p>', 1),
            ('iPhone・iPad 向け App Store と Google Play で近日公開。', 'Google Play で配信中。iPhone・iPad 版は App Store で近日公開。', 1),
            ('<dd>iPhone、Android（近日公開）</dd>', '<dd>Android（iPhone は近日公開）</dd>', 1)]),
 'zh': dict(dir='zh/', hl='zh-CN', kit='zh/press/',
  pagina=[('即将登陆 App Store 和 Google Play。无广告。', 'Android 版已上架 Google Play，iPhone 版即将登陆 App Store。无广告。', 2),
          ('即将登陆 iPhone 和 Android，无广告。', 'Android 版已上架，iPhone 版即将推出，无广告。', 1),
          ('即将上线：iPhone 和 iPad 在 App Store，Android 在 Google Play，价格 R$ 2,90。', 'Android 版已在 Google Play 上架。iPhone 和 iPad 版即将登陆 App Store。', 2),
          ('<b>即将登陆 App Store 和 Google Play</b>，支持 iPhone、iPad 和 Android，价格 R$ 2,90（一次性购买）：完整游戏，无广告，无应用内购买。', '<b>已登陆 Google Play</b>，支持 Android（一次性购买）：完整游戏，无广告，无应用内购买。iPhone 和 iPad 版即将推出。', 1)],
  botao=('获取于', '即将登陆'),
  tabela=('iPhone、iPad 和 Android。即将上架。', 'Android（Google Play）。iPhone 和 iPad 版即将推出。'),
  outros=('即将上线', '已上架 Android'),
  imprensa=[('以及即将推出的 ' + NOME, '以及 ' + NOME, 2), ('即将推出：' + NOME, 'Android 版已上架，iPhone 版即将推出：' + NOME, 1),
            ('<dt>即将推出</dt><dd>' + NOME + '（iPhone 和 Android）</dd>', '<dt>新作</dt><dd>' + NOME + '（Android，iPhone 即将推出）</dd>', 1),
            ('即将登陆 iPhone 和 Android</p>', '已上架 Android，iPhone 版即将推出</p>', 1),
            ('即将登陆 App Store（iPhone 和 iPad）及 Google Play。', 'Android 版已上架 Google Play；iPhone 和 iPad 版即将登陆 App Store。', 1),
            ('<dd>iPhone、Android（即将推出）</dd>', '<dd>Android（iPhone 即将推出）</dd>', 1)]),
}


def ler(f): return io.open(f, encoding='utf-8', newline='').read()


def gravar(f, antes, t):
    if t != antes:
        io.open(f, 'w', encoding='utf-8', newline='').write(t); mudadas.append(f)


def troca(t, de, para, vezes, onde):
    n = t.count(de)
    if para in t and (n == 0 or de in para): return t       # já trocado
    assert n == vezes, f'{onde}: "{de}" aparece {n}x, esperava {vezes}x'
    return t.replace(de, para)


for lg, x in L.items():
    url = PLAY + (f'&amp;hl={x["hl"]}' if x['hl'] else '')

    # 1) página do jogo
    f = x['dir'] + 'estilo-moda-arial/index.html'; a = t = ler(f)
    for de, para, n in x['pagina']: t = troca(t, de, para, n, f)
    t = troca(t, '"availability": "https://schema.org/PreOrder"', '"availability": "https://schema.org/InStock"', 1, f)
    t = troca(t, '   "operatingSystem": "iOS, Android",\n',
              f'   "operatingSystem": "Android",\n   "installUrl": [\n    "{PLAY}"\n   ],\n   "sameAs": [\n    "{PLAY}"\n   ],\n', 1, f)
    disp, breve = x['botao']
    maca = f'          <span class="store outline wait"><svg><use href="#i-apple"/></svg><span><small>{breve}</small><strong>App Store</strong></span></span>\n'
    t = troca(t, maca + maca.replace('#i-apple', '#i-play').replace('App Store', 'Google Play'),
              f'          <a class="store" href="{url}" target="_blank" rel="noopener"><svg><use href="#i-play"/></svg><span><small>{disp}</small><strong>Google Play</strong></span></a>\n' + maca, 1, f)
    gravar(f, a, t)

    # 2) home: ícone da loja no cartão e linha da tabela
    f = x['dir'] + 'index.html'; a = t = ler(f)
    i = t.index('id="estilo"'); j = t.index('</article>', i)
    cartao, n = re.subn(r'<span class="breve"[^>]*><svg><use href="#i-play"/></svg></span>',
                        f'<a href="{url}" target="_blank" rel="noopener" aria-label="Google Play"><svg><use href="#i-play"/></svg></a>', t[i:j])
    assert n == 1 or PLAY in cartao, f
    t = t[:i] + cartao + t[j:]
    t = troca(t, *x['tabela'], 1, f)
    gravar(f, a, t)

    # 3) kit de imprensa: textos e botão
    f = x['kit'] + 'index.html'; a = t = ler(f)
    for de, para, n in x['imprensa']: t = troca(t, de, para, n, f)
    if PLAY not in t:
        t, n = re.subn(r'(<div class="pk-acts"><a class="btn primary" href="[^"]*estilo-moda-arial/">[^<]*</a>)(</div>)',
                       lambda m: m.group(1) + f' <a class="btn ghost" href="{PLAY}&amp;hl={x["hl"] or "pt-BR"}" target="_blank" rel="noopener">Google Play</a>' + m.group(2), t)
        assert n == 1, f
    gravar(f, a, t)

# 4) "outros jogos" no fim de cada página
for lg, x in L.items():
    de, para = x['outros']
    for f in sorted(glob.glob(x['dir'] + '**/index.html', recursive=True)):
        f = f.replace(os.sep, '/')
        if lg == 'pt' and f.split('/')[0] in ('en', 'es', 'de', 'fr', 'it', 'ja', 'zh'): continue
        a = ler(f); gravar(f, a, a.replace(f'<b>{NOME}</b>{de} · ', f'<b>{NOME}</b>{para} · '))

# 5) página Baixar: linha logo depois do Xodó, como no site
f = 'baixar/index.html'; a = t = ler(f)
if PLAY not in t:
    t = troca(t, 'Xodó, Esconde-Esconde', f'Xodó, {NOME}, Esconde-Esconde', 2, f)
    t, n = re.subn(r'(  <div class="app"><img src="/xodo\.png".*?</div>\r?\n)', lambda m: m.group(1) +
                   f'  <div class="app"><img src="/estilo.png" alt=""><b>{NOME}</b><a class="loja and" href="{PLAY}">Google Play</a><span class="loja ios breve">App Store: em breve</span></div>\n', t)
    assert n == 1, f
gravar(f, a, t)

# 6) llms.txt e datas do sitemap
f = 'llms.txt'; a = ler(f)
gravar(f, a, troca(a, 'No ads. Coming soon to iPhone and Android.', 'No ads. On Google Play for Android; coming soon to the App Store.', 1, f))
f = 'sitemap.xml'; a = t = ler(f)
for p in mudadas:
    if p.endswith('index.html'):
        t = re.sub(r'(<loc>https://arialgamer\.com\.br/' + re.escape(p[:-10]) + r'</loc><lastmod>)[\d-]+', r'\g<1>' + HOJE, t)
gravar(f, a, t)
print(len(mudadas), 'arquivos mudados')
