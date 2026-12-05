# 05/12/2026: o Deicida passou a vender só o jogo completo (R$ 49,99 / US$ 9,99); prólogo e Sobek seguem grátis.
import re, sys, os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))

def rd(f): return open(f, encoding='utf-8', newline='').read()
def wr(f, s): open(f, 'w', encoding='utf-8', newline='').write(s)

L = {}
L['pt'] = dict(
  pre='', press='imprensa/index.html',
  faq_old='Baixar é grátis, e o prólogo e a primeira fase do Egito (até derrotar Sobek) são de graça. Cada capítulo custa R$ 9,99, em compra única dentro do jogo, e o Passe Deicida libera os 11 capítulos por R$ 69,99. Sem assinatura, sem anúncios e sem energia.',
  faq='Baixar é grátis, e o prólogo e a primeira fase do Egito (até derrotar Sobek) são de graça. O jogo completo, com as 11 mitologias (110 fases e 121 deuses), custa R$ 49,99 numa compra única dentro do jogo. Sem assinatura, sem anúncios e sem energia.',
  more=[('Grátis: o prólogo e a primeira fase do Egito, até derrotar Sobek. Os outros capítulos são liberados por compra dentro do jogo: R$ 9,99 cada, ou todos no Passe Deicida por R$ 69,99.',
         'Grátis: o prólogo e a primeira fase do Egito, até derrotar Sobek. O jogo completo, com as 11 mitologias, sai por R$ 49,99 numa compra única dentro do jogo.'),
        ('Grátis: o prólogo e a luta contra Sobek. Cada capítulo é uma compra única de R$ 9,99, ou todos pelo Passe Deicida.',
         'Grátis: o prólogo e a luta contra Sobek. O jogo completo, com as 11 mitologias, é uma compra única de R$ 49,99.')],
  home_old='Grátis: prólogo e fase 1 (Sobek). Capítulos a R$ 9,99 cada, ou o Passe Deicida (11 capítulos) por R$ 69,99.',
  home='Grátis: prólogo e fase 1 (Sobek). Jogo completo, com as 11 mitologias, por R$ 49,99 em compra única.',
  rows=('Grátis', 'O prólogo e a fase 1 do Egito, até derrotar Sobek, o primeiro chefe', 'R$&nbsp;0',
        'Deicida: jogo completo', 'As 11 mitologias: egípcia, mesopotâmica, asteca, maia, inca, celta, eslava, finlandesa, romana, nórdica e grega. São 110 fases, 121 deuses e todos os poderes', 'R$&nbsp;49,99'),
  steps=['No mapa das fases, toque numa fase marcada com <b>Comprar</b>.', 'Toque em <b>Deicida: jogo completo</b>.',
         'Confirme o pagamento na App Store ou no Google Play. O jogo todo fica liberado na hora.',
         'As mitologias são jogadas em ordem: para chegar à Mesopotâmia, vença o Egito.',
         'Trocou de aparelho? Toque em <b>Restaurar compra</b> na mesma tela.'])
