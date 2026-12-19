# 19/12/2026: chamada "feito no Brasil" com as cores do Brasil, destaque "Feito junto com você"
# no topo da home (8 idiomas) e a área de comentários vira "Fale conosco" (as 80 páginas que a têm,
# o rodapé e as listas de tradução idiomas.py / idiomas_mais.py).
# Pode rodar de novo: não repete nada.
#   python _paginas/fale_conosco.py
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_ID = "/* ---------- Feito no Brasil + Feito junto com você ---------- */"
CSS = CSS_ID + """
.hero h1 .grad.brasil { background: linear-gradient(92deg, #00b84f 0%, #1fd16a 40%, #ffdf00 47%, #ffe233 61%, #3b7bff 67%, #6a9cff 100%); -webkit-background-clip: text; background-clip: text; color: transparent }
.juntos { display: flex; align-items: center; gap: 12px; margin: -12px 0 28px; padding: 12px 18px 12px 12px; border-radius: 16px; background: linear-gradient(100deg, rgba(0,184,79,.14), rgba(59,123,255,.14)); border: 1px solid rgba(61,220,132,.5); max-width: 46ch }
.juntos i { font-style: normal; font-size: 28px; line-height: 1 }
.juntos b { display: block; font-family: var(--display); font-size: 22px; line-height: 1.1; color: var(--green) }
.juntos span { display: block; color: var(--muted); font-size: 15px; line-height: 1.35 }
.juntos a { display: inline-block; margin-top: 6px; color: var(--ink); font-weight: 700; text-decoration: underline; text-underline-offset: 3px }
.juntos a:hover { color: var(--green) }
"""

