# Estilo e Moda Arial: nome em português em todos os idiomas, como os outros jogos (regra do dono de 30/11/2026).
# O nome traduzido da loja fica só no "alternateName" dos dados para buscadores.
import glob, io
PT = 'Estilo e Moda Arial'
NOMES = ['Style and Fashion Arial', 'Estilo y Moda Arial', 'Stil und Mode Arial', 'Style et Mode Arial',
         'Stile e Moda Arial', 'Arial スタイル&amp;ファッション', 'Arial スタイル&ファッション', 'Arial 时尚造型']
arqs = [f for l in ['en', 'es', 'de', 'fr', 'it', 'ja', 'zh'] for f in glob.glob(f'{l}/**/*.html', recursive=True)] + ['llms.txt']
total = 0
for f in arqs:
    s = io.open(f, encoding='utf-8', newline='').read()
    linhas = s.splitlines(keepends=True); mudou = 0
    for i, ln in enumerate(linhas):
        if '"alternateName"' in ln: continue
        novo = ln
        for n in NOMES: novo = novo.replace(n, PT)
        if novo != ln: mudou += sum(ln.count(n) for n in NOMES); linhas[i] = novo
    if mudou:
        io.open(f, 'w', encoding='utf-8', newline='').write(''.join(linhas)); total += mudou
        print(f, mudou)
print('total', total)