L['en'] = dict(
  pre='en/', press='press/index.html',
  faq_old='The download is free, and the prologue and the first level of Egypt (up to defeating Sobek) cost nothing. Each chapter costs US$ 1.99 as a one-time in-game purchase, and the Deicida Pass unlocks all 11 chapters for US$ 13.99. No subscription, no ads and no energy.',
  faq='The download is free, and the prologue and the first level of Egypt (up to defeating Sobek) cost nothing. The full game, with all 11 mythologies (110 levels and 121 gods), costs US$ 9.99 as a one-time in-game purchase. The store shows the price in your currency. No subscription, no ads and no energy.',
  more=[('Free: the prologue and the first level of Egypt, up to defeating Sobek. The other chapters are unlocked with an in-game purchase: US$ 1.99 each, or all of them with the Deicida Pass for US$ 13.99.',
         'Free: the prologue and the first level of Egypt, up to defeating Sobek. The full game, with all 11 mythologies, is a one-time in-game purchase of US$ 9.99.'),
        ('Free: the prologue and the fight against Sobek. Each chapter is a one-time purchase of US$ 1.99, or get them all with the Deicida Pass.',
         'Free: the prologue and the fight against Sobek. The full game, with all 11 mythologies, is a one-time purchase of US$ 9.99.')],
  home_old='Free: prologue and level 1 (Sobek). Chapters US$ 1.99 each, or the Deicida Pass (11 chapters) for US$ 13.99.',
  home='Free: prologue and level 1 (Sobek). The full game, with all 11 mythologies, is a one-time purchase of US$ 9.99.',
  rows=('Free', 'The prologue and level 1 of Egypt, up to defeating Sobek, the first boss', 'US$&nbsp;0',
        'Deicida: full game', 'All 11 mythologies: Egyptian, Mesopotamian, Aztec, Maya, Inca, Celtic, Slavic, Finnish, Roman, Norse and Greek. 110 levels, 121 gods and every power', 'US$&nbsp;9.99'),
  steps=['On the level map, tap a level marked <b>Buy</b>.', 'Tap <b>Deicida: full game</b>.',
         'Confirm the payment on the App Store or Google Play. The whole game unlocks right away.',
         'Mythologies are played in order: to reach Mesopotamia, beat Egypt.',
         'New device? Tap <b>Restore purchase</b> on the same screen.'])
L['es'] = dict(
  pre='es/',
  faq_old='La descarga es gratis, y el prólogo y la primera fase de Egipto (hasta derrotar a Sobek) no cuestan nada. Cada capítulo es una compra única dentro del juego (precio de referencia: US$ 1,99), y el Pase Deicida desbloquea los 11 capítulos (US$ 13,99). La tienda muestra el precio en tu moneda. Sin suscripción, sin anuncios y sin energía.',
  faq='La descarga es gratis, y el prólogo y la primera fase de Egipto (hasta derrotar a Sobek) no cuestan nada. El juego completo, con las 11 mitologías (110 fases y 121 dioses), es una compra única dentro del juego (precio de referencia: US$ 9,99). La tienda muestra el precio en tu moneda. Sin suscripción, sin anuncios y sin energía.',
  more=[],
  home_old='Gratis: prólogo y fase 1 (Sobek). Capítulos por separado (US$ 1,99 cada uno) o el Pase Deicida con los 11 (US$ 13,99).',
  home='Gratis: prólogo y fase 1 (Sobek). Juego completo, con las 11 mitologías, en una compra única (US$ 9,99).',
  rows=('Gratis', 'El prólogo y la fase 1 de Egipto, hasta derrotar a Sobek, el primer jefe', 'US$&nbsp;0',
        'Deicida: juego completo', 'Las 11 mitologías: egipcia, mesopotámica, azteca, maya, inca, celta, eslava, finlandesa, romana, nórdica y griega. 110 fases, 121 dioses y todos los poderes', 'US$&nbsp;9,99'),
  steps=['En el mapa de fases, toca una fase marcada con <b>Comprar</b>.', 'Toca <b>Deicida: juego completo</b>.',
         'Confirma el pago en la App Store o en Google Play. Todo el juego se desbloquea al momento.',
         'Las mitologías se juegan en orden: para llegar a Mesopotamia, vence a Egipto.',
         '¿Cambiaste de dispositivo? Toca <b>Restaurar compra</b> en la misma pantalla.'])
