# 08/12/2026: tira "Novo jogo" do selo de preco dos cartoes (fica so o icone + o valor, como Gelada e Esconde).
# Nos idiomas sem preco no selo, "New game" vira "No ads" (o mesmo padrao do Gelada e do Esconde la).
import io, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOVO = {'': ['Novo jogo'], 'en': ['New game'], 'es': ['Juego nuevo', 'Nuevo juego'], 'de': ['Neues Spiel'],
        'fr': ['Nouveau jeu'], 'it': ['Nuovo gioco'], 'ja': ['新作'], 'zh': ['新游戏']}
SEM_ANUNCIO = {'en': 'No ads', 'es': 'Sin anuncios', 'de': 'Ohne Werbung', 'fr': 'Sans publicité',
               'it': 'Senza pubblicità', 'ja': '広告なし', 'zh': '无广告'}

for idi, palavras in NOVO.items():
    p = os.path.join(RAIZ, idi, 'index.html')
    with io.open(p, encoding='utf-8', newline='') as fh:
        s = fh.read()
    alt = r'(?:%s)' % '|'.join(map(re.escape, palavras))
    s2 = re.sub(r'(class="card-preco">\S+ )' + alt + r' · ', r'\1', s)          # "⚽ Novo jogo · R$ 3,90" -> "⚽ R$ 3,90"
    if idi:
        s2 = re.sub(r'(class="card-preco">\S+ )' + alt + r'(?=<)', r'\g<1>' + SEM_ANUNCIO[idi], s2)  # "🚀 New game" -> "🚀 No ads"
    assert not re.search(r'class="card-preco">[^<]*' + alt, s2), idi
    with io.open(p, 'w', encoding='utf-8', newline='') as fh:
        fh.write(s2)
    print('ok', idi or 'pt')