# idioma: (h1 antigo, h1 novo, destaque (título, texto, link), contato antigo (eyebrow, h2, p), contato novo)
T = {
 ".": ('<h1>Jogos para celular <span class="grad">feitos no Brasil</span></h1>',
       '<h1>Jogos para celular <span class="grad brasil">feitos no Brasil</span></h1>',
       ("Feito junto com você", "A Arial Gamer trabalha em conjunto com quem joga: suas sugestões e ideias de melhoria entram nos jogos e apps, em evolução contínua.", "Mande sua sugestão no Fale conosco →"),
       ("Fale com a gente", "Comentários e sugestões", "Gostou de um jogo, achou algum problema ou tem uma ideia nova? Conte pra gente. Todas as mensagens são lidas."),
       ("Sugestões e ideias", "Fale conosco", "A Arial Gamer evolui junto com quem joga. Mande sua sugestão, uma ideia de melhoria ou o problema que você encontrou: todas as mensagens são lidas.")),
 "en": ('<h1>Mobile games <span class="grad">made in Brazil</span></h1>',
        '<h1>Mobile games <span class="grad brasil">made in Brazil</span></h1>',
        ("Made together with you", "Arial Gamer works hand in hand with its players: your suggestions and ideas for improvement go into our games and apps, which keep evolving.", "Send your suggestion via Contact us →"),
        ("Talk to us", "Comments and suggestions", "Loved a game, found a problem or have a new idea? Tell us. We read every message."),
        ("Suggestions and ideas", "Contact us", "Arial Gamer grows together with its players. Send your suggestion, an idea for an improvement or a problem you found: we read every message.")),
 "es": ('<h1>Juegos para móvil <span class="grad">hechos en Brasil</span></h1>',
        '<h1>Juegos para móvil <span class="grad brasil">hechos en Brasil</span></h1>',
        ("Hecho junto contigo", "Arial Gamer trabaja junto con quienes juegan: tus sugerencias e ideas de mejora llegan a nuestros juegos y apps, que siguen evolucionando.", "Envía tu sugerencia en Contáctanos →"),
        ("Habla con nosotros", "Comentarios y sugerencias", "¿Te gustó un juego, encontraste algún problema o tienes una idea nueva? Cuéntanos. Leemos todos los mensajes."),
        ("Sugerencias e ideas", "Contáctanos", "Arial Gamer evoluciona junto con quienes juegan. Envía tu sugerencia, una idea de mejora o el problema que encontraste: leemos todos los mensajes.")),
 "de": ('<h1>Handyspiele <span class="grad">aus Brasilien</span></h1>',
        '<h1>Handyspiele <span class="grad brasil">aus Brasilien</span></h1>',
        ("Gemeinsam mit dir gemacht", "Arial Gamer arbeitet eng mit seinen Spielern zusammen: Deine Vorschläge und Verbesserungsideen fließen in unsere Spiele und Apps ein, die sich ständig weiterentwickeln.", "Schick uns deinen Vorschlag über Kontakt →"),
        ("Schreib uns", "Kommentare und Vorschläge", "Dir gefällt ein Spiel, du hast einen Fehler gefunden oder eine neue Idee? Erzähl es uns. Wir lesen jede Nachricht."),
        ("Vorschläge und Ideen", "Kontakt", "Arial Gamer entwickelt sich gemeinsam mit seinen Spielern weiter. Schick uns deinen Vorschlag, eine Verbesserungsidee oder einen Fehler, den du gefunden hast: Wir lesen jede Nachricht.")),
 "fr": ('<h1>Jeux mobiles <span class="grad">faits au Brésil</span></h1>',
        '<h1>Jeux mobiles <span class="grad brasil">faits au Brésil</span></h1>',
        ("Fait avec toi", "Arial Gamer travaille main dans la main avec ses joueurs : tes suggestions et idées d'amélioration rejoignent nos jeux et nos apps, qui évoluent sans cesse.", "Envoie ta suggestion via Contactez-nous →"),
        ("Écris-nous", "Commentaires et suggestions", "Tu as aimé un jeu, trouvé un problème ou tu as une nouvelle idée ? Raconte-nous. Nous lisons tous les messages."),
        ("Suggestions et idées", "Contactez-nous", "Arial Gamer évolue avec ses joueurs. Envoie ta suggestion, une idée d'amélioration ou un problème que tu as trouvé : nous lisons tous les messages.")),
 "it": ('<h1>Giochi per smartphone <span class="grad">fatti in Brasile</span></h1>',
        '<h1>Giochi per smartphone <span class="grad brasil">fatti in Brasile</span></h1>',
        ("Fatto insieme a te", "Arial Gamer lavora insieme a chi gioca: i tuoi suggerimenti e le tue idee di miglioramento entrano nei nostri giochi e app, in continua evoluzione.", "Mandaci il tuo suggerimento in Contattaci →"),
        ("Scrivici", "Commenti e suggerimenti", "Ti è piaciuto un gioco, hai trovato un problema o hai una nuova idea? Raccontacelo. Leggiamo tutti i messaggi."),
        ("Suggerimenti e idee", "Contattaci", "Arial Gamer cresce insieme a chi gioca. Mandaci il tuo suggerimento, un'idea di miglioramento o un problema che hai trovato: leggiamo tutti i messaggi.")),
 "ja": ('<h1>ブラジル生まれの <span class="grad">スマホゲーム</span></h1>',
        '<h1><span class="grad brasil">ブラジル生まれ</span>の スマホゲーム</h1>',
        ("みんなと一緒につくるゲーム", "Arial Gamerはプレイヤーのみなさんと一緒に歩んでいます。いただいたご意見や改善のアイデアはゲームやアプリに取り入れられ、進化し続けます。", "お問い合わせからご意見を送る →"),
        ("お問い合わせ", "ご意見・ご要望", "気に入ったゲーム、見つけた不具合、新しいアイデアなど、なんでも教えてください。メッセージはすべて読んでいます。"),
        ("ご意見・アイデア", "お問い合わせ", "Arial Gamerはプレイヤーのみなさんと一緒に成長しています。ご意見、改善のアイデア、見つけた不具合などをお送りください。メッセージはすべて読んでいます。")),
 "zh": ('<h1>巴西制作的 <span class="grad">手机游戏</span></h1>',
        '<h1><span class="grad brasil">巴西制作</span>的 手机游戏</h1>',
        ("与你一起打造", "Arial Gamer 与玩家携手合作：你的建议和改进想法会融入我们的游戏和应用，让它们不断进步。", "通过「联系我们」发送建议 →"),
        ("联系我们", "意见和建议", "喜欢某款游戏、发现了问题，或有新点子？告诉我们吧。每条留言我们都会看。"),
        ("建议与想法", "联系我们", "Arial Gamer 与玩家共同成长。欢迎发送你的建议、改进想法或发现的问题：每条留言我们都会看。")),
}

def ler(p):
    with open(p, encoding="utf-8", newline="") as f: return f.read()