L['fr'] = dict(
  pre='fr/',
  faq_old='Le téléchargement est gratuit, et le prologue et le premier niveau de l’Égypte (jusqu’à vaincre Sobek) ne coûtent rien. Chaque chapitre est un achat unique dans le jeu (prix de référence : 1,99 $ US), et le Pass Deicida débloque les 11 chapitres (13,99 $ US). La boutique affiche le prix dans votre monnaie. Sans abonnement, sans pub et sans énergie.',
  faq='Le téléchargement est gratuit, et le prologue et le premier niveau de l’Égypte (jusqu’à vaincre Sobek) ne coûtent rien. Le jeu complet, avec les 11 mythologies (110 niveaux et 121 dieux), est un achat unique dans le jeu (prix de référence : 9,99 $ US). La boutique affiche le prix dans votre monnaie. Sans abonnement, sans pub et sans énergie.',
  more=[],
  home_old='Gratuit : prologue et niveau 1 (Sobek). Chapitres à l’unité (1,99 $ US chacun) ou le Pass Deicida avec les 11 (13,99 $ US).',
  home='Gratuit : prologue et niveau 1 (Sobek). Le jeu complet, avec les 11 mythologies, en achat unique (9,99 $ US).',
  rows=('Gratuit', 'Le prologue et le niveau 1 de l’Égypte, jusqu’à vaincre Sobek, le premier boss', '0&nbsp;$ US',
        'Deicida : jeu complet', 'Les 11 mythologies : égyptienne, mésopotamienne, aztèque, maya, inca, celte, slave, finlandaise, romaine, nordique et grecque. 110 niveaux, 121 dieux et tous les pouvoirs', '9,99&nbsp;$ US'),
  steps=['Sur la carte des niveaux, touchez un niveau marqué <b>Acheter</b>.', 'Touchez <b>Deicida : jeu complet</b>.',
         'Confirmez le paiement sur l’App Store ou Google Play. Tout le jeu se débloque tout de suite.',
         'Les mythologies se jouent dans l’ordre : pour atteindre la Mésopotamie, battez l’Égypte.',
         'Nouvel appareil ? Touchez <b>Restaurer l’achat</b> sur le même écran.'])
L['de'] = dict(
  pre='de/',
  faq_old='Der Download ist kostenlos, und der Prolog und das erste Level in Ägypten (bis zum Sieg über Sobek) kosten nichts. Jedes Kapitel ist ein einmaliger Kauf im Spiel (Richtpreis 1,99 US$), und der Deicida-Pass schaltet alle 11 Kapitel frei (13,99 US$). Der Store zeigt den Preis in deiner Währung. Kein Abo, keine Werbung, keine Energie.',
  faq='Der Download ist kostenlos, und der Prolog und das erste Level in Ägypten (bis zum Sieg über Sobek) kosten nichts. Die Vollversion mit allen 11 Mythologien (110 Level und 121 Götter) ist ein einmaliger Kauf im Spiel (Richtpreis 9,99 US$). Der Store zeigt den Preis in deiner Währung. Kein Abo, keine Werbung, keine Energie.',
  more=[],
  home_old='Kostenlos: Prolog und Level 1 (Sobek). Kapitel einzeln (je 1,99 US$) oder der Deicida-Pass mit allen 11 (13,99 US$).',
  home='Kostenlos: Prolog und Level 1 (Sobek). Die Vollversion mit allen 11 Mythologien als einmaliger Kauf (9,99 US$).',
  rows=('Kostenlos', 'Der Prolog und Level 1 in Ägypten, bis zum Sieg über Sobek, den ersten Boss', '0&nbsp;US$',
        'Deicida: Vollversion', 'Alle 11 Mythologien: ägyptisch, mesopotamisch, aztekisch, Maya, Inka, keltisch, slawisch, finnisch, römisch, nordisch und griechisch. 110 Level, 121 Götter und alle Kräfte', '9,99&nbsp;US$'),
  steps=['Tippe auf der Levelkarte auf ein Level mit <b>Kaufen</b>.', 'Tippe auf <b>Deicida: Vollversion</b>.',
         'Bestätige die Zahlung im App Store oder bei Google Play. Das ganze Spiel ist sofort freigeschaltet.',
         'Die Mythologien werden der Reihe nach gespielt: Um Mesopotamien zu erreichen, besiege Ägypten.',
         'Neues Gerät? Tippe auf demselben Bildschirm auf <b>Kauf wiederherstellen</b>.'])
