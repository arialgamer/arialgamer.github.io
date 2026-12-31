# 31/12/2026: Labirinto 1.1.1 (versão leve). O guardião virou uma armadura encantada; a página do desafio é a da 1.1.1.
import sys
GRAVA = '--grava' in sys.argv; N = 0
T = {'': [('arco para o guardião', 'arco para a armadura encantada')], 'en/': [('a bow for the guardian', 'a bow for the enchanted armor')],
 'es/': [('arco para el guardián', 'arco para la armadura encantada')], 'de/': [('Bogen für den Wächter', 'Bogen für die verzauberte Rüstung')],
 'fr/': [('un arc pour le gardien', 'un arc pour l’armure enchantée')], 'it/': [('l’arco per il guardiano', 'l’arco per l’armatura incantata')],
 'zh/': [('守卫用弓箭', '魔法盔甲用弓箭')], 'ja/': [('番人には弓', '魔法のよろいには弓')]}
for l, ts in T.items():
    p = l + 'labirinto/index.html'; s = open(p, encoding='utf-8', newline='').read()
    for a, b in ts:
        assert s.count(a) == 2, (p, a, s.count(a)); s = s.replace(a, b); N += 2
    if GRAVA: open(p, 'w', encoding='utf-8', newline='').write(s)
print(N, 'trocas', 'gravadas' if GRAVA else '(ensaio)')
