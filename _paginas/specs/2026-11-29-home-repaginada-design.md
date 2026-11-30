# Página principal repaginada (opção A) — desenho

Data: 29/11/2026 · Site: arialgamer.com.br (GitHub Pages, 8 idiomas) · Pasta `_paginas/` não é publicada.

## Por quê

A página principal virou um catálogo completo: **25 telas de altura no computador e 35 no celular**, com 19 vídeos e
285 imagens. No celular, o primeiro jogo só aparece na 6ª tela. Todo esse conteúdo já está repetido nas páginas de cada
jogo (/deicida/, /golaco/…). O dono quer uma home curta, no padrão dos estúdios grandes (Supercell, Rovio, Nintendo):
o topo diz quem é a empresa, cada jogo aparece resumido e o clique leva à página do jogo, onde fica todo o destaque.

## Metas

- Home com no máximo **~10 telas no computador e ~16 no celular**.
- Primeiro bloco mantido: texto "Jogos para celular feitos no Brasil", leque de vídeos e **Mascote Arial conversando** (o robozinho com perguntas e respostas sobre cada jogo).
- **Deicida em destaque** logo depois, maior que os outros.
- Embaixo, **todos os outros jogos resumidos** em cartões; clicar no cartão abre a página do jogo.
- A parte de baixo continua: Siga, Sobre, Apoie, Comentários e sugestões, Rodapé.
- Mesmo layout nos 8 idiomas.

## Não é objetivo

- Mudar as páginas dos jogos (só completá-las com o que hoje existe apenas na home).
- Mudar textos de lojas, preços ou planos.
- Refazer vídeos ou o leque.

## O que seria um fracasso (mesmo funcionando)

- Perder conteúdo: algo que hoje só existe na home sumir do site.
- Quebrar links antigos: `/#gol`, `/#acervo`, `/en/#volei` etc. são usados em posts, no app Turma e em textos de divulgação.
- O Google perder informação (dados estruturados, vídeos no sitemap).
- A home ficar mais pesada ou mais lenta no celular.
- Um idioma ficar diferente dos outros, ou com texto em português onde não deveria.

## Restrições

- Site estático; as páginas são HTML gerado/editado por scripts Python em `_paginas/`. Gravar sempre com `newline=''` (há CRLF e LF misturados); nunca usar sed nos HTML.
- Sem anúncios e sem rastreamento (não entra analytics).
- Peças que continuam: `mascote.js`/`mascote.css`, `contador.js` (visitas, top 5 países), `voo.js` (figurinhas voando), `galeria.js`, o player de vídeos (`data-player`, clipes) e o menu ☰ do celular.
- Commits como Claude, com Co-Authored-By; publicar = push na `main`.

## Ordem da nova home (decidida pelo dono)

1. **Topo (primeiro bloco)**: o texto atual (eyebrow, título, parágrafo, selo "Sem anúncios", botões) + o leque + o Mascote Arial conversando, como está hoje. Os chips de jogos saem do topo (os cartões fazem esse papel), para o bloco caber numa tela do computador.
2. **Deicida em destaque**: bloco largo com ícone, nome, "Grátis · Sem anúncios", a frase curta, até 3 pontos fortes, botões da App Store e do Google Play, "Tudo sobre o Deicida →" e o vídeo principal com 3 clipes (o player atual). O jogo do destaque fica num só lugar do script, para trocar a cada lançamento.
3. **Grade "Jogos"**: um cartão por jogo, na ordem Golaço Total, Rota Estelar, Vôlei Total, Gol de Placa, Xodó, Esconde-Esconde e Gelada.
4. **Siga a Arial Gamer, Sobre, Apoie, Comentários e sugestões, Rodapé** — mantidos.

## Como fica cada parte

