# Home repaginada: plano de execução

> Execução nativa nesta sessão (o dono aprovou o desenho: "Aprovado, pode fazer").

**Objetivo:** home curta (opção A) nos 8 idiomas, sem perder conteúdo nem links antigos.
**Como:** um script (`_paginas/home_nova.py`) lê cada `xx/index.html` atual, extrai os dados de cada jogo (nome, ícone, frase, preço, lojas, número da faixa, vídeo do leque) e reescreve o miolo da página. O estilo novo fica em `/home.css`, compartilhado pelos 8 idiomas.
**Desenho:** `_paginas/specs/2026-11-29-home-repaginada-design.md`

## Regras gerais
- Gravar com `newline=''`; nunca usar sed nos HTML. O script não roda duas vezes sobre a mesma página (marca `data-home="2"` no `<main>`/hero).
- Manter os ids `deicida`, `golaco`, `rota`, `volei`, `gol`, `xodo`, `esconde`, `gelada`, `turma`, `acervo`, `mascote`, `siga`, `sobre`, `apoie`, `contato`, `jogos` e `apps`.
- Crédito da música do Deicida (CC BY) continua junto do vídeo.

## Pontos de atenção
- `/#gol` (e os outros ids) tem que rolar até o cartão do jogo.
- Menu cabendo de 1261 a 1920 px; menu ☰ no celular com a lista de jogos.
- Mascote continua conversando no topo (o `id="mascote"` passa para o bloco dele).
- Nenhum VideoObject no JSON-LD apontando para vídeo que saiu da página.
- Nenhum texto em português nas homes dos outros idiomas (rótulos novos traduzidos).

## Tarefas
1. **Página do Deicida completa:** levar as fotos Júpiter e Morrígan para `/xx/deicida/` (8 idiomas). Verificação: `compara_home.py` sem faltas.
2. **`home.css` + `home_nova.py` em português:** topo sem chips e sem abas; Deicida em destaque (3 pontos fortes, lojas, player com 3 clipes, crédito); grade "Jogos" com 7 cartões; fileira "Aplicativos" (Turma Arial e Acervo); faixa de números, "O Mascote joga", vitrine da Turma e seções completas saem; Sobre com a tabela de preços recolhida em `<details>`; menu "Jogos ▾"; script das abas removido; vídeo ao passar o mouse nos cartões. Verificação: altura ≤ 10 telas (1024×768) e ≤ 16 (375×812), console sem erro, `/#gol` no cartão.
3. **Prints para o dono** (computador e celular).
4. **Outros 7 idiomas** pelo mesmo script, com rótulos traduzidos. Verificação: `verifica_links.py` com 0 quebrados, menu cabendo, mascote falando o idioma.
5. **Publicar:** commit e push.