L['it'] = dict(
  pre='it/',
  faq_old='Il download è gratis, e il prologo e il primo livello dell’Egitto (fino a sconfiggere Sobek) non costano nulla. Ogni capitolo è un acquisto unico nel gioco (prezzo di riferimento: 1,99 US$), e il Pass Deicida sblocca tutti gli 11 capitoli (13,99 US$). Lo store mostra il prezzo nella tua valuta. Niente abbonamento, niente pubblicità e niente energia.',
  faq='Il download è gratis, e il prologo e il primo livello dell’Egitto (fino a sconfiggere Sobek) non costano nulla. Il gioco completo, con tutte le 11 mitologie (110 livelli e 121 dèi), è un acquisto unico nel gioco (prezzo di riferimento: 9,99 US$). Lo store mostra il prezzo nella tua valuta. Niente abbonamento, niente pubblicità e niente energia.',
  more=[],
  home_old='Gratis: prologo e livello 1 (Sobek). Capitoli singoli (1,99 US$ ciascuno) o il Pass Deicida con tutti gli 11 (13,99 US$).',
  home='Gratis: prologo e livello 1 (Sobek). Il gioco completo, con tutte le 11 mitologie, in un acquisto unico (9,99 US$).',
  rows=('Gratis', 'Il prologo e il livello 1 dell’Egitto, fino a sconfiggere Sobek, il primo boss', '0&nbsp;US$',
        'Deicida: gioco completo', 'Tutte le 11 mitologie: egizia, mesopotamica, azteca, maya, inca, celtica, slava, finlandese, romana, norrena e greca. 110 livelli, 121 dèi e tutti i poteri', '9,99&nbsp;US$'),
  steps=['Sulla mappa dei livelli, tocca un livello con <b>Compra</b>.', 'Tocca <b>Deicida: gioco completo</b>.',
         'Conferma il pagamento su App Store o Google Play. Tutto il gioco si sblocca subito.',
         'Le mitologie si giocano in ordine: per arrivare in Mesopotamia, sconfiggi l’Egitto.',
         'Nuovo dispositivo? Tocca <b>Ripristina acquisto</b> nella stessa schermata.'])
L['ja'] = dict(
  pre='ja/',
  faq_old='ダウンロードは無料で、プロローグとエジプトの最初のステージ（ソベクを倒すまで）は無料で遊べます。各章はゲーム内の買い切り（参考価格 US$1.99）、Deicidaパスで全11章を解放（US$13.99）。ストアにはお住まいの通貨の価格が表示されます。サブスクリプション・広告・スタミナはありません。',
  faq='ダウンロードは無料で、プロローグとエジプトの最初のステージ（ソベクを倒すまで）は無料で遊べます。11の神話すべて（110ステージ・121柱の神々）を収めた完全版は、ゲーム内の買い切り（参考価格 US$9.99）です。ストアにはお住まいの通貨の価格が表示されます。サブスクリプション・広告・スタミナはありません。',
  more=[],
  home_old='無料：プロローグとステージ1（ソベク）。各章 US$1.99、または全11章のDeicidaパス US$13.99。',
  home='無料：プロローグとステージ1（ソベク）。11の神話すべてを収めた完全版は買い切り US$9.99。',
  rows=('無料', 'プロローグとエジプトのステージ1（最初のボス、ソベクを倒すまで）', 'US$0',
        'Deicida：完全版', '11の神話すべて：エジプト、メソポタミア、アステカ、マヤ、インカ、ケルト、スラヴ、フィンランド、ローマ、北欧、ギリシャ。110ステージ、121柱の神々、すべての力', 'US$9.99'),
  steps=['ステージマップで<b>購入</b>と表示されたステージをタップ。', '<b>Deicida：完全版</b>をタップ。',
         'App Store または Google Play で支払いを確定すると、すぐにゲーム全体が解放されます。',
         '神話は順番に進みます。メソポタミアへ行くにはエジプトを制覇しましょう。',
         '機種変更したら、同じ画面の<b>購入を復元</b>をタップ。'])