**Cartão de jogo**
- Imagem do jogo (o pôster que já existe), ícone, nome, a frase curta que já existe (`<p class="tag">`), um número de destaque (o da faixa de números de hoje: "31 planetas", "16 seleções"…), preço e "iPhone · Android".
- O cartão inteiro leva à página do jogo; os botões pequenos da loja levam direto à loja.
- No computador, um vídeo curto e mudo toca ao passar o mouse (reaproveitando os clipes do leque). No celular, só a imagem.
- Cada cartão mantém o `id` de hoje (`id="gol"`, `id="volei"`…) para os links antigos continuarem caindo no lugar certo.
- Grade com 4 colunas no computador, 2 no tablet e 2 no celular (cartão compacto).

**Aplicativos**: logo abaixo da grade, a mesma fileira de cartões para **Turma Arial** (grátis) e **Acervo**, com os `id`s `turma` e `acervo`.

**Menu do topo**: "Jogos ▾" abre a lista dos jogos e apps com ícone (indo para as páginas de cada um), mais Mascote, Siga e Sobre. No celular, o mesmo dentro do ☰.

**Sobre**: hoje ocupa 2 telas; vira cerca de meia tela, mantendo quem somos, os números principais e os dados da empresa (CNPJ). O texto novo é mostrado ao dono antes de publicar.

## Páginas dos jogos: nada se perde

Antes de tirar qualquer bloco da home, comparar bloco a bloco com a página do jogo e levar para lá o que só existe na home. Já se sabe de:
- Deicida: a faixa "Um deus no fim de cada mitologia" (as 11 lutas) não está em /deicida/.
- Gol de Placa: a home tem 2 blocos de fotos; a página do jogo, 1.
- Conferir Esconde-Esconde (24 lugares), Gelada e Acervo, que usam blocos diferentes.
- Fazer o mesmo nos 8 idiomas.

## Velocidade

- Ao abrir, só tocam o leque e o vídeo do destaque; o resto das imagens carrega com `loading="lazy"`.
- Meta: Lighthouse no celular com desempenho ≥ 85 e LCP abaixo de 2,5 s.
- Os dados estruturados (Organization e os jogos com Offer) continuam na home. Os VideoObject ficam só para os vídeos que continuarem na home (leque e destaque); os outros já estão nas páginas dos jogos e no sitemap.
- Textos dos cartões em cada idioma: a frase curta e o número já existem em cada home (`<p class="tag">` e a faixa de números); nada precisa ser traduzido do zero, salvo o Sobre encurtado e os rótulos novos ("Jogos ▾", "Ver o jogo").
- Vídeo ao passar o mouse: todos os jogos têm clipe no leque (`media/topo/`); o Acervo fica só com imagem.

## Ordem de execução

1. Completar as páginas dos jogos com o que só existe na home (8 idiomas).
2. Montar a home nova em português e mostrar ao dono (prints no computador e no celular).
3. Com o ok, gerar os outros 7 idiomas pelo mesmo script.
4. Verificar: links (`verifica_links.py`: 0 quebrados), altura da página, console sem erro, menu cabendo de 1261 a 1920 px, mascote nos 8 idiomas, links antigos `/#jogo` caindo no cartão.
5. Publicar.

## Escolhas que fiz (para o dono conferir)

- A faixa de números some como seção: cada número vai para o cartão do seu jogo (o "0 anúncios" já está no selo do topo).
- A vitrine grande da Turma Arial vira um cartão na fileira "Aplicativos", junto com o Acervo; as abas "Jogos / Aplicativos" do topo saem.
- A seção "O Mascote joga" (os 10 vídeos do robozinho) sai da home e fica em /mascote/; na home, o mascote fica no primeiro bloco, conversando e mostrando os vídeos pelo próprio balão ("▶ Me ver jogando").
- O Sobre fica mais curto (texto mostrado antes de publicar).
- Ordem dos cartões: a mesma de hoje.

## Fica com quem constrói

O visual exato dos cartões e do destaque (dentro do estilo atual do site: fundo escuro, Baloo 2 e Figtree, cores de cada jogo), os nomes das classes CSS e como dividir o script gerador.
