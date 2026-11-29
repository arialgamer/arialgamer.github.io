# Turma Arial sem o Deicida (o app tirou o Deicida, 18+, em 26/11/2026): o espaço Mitologia continua (deus do dia,
# álbum dos deuses e duelo rápido), mas não é mais "provinha do Deicida". Ajusta o espaço na seção da Turma da home
# e na página da Turma, nos 8 idiomas, e o texto do gerador (golaco_turma_textos.py). Uso: python _paginas/turma_sem_deicida.py
import io, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = ['pt', 'en', 'es', 'fr', 'de', 'it', 'ja', 'zh']

TILE = {'pt': 'Deus do dia e álbum', 'en': 'God of the day and album', 'es': 'Dios del día y álbum', 'fr': 'Dieu du jour et album',
        'de': 'Gott des Tages und Album', 'it': 'Dio del giorno e album', 'ja': '今日の神とアルバム', 'zh': '每日之神与图鉴'}
OLD_CARD = {
    'pt': "Duelo rápido contra um deus por dia e o álbum com os deuses das 11 mitologias do Deicida.",
    'en': "A quick duel against a god each day and an album with the gods of Deicida's 11 mythologies.",
    'es': "Duelo rápido contra un dios cada día y el álbum con los dioses de las 11 mitologías de Deicida.",
    'de': "Ein schnelles Duell gegen einen Gott pro Tag und ein Album mit den Göttern der 11 Mythologien aus Deicida.",
    'fr': "Un duel rapide contre un dieu chaque jour et l'album des dieux des 11 mythologies de Deicida.",
    'it': "Un duello veloce contro un dio ogni giorno e l'album con gli dei delle 11 mitologie di Deicida.",
    'ja': "毎日1柱の神とのクイック対決と、Deicida の11の神話の神々を集めるアルバム。",
    'zh': "每天与一位神明快速对决，还有收录 Deicida 11 个神话众神的图鉴。",
}
NEW_CARD = {
    'pt': "Descubra o deus do dia, complete o álbum dos deuses e encare um duelo rápido.",
    'en': "Discover the god of the day, complete the album of gods and face a quick duel.",
    'es': "Descubre el dios del día, completa el álbum de los dioses y enfrenta un duelo rápido.",
    'de': "Entdecke den Gott des Tages, vervollständige das Album der Götter und stell dich einem schnellen Duell.",
    'fr': "Découvre le dieu du jour, complète l'album des dieux et affronte un duel rapide.",
    'it': "Scopri il dio del giorno, completa l'album degli dei e affronta un duello veloce.",
    'ja': "今日の神を見つけ、神々のアルバムを完成させ、クイック対決に挑もう。",
    'zh': "发现每日之神，集齐众神图鉴，再来一场快速对决。",
}
changed = []


def fix(path, l, home):
    p = ROOT / path
    s = io.open(p, encoding='utf-8', newline='').read()
    # o espaço Mitologia não leva mais à página do Deicida: leva à página da Turma
    pre = '' if l == 'pt' else f'/{l}'
    t = re.sub(r'<li><a href="(?:#deicida|/(?:[a-z]{2}/)?deicida/)"( style="[^"]*")?><b>([^<]*)</b><small>[^<]*</small></a></li>',
               lambda m: f'<li><a href="#turma"{m.group(1) or ""}><b>{m.group(2)}</b><small>{TILE[l]}</small></a></li>', s)
    for a in (OLD_CARD[l], OLD_CARD[l].replace("'", '&#x27;')):
        t = t.replace(a, NEW_CARD[l].replace("'", '&#x27;') if '&#x27;' in a else NEW_CARD[l])
    if t != s:
        io.open(p, 'w', encoding='utf-8', newline='').write(t); changed.append(path)


for l in LANGS:
    fix('index.html' if l == 'pt' else f'{l}/index.html', l, True)
    fix('turma/index.html' if l == 'pt' else f'{l}/turma/index.html', l, False)

p = ROOT / '_paginas/golaco_turma_textos.py'
s = io.open(p, encoding='utf-8', newline='').read(); t = s
for l in LANGS: t = t.replace(OLD_CARD[l], NEW_CARD[l])
if t != s: io.open(p, 'w', encoding='utf-8', newline='').write(t); changed.append('_paginas/golaco_turma_textos.py')
print('\n'.join(changed))