L['zh'] = dict(
  pre='zh/',
  faq_old='免费下载，序章和埃及第一关（直到击败索贝克）免费游玩。每章为游戏内一次性购买（参考价 1.99 美元），Deicida 通行证可解锁全部 11 章（13.99 美元）。商店会以你所在地区的货币显示价格。无订阅、无广告、无体力。',
  faq='免费下载，序章和埃及第一关（直到击败索贝克）免费游玩。包含全部 11 个神话（110 关、121 位神）的完整版为游戏内一次性购买（参考价 9.99 美元）。商店会以你所在地区的货币显示价格。无订阅、无广告、无体力。',
  more=[],
  home_old='免费：序章和第 1 关（索贝克）。每章 1.99 美元，或 13.99 美元的 Deicida 通行证（全部 11 章）。',
  home='免费：序章和第 1 关（索贝克）。包含全部 11 个神话的完整版，一次性购买 9.99 美元。',
  rows=('免费', '序章和埃及第 1 关，直到击败第一个头目索贝克', '0 美元',
        'Deicida：完整版', '全部 11 个神话：埃及、美索不达米亚、阿兹特克、玛雅、印加、凯尔特、斯拉夫、芬兰、罗马、北欧和希腊。110 关、121 位神和全部力量', '9.99 美元'),
  steps=['在关卡地图上，点按标有<b>购买</b>的关卡。', '点按<b>Deicida：完整版</b>。',
         '在 App Store 或 Google Play 确认付款，整个游戏立即解锁。',
         '神话按顺序进行：要到达美索不达米亚，先征服埃及。',
         '换了设备？在同一画面点按<b>恢复购买</b>。'])

problems = []
def rep(s, old, new, f, n=None):
    c = s.count(old)
    if c == 0 or (n and c != n): problems.append(f'{f}: {c}x {old[:60]}')
    return s.replace(old, new)

for lang, d in L.items():
    f = d['pre'] + 'deicida/index.html'
    s = rd(f)
    s = rep(s, d['faq_old'], d['faq'], f, 2)
    for o, n in d['more']: s = rep(s, o, n, f)
    r = d['rows']
    tbody = (f'<tbody><tr><td><b>{r[0]}</b></td><td>{r[1]}</td><td class="v">{r[2]}</td></tr>'
             f'<tr class="passe"><td><b>{r[3]}</b></td><td>{r[4]}</td><td class="v">{r[5]}</td></tr></tbody>')
    i = s.find('class="precos-deicida"'); j = s.find('</section>', i)
    if i < 0: problems.append(f + ': sem precos-deicida'); continue
    sec = s[i:j]
    sec, k1 = re.subn(r'<tbody>.*?</tbody>', lambda m: tbody, sec, count=1, flags=re.S)
    ol = '<ol>' + ''.join(f'<li>{x}</li>' for x in d['steps']) + '</ol>'
    sec, k2 = re.subn(r'<ol>.*?</ol>', lambda m: ol, sec, count=1, flags=re.S)
    sec, k3 = re.subn(r'\s*<img src="/media/deicida-compra-[a-z]+\.jpg"[^>]*>', '', sec, count=1)
    if (k1, k2, k3) != (1, 1, 1): problems.append(f'{f}: tabela/passos/foto {k1}{k2}{k3}')
    s = s[:i] + sec + s[j:]
    wr(f, s)
    h = d['pre'] + 'index.html'
    wr(h, rep(rd(h), d['home_old'], d['home'], h, 1))
    if d.get('press'):
        p = d['press']
        wr(p, rep(rd(p), d['more'][0][0], d['more'][0][1], p))

print('\n'.join(problems) or 'ok')