def gravar(p, s):
    with open(p, "w", encoding="utf-8", newline="") as f: f.write(s)

# 19/12: ele escolheu "degradê letra a letra": cada letra com um tom, do verde ao azul e ao amarelo
def frase(h1):
    i = h1.index('<span class="grad brasil">') + len('<span class="grad brasil">')
    return h1[i:h1.index('</span>', i)]
def letras(txt):
    V, A, Y = (0x1f, 0xd1, 0x6a), (0x4d, 0x8b, 0xff), (0xff, 0xdf, 0x00)
    mix = lambda c1, c2, t: tuple(round(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))
    n = len([c for c in txt if c != " "]); k = 0; out = []
    for c in txt:
        if c == " ": out.append(" "); continue
        t = k / (n - 1); k += 1
        cor = mix(V, A, t / 0.5) if t <= 0.5 else mix(A, Y, (t - 0.5) / 0.5)
        out.append('<span style="color:#%02x%02x%02x">%s</span>' % (cor + (c,)))
    return '<span class="brletras">' + "".join(out) + '</span>'

NOADS_FIM = "</span></span></p>"
mudou = 0
for lang, (h1a, h1n, dest, ca, cn) in T.items():
    # 1) home: h1 com as cores do Brasil, destaque e CSS
    home = os.path.join(RAIZ, lang, "index.html")
    s = ler(home); antes = s
    h1l = h1n.replace('<span class="grad brasil">%s</span>' % frase(h1n), letras(frase(h1n)))
    if h1l not in s:
        velho = h1n if h1n in s else h1a
        assert s.count(velho) == 1, (home, "h1")
        s = s.replace(velho, h1l)
    if 'class="juntos"' not in s:
        i = s.index('<p class="noads">'); j = s.index(NOADS_FIM, i) + len(NOADS_FIM)
        bloco = ('\n        <p class="juntos"><i aria-hidden="true">🤝</i><span><b>%s</b><span>%s</span>'
                 '<a href="#contato">%s</a></span></p>') % dest
        s = s[:j] + bloco + s[j:]
    if CSS_ID not in s:
        s = s.replace("</style>", CSS + "</style>", 1)
    if s != antes: gravar(home, s); mudou += 1
    # 2) todas as páginas do idioma com a área de contato: textos e link do rodapé
    base = os.path.join(RAIZ, lang)
    for dirpath, dirs, files in os.walk(base):
        if lang == ".":
            rel = os.path.relpath(dirpath, RAIZ).split(os.sep)[0]
            if rel != "." and (rel in T or rel.startswith((".", "_"))): continue
        if "index.html" not in files: continue
        p = os.path.join(dirpath, "index.html"); s = ler(p); antes = s
        if 'id="contato"' not in s: continue
        trocas = [('<p class="eyebrow">%s</p>' % ca[0], '<p class="eyebrow">%s</p>' % cn[0]),
                  ('<h2>%s</h2>' % ca[1], '<h2>%s</h2>' % cn[1]),
                  ('<p>%s</p>' % ca[2], '<p>%s</p>' % cn[2]),
                  ('<a href="#contato">%s</a>' % ca[1], '<a href="#contato">%s</a>' % cn[1])]
        for a, n in trocas:
            if n in s: continue
            assert s.count(a) == 1, (p, a[:40])
            s = s.replace(a, n)
        if s != antes: gravar(p, s); mudou += 1

# 3) listas de tradução, para o gerar.py não desfazer
for nome in ("idiomas.py", "idiomas_mais.py"):
    p = os.path.join(RAIZ, "_paginas", nome); s = ler(p); antes = s
    for lang, (_, _, _, ca, cn) in T.items():
        a = ", ".join(repr(x) for x in ca); n = ", ".join(repr(x) for x in cn)
        if a in s: s = s.replace(a, n)
    # idiomas.py guarda pt/en/es em tuplas, uma por frase
    if nome == "idiomas.py":
        for k in range(3):
            linha_a = "(" + ", ".join(repr(T[l][3][k]) for l in (".", "en", "es")) + ")"
            linha_n = "(" + ", ".join(repr(T[l][4][k]) for l in (".", "en", "es")) + ")"
            s = s.replace(linha_a, linha_n)
    if s != antes: gravar(p, s); mudou += 1
print("arquivos alterados:", mudou)
