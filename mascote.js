// Mascote Arial: o robozinho "cabeça de console" que conversa com quem visita o site.
// Fala o idioma da página; "Ver o jogo" abre a página do jogo naquele idioma.
// - #mascote-topo: o mascote acena e dá dicas dos jogos. Na home, clicar no robô abre a página do mascote (/xx/mascote/);
//   na página do mascote, clicar nele recomenda um jogo e mostra o vídeo dele jogando.
// - [data-mascote-video="id"]: abre o vídeo do mascote jogando aquele jogo (com som, numa janela).
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // falas nos 8 idiomas (gerado por _paginas/mascote_idiomas.py a partir de _paginas/mascote_textos.py)
  const I18N = {
    pt: {"ui": {"fechar": "Fechar o vídeo", "apresenta": "Prazer, Mascote Arial!", "joga": "O Mascote joga {n}", "verSeta": "Ver o jogo →", "conversar": "Conversar com o Mascote Arial", "ver": "Ver o jogo", "meVer": "▶ Me ver jogando", "indica": "💬 Me indica um jogo", "pergunta": "Bora! Que tipo de jogo você curte?", "seu": "Então o seu é o <b>{n}</b>! {r}", "outro": "Outro", "recomecar": "↺ Recomeçar", "oi": "Oi! Eu sou o <b>Mascote Arial</b> e jogo todos os jogos daqui. Quer uma dica?", "conhecer": "▶ Me conhecer"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "Bate o pênalti no ângulo ou vira goleiro e defende no último minuto! ⚽", "rec": "Pênalti e falta em 3D: você bate ou defende, e ainda joga online com um amigo."}, "golaco": {"nome": "Golaço Total", "dica": "Futsal e futebol de areia 5 contra 5, com drible e chute carregado! ⚽", "rec": "Futsal raiz: passe, drible, chute carregado e torneio de seleções. Dá para jogar em 2 no mesmo celular."}, "volei": {"nome": "Vôlei Total", "dica": "Já soltou a Super Cortada no Vôlei Total? 🏐", "rec": "Vôlei de quadra 6 contra 6 e de praia 2 contra 2, com a Super Cortada. Também dá para jogar em 2."}, "deicida": {"nome": "Deicida", "dica": "Um mortal contra os deuses de 11 mitologias. Encara? ⚔️", "rec": "Ação cinematográfica: um mortal contra os deuses de 11 mitologias. Baixar é grátis."}, "rota": {"nome": "Rota Estelar", "dica": "São 31 planetas de verdade no Rota Estelar. Partiu espaço? 🚀", "rec": "Nave, chefões gigantes e 31 planetas de verdade, do Sol até o planeta mais distante."}, "xodo": {"nome": "Xodó", "dica": "O Xodó é um bichinho virtual com bichos do Brasil, e ele nunca morre! 🐾", "rec": "Bichinho virtual igual ao chaveirinho dos anos 90, com capivara, mico e tatu. E ele nunca morre."}, "esconde": {"nome": "Esconde-Esconde", "dica": "No Esconde-Esconde dá para se esconder até atrás da lua! 🌙", "rec": "Esconde-esconde em 24 lugares, contra a máquina ou contra um amigo no mesmo celular."}, "turma": {"nome": "Turma Arial", "dica": "A Turma Arial é grátis: sorteia os times e marca o placar da pelada! 👫", "rec": "Grátis: sorteia os times, marca o placar e tem um minijogo de cada jogo da Arial Gamer."}, "acervo": {"nome": "Acervo", "dica": "Coleciona alguma coisa? O Acervo organiza e mostra quanto vale! 🗂️", "rec": "Organiza relógios, moedas, selos, discos e cards, e mostra quanto a coleção vale."}}, "gostos": [["⚽ Futebol", ["gol", "golaco"]], ["🏐 Vôlei", ["volei"]], ["⚔️ Aventura", ["deicida"]], ["🚀 Espaço", ["rota"]], ["🐾 Bichinho", ["xodo"]], ["👫 Com a turma", ["turma", "esconde"]], ["🗂️ Colecionar", ["acervo"]]]},
    en: {"ui": {"fechar": "Close the video", "apresenta": "Hi, I'm Mascote Arial!", "joga": "Mascote plays {n}", "verSeta": "See the game →", "conversar": "Chat with Mascote Arial", "ver": "See the game", "meVer": "▶ Watch me play", "indica": "💬 Recommend a game", "pergunta": "Let's go! What kind of game do you like?", "seu": "Then <b>{n}</b> is the one for you! {r}", "outro": "Another one", "recomecar": "↺ Start over", "oi": "Hi! I'm <b>Mascote Arial</b> and I play every game here. Want a tip?", "conhecer": "▶ Meet me"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "Shoot the penalty into the top corner, or play keeper and save it in the last minute! ⚽", "rec": "Penalties and free kicks in 3D: you shoot or save, and you can even play online with a friend."}, "golaco": {"nome": "Golaço Total", "dica": "Futsal and beach soccer 5-a-side, with dribbles and charged shots! ⚽", "rec": "Old-school futsal: passing, dribbling, charged shots and a national-team tournament. Two can play on the same phone."}, "volei": {"nome": "Vôlei Total", "dica": "Have you unleashed the Super Spike in Vôlei Total yet? 🏐", "rec": "Indoor 6v6 and beach 2v2 volleyball, with the Super Spike. Two can play, too."}, "deicida": {"nome": "Deicida", "dica": "One mortal against the gods of 11 mythologies. Are you in? ⚔️", "rec": "Cinematic action: one mortal against the gods of 11 mythologies. Free to download."}, "rota": {"nome": "Rota Estelar", "dica": "Rota Estelar has 31 real planets. Ready for space? 🚀", "rec": "A spaceship, giant bosses and 31 real planets, from the Sun to the farthest planet."}, "xodo": {"nome": "Xodó", "dica": "Xodó is a virtual pet with animals from Brazil, and it never dies! 🐾", "rec": "A virtual pet just like the 90s keychain toys, with a capybara, a marmoset and an armadillo. And it never dies."}, "esconde": {"nome": "Esconde-Esconde", "dica": "In Esconde-Esconde you can even hide behind the moon! 🌙", "rec": "Hide-and-seek in 24 places, against the computer or a friend on the same phone."}, "turma": {"nome": "Turma Arial", "dica": "Turma Arial is free: it picks the teams and keeps the score of your pickup game! 👫", "rec": "Free: picks teams, keeps score and has a mini-game from every Arial Gamer game."}, "acervo": {"nome": "Acervo", "dica": "Do you collect something? Acervo organizes it and shows what it's worth! 🗂️", "rec": "Organizes watches, coins, stamps, records and cards, and shows what your collection is worth."}}, "gostos": [["⚽ Soccer", ["gol", "golaco"]], ["🏐 Volleyball", ["volei"]], ["⚔️ Adventure", ["deicida"]], ["🚀 Space", ["rota"]], ["🐾 Virtual pet", ["xodo"]], ["👫 With friends", ["turma", "esconde"]], ["🗂️ Collecting", ["acervo"]]]},
    es: {"ui": {"fechar": "Cerrar el video", "apresenta": "¡Hola, soy Mascote Arial!", "joga": "Mascote juega {n}", "verSeta": "Ver el juego →", "conversar": "Hablar con Mascote Arial", "ver": "Ver el juego", "meVer": "▶ Mírame jugar", "indica": "💬 Recomiéndame un juego", "pergunta": "¡Vamos! ¿Qué tipo de juego te gusta?", "seu": "¡Entonces el tuyo es <b>{n}</b>! {r}", "outro": "Otro", "recomecar": "↺ Empezar de nuevo", "oi": "¡Hola! Soy <b>Mascote Arial</b> y juego todos los juegos de aquí. ¿Quieres un consejo?", "conhecer": "▶ Conóceme"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "¡Patea el penal al ángulo o ataja como portero en el último minuto! ⚽", "rec": "Penales y tiros libres en 3D: tú pateas o atajas, y hasta juegas en línea con un amigo."}, "golaco": {"nome": "Golaço Total", "dica": "¡Fútbol sala y fútbol playa 5 contra 5, con regate y tiro cargado! ⚽", "rec": "Fútbol sala de verdad: pase, regate, tiro cargado y torneo de selecciones. Pueden jugar 2 en el mismo celular."}, "volei": {"nome": "Vôlei Total", "dica": "¿Ya lanzaste el Súper Remate en Vôlei Total? 🏐", "rec": "Vóley de pista 6 contra 6 y de playa 2 contra 2, con el Súper Remate. También pueden jugar 2."}, "deicida": {"nome": "Deicida", "dica": "Un mortal contra los dioses de 11 mitologías. ¿Te atreves? ⚔️", "rec": "Acción cinematográfica: un mortal contra los dioses de 11 mitologías. Descargarlo es gratis."}, "rota": {"nome": "Rota Estelar", "dica": "Rota Estelar tiene 31 planetas reales. ¿Vamos al espacio? 🚀", "rec": "Nave, jefes gigantes y 31 planetas reales, del Sol al planeta más lejano."}, "xodo": {"nome": "Xodó", "dica": "Xodó es una mascota virtual con animales de Brasil, ¡y nunca muere! 🐾", "rec": "Una mascota virtual como los llaveros de los 90, con capibara, tití y armadillo. Y nunca muere."}, "esconde": {"nome": "Esconde-Esconde", "dica": "¡En Esconde-Esconde puedes esconderte hasta detrás de la luna! 🌙", "rec": "Escondite en 24 lugares, contra la máquina o contra un amigo en el mismo celular."}, "turma": {"nome": "Turma Arial", "dica": "Turma Arial es gratis: ¡sortea los equipos y lleva el marcador del partido! 👫", "rec": "Gratis: sortea equipos, lleva el marcador y tiene un minijuego de cada juego de Arial Gamer."}, "acervo": {"nome": "Acervo", "dica": "¿Coleccionas algo? ¡Acervo lo organiza y muestra cuánto vale! 🗂️", "rec": "Organiza relojes, monedas, sellos, discos y cartas, y muestra cuánto vale tu colección."}}, "gostos": [["⚽ Fútbol", ["gol", "golaco"]], ["🏐 Vóley", ["volei"]], ["⚔️ Aventura", ["deicida"]], ["🚀 Espacio", ["rota"]], ["🐾 Mascota virtual", ["xodo"]], ["👫 Con amigos", ["turma", "esconde"]], ["🗂️ Coleccionar", ["acervo"]]]},
    de: {"ui": {"fechar": "Video schließen", "apresenta": "Hallo, ich bin Mascote Arial!", "joga": "Mascote spielt {n}", "verSeta": "Zum Spiel →", "conversar": "Mit Mascote Arial chatten", "ver": "Zum Spiel", "meVer": "▶ Sieh mir zu", "indica": "💬 Empfiehl mir ein Spiel", "pergunta": "Los geht's! Welche Art von Spielen magst du?", "seu": "Dann ist <b>{n}</b> dein Spiel! {r}", "outro": "Ein anderes", "recomecar": "↺ Neu starten", "oi": "Hallo! Ich bin <b>Mascote Arial</b> und spiele alle Spiele hier. Willst du einen Tipp?", "conhecer": "▶ Lern mich kennen"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "Schieß den Elfmeter in den Winkel oder halte ihn als Torwart in der letzten Minute! ⚽", "rec": "Elfmeter und Freistöße in 3D: Du schießt oder hältst und spielst sogar online mit einem Freund."}, "golaco": {"nome": "Golaço Total", "dica": "Futsal und Beachsoccer 5 gegen 5, mit Dribbling und aufgeladenem Schuss! ⚽", "rec": "Echter Futsal: Pass, Dribbling, aufgeladener Schuss und ein Turnier der Nationalteams. Zu zweit auf einem Handy spielbar."}, "volei": {"nome": "Vôlei Total", "dica": "Hast du in Vôlei Total schon den Super-Schmetterball ausgepackt? 🏐", "rec": "Hallenvolleyball 6 gegen 6 und Beachvolleyball 2 gegen 2, mit dem Super-Schmetterball. Auch zu zweit spielbar."}, "deicida": {"nome": "Deicida", "dica": "Ein Sterblicher gegen die Götter aus 11 Mythologien. Traust du dich? ⚔️", "rec": "Filmreife Action: ein Sterblicher gegen die Götter aus 11 Mythologien. Der Download ist kostenlos."}, "rota": {"nome": "Rota Estelar", "dica": "Rota Estelar hat 31 echte Planeten. Ab ins All? 🚀", "rec": "Raumschiff, riesige Bosse und 31 echte Planeten, von der Sonne bis zum fernsten Planeten."}, "xodo": {"nome": "Xodó", "dica": "Xodó ist ein virtuelles Haustier mit Tieren aus Brasilien, und es stirbt nie! 🐾", "rec": "Ein virtuelles Haustier wie die Schlüsselanhänger der 90er, mit Wasserschwein, Äffchen und Gürteltier. Und es stirbt nie."}, "esconde": {"nome": "Esconde-Esconde", "dica": "In Esconde-Esconde kannst du dich sogar hinter dem Mond verstecken! 🌙", "rec": "Verstecken an 24 Orten, gegen den Computer oder einen Freund auf demselben Handy."}, "turma": {"nome": "Turma Arial", "dica": "Turma Arial ist kostenlos: lost die Teams aus und zählt den Spielstand beim Kick! 👫", "rec": "Kostenlos: lost Teams aus, zählt den Spielstand und hat ein Minispiel von jedem Arial-Gamer-Spiel."}, "acervo": {"nome": "Acervo", "dica": "Sammelst du etwas? Acervo ordnet es und zeigt, was es wert ist! 🗂️", "rec": "Ordnet Uhren, Münzen, Briefmarken, Schallplatten und Karten und zeigt, was deine Sammlung wert ist."}}, "gostos": [["⚽ Fußball", ["gol", "golaco"]], ["🏐 Volleyball", ["volei"]], ["⚔️ Abenteuer", ["deicida"]], ["🚀 Weltraum", ["rota"]], ["🐾 Haustier", ["xodo"]], ["👫 Mit Freunden", ["turma", "esconde"]], ["🗂️ Sammeln", ["acervo"]]]},
    fr: {"ui": {"fechar": "Fermer la vidéo", "apresenta": "Salut, je suis Mascote Arial !", "joga": "Mascote joue à {n}", "verSeta": "Voir le jeu →", "conversar": "Discuter avec Mascote Arial", "ver": "Voir le jeu", "meVer": "▶ Regarde-moi jouer", "indica": "💬 Conseille-moi un jeu", "pergunta": "C'est parti ! Quel genre de jeu tu aimes ?", "seu": "Alors le tien, c'est <b>{n}</b> ! {r}", "outro": "Un autre", "recomecar": "↺ Recommencer", "oi": "Salut ! Je suis <b>Mascote Arial</b> et je joue à tous les jeux d'ici. Tu veux un conseil ?", "conhecer": "▶ Me découvrir"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "Tire le penalty en pleine lucarne, ou deviens gardien et arrête-le à la dernière minute ! ⚽", "rec": "Penalties et coups francs en 3D : tu tires ou tu arrêtes, et tu peux même jouer en ligne avec un ami."}, "golaco": {"nome": "Golaço Total", "dica": "Futsal et beach soccer à 5 contre 5, avec dribbles et tir chargé ! ⚽", "rec": "Du vrai futsal : passes, dribbles, tir chargé et tournoi des sélections. À deux sur le même téléphone."}, "volei": {"nome": "Vôlei Total", "dica": "Tu as déjà lâché le Super Smash dans Vôlei Total ? 🏐", "rec": "Volley en salle à 6 contre 6 et beach-volley à 2 contre 2, avec le Super Smash. Aussi à deux."}, "deicida": {"nome": "Deicida", "dica": "Un mortel contre les dieux de 11 mythologies. Tu oses ? ⚔️", "rec": "Action cinématographique : un mortel contre les dieux de 11 mythologies. Le téléchargement est gratuit."}, "rota": {"nome": "Rota Estelar", "dica": "Rota Estelar compte 31 vraies planètes. On part dans l'espace ? 🚀", "rec": "Un vaisseau, des boss géants et 31 vraies planètes, du Soleil à la planète la plus lointaine."}, "xodo": {"nome": "Xodó", "dica": "Xodó est un animal virtuel avec des animaux du Brésil, et il ne meurt jamais ! 🐾", "rec": "Un animal virtuel comme les porte-clés des années 90, avec capybara, ouistiti et tatou. Et il ne meurt jamais."}, "esconde": {"nome": "Esconde-Esconde", "dica": "Dans Esconde-Esconde, tu peux même te cacher derrière la lune ! 🌙", "rec": "Cache-cache dans 24 lieux, contre l'ordinateur ou un ami sur le même téléphone."}, "turma": {"nome": "Turma Arial", "dica": "Turma Arial est gratuit : il tire les équipes au sort et compte les points du match ! 👫", "rec": "Gratuit : tire les équipes au sort, compte les points et propose un mini-jeu de chaque jeu Arial Gamer."}, "acervo": {"nome": "Acervo", "dica": "Tu collectionnes quelque chose ? Acervo l'organise et montre combien ça vaut ! 🗂️", "rec": "Organise montres, pièces, timbres, vinyles et cartes, et montre combien vaut ta collection."}}, "gostos": [["⚽ Football", ["gol", "golaco"]], ["🏐 Volley", ["volei"]], ["⚔️ Aventure", ["deicida"]], ["🚀 Espace", ["rota"]], ["🐾 Animal virtuel", ["xodo"]], ["👫 Entre amis", ["turma", "esconde"]], ["🗂️ Collection", ["acervo"]]]},
    it: {"ui": {"fechar": "Chiudi il video", "apresenta": "Piacere, sono Mascote Arial!", "joga": "Mascote gioca a {n}", "verSeta": "Vedi il gioco →", "conversar": "Parla con Mascote Arial", "ver": "Vedi il gioco", "meVer": "▶ Guardami giocare", "indica": "💬 Consigliami un gioco", "pergunta": "Dai! Che tipo di gioco ti piace?", "seu": "Allora il tuo è <b>{n}</b>! {r}", "outro": "Un altro", "recomecar": "↺ Ricomincia", "oi": "Ciao! Sono <b>Mascote Arial</b> e gioco a tutti i giochi di qui. Vuoi un consiglio?", "conhecer": "▶ Conoscimi"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "Tira il rigore all'incrocio, o fai il portiere e paralo all'ultimo minuto! ⚽", "rec": "Rigori e punizioni in 3D: tiri o pari, e puoi anche giocare online con un amico."}, "golaco": {"nome": "Golaço Total", "dica": "Calcio a 5 e beach soccer 5 contro 5, con dribbling e tiro caricato! ⚽", "rec": "Calcio a 5 vero: passaggi, dribbling, tiro caricato e torneo delle nazionali. Si gioca in 2 sullo stesso telefono."}, "volei": {"nome": "Vôlei Total", "dica": "Hai già scatenato la Super Schiacciata in Vôlei Total? 🏐", "rec": "Pallavolo indoor 6 contro 6 e beach volley 2 contro 2, con la Super Schiacciata. Anche in 2."}, "deicida": {"nome": "Deicida", "dica": "Un mortale contro gli dèi di 11 mitologie. Ci stai? ⚔️", "rec": "Azione cinematografica: un mortale contro gli dèi di 11 mitologie. Scaricarlo è gratis."}, "rota": {"nome": "Rota Estelar", "dica": "In Rota Estelar ci sono 31 pianeti veri. Si parte per lo spazio? 🚀", "rec": "Astronave, boss giganti e 31 pianeti veri, dal Sole al pianeta più lontano."}, "xodo": {"nome": "Xodó", "dica": "Xodó è un animaletto virtuale con animali del Brasile, e non muore mai! 🐾", "rec": "Un animaletto virtuale come i portachiavi degli anni '90, con capibara, uistitì e armadillo. E non muore mai."}, "esconde": {"nome": "Esconde-Esconde", "dica": "In Esconde-Esconde ti puoi nascondere perfino dietro la luna! 🌙", "rec": "Nascondino in 24 luoghi, contro il computer o un amico sullo stesso telefono."}, "turma": {"nome": "Turma Arial", "dica": "Turma Arial è gratis: sorteggia le squadre e segna il punteggio della partita! 👫", "rec": "Gratis: sorteggia le squadre, segna il punteggio e ha un minigioco di ogni gioco Arial Gamer."}, "acervo": {"nome": "Acervo", "dica": "Collezioni qualcosa? Acervo la organizza e mostra quanto vale! 🗂️", "rec": "Organizza orologi, monete, francobolli, dischi e carte, e mostra quanto vale la tua collezione."}}, "gostos": [["⚽ Calcio", ["gol", "golaco"]], ["🏐 Pallavolo", ["volei"]], ["⚔️ Avventura", ["deicida"]], ["🚀 Spazio", ["rota"]], ["🐾 Animaletto", ["xodo"]], ["👫 Con gli amici", ["turma", "esconde"]], ["🗂️ Collezionare", ["acervo"]]]},
    ja: {"ui": {"fechar": "動画を閉じる", "apresenta": "はじめまして、Mascote Arialです！", "joga": "Mascoteが{n}をプレイ", "verSeta": "ゲームを見る →", "conversar": "Mascote Arialと話す", "ver": "ゲームを見る", "meVer": "▶ プレイを見る", "indica": "💬 おすすめを教えて", "pergunta": "いいね！どんなゲームが好き？", "seu": "それなら<b>{n}</b>がぴったり！{r}", "outro": "ほかのゲーム", "recomecar": "↺ 最初から", "oi": "やあ！ぼくは<b>Mascote Arial</b>。ここのゲームを全部遊んでいるよ。ヒントはいる？", "conhecer": "▶ ぼくを知る"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "PKをゴールの隅に決めるか、キーパーになって最後の1分で止めよう！⚽", "rec": "3DのPKとフリーキック。蹴るか止めるかを選べて、友だちとオンライン対戦もできるよ。"}, "golaco": {"nome": "Golaço Total", "dica": "フットサルとビーチサッカーの5対5。ドリブルとためシュートで勝負！⚽", "rec": "本格フットサル。パス、ドリブル、ためシュートに代表チームのトーナメント。1台のスマホで2人プレイもできるよ。"}, "volei": {"nome": "Vôlei Total", "dica": "Vôlei Totalのスーパースパイク、もう決めた？🏐", "rec": "インドアの6人制とビーチの2人制、スーパースパイク付き。2人プレイもできるよ。"}, "deicida": {"nome": "Deicida", "dica": "ひとりの人間が11の神話の神々に挑む。やってみる？⚔️", "rec": "映画のようなアクション。ひとりの人間が11の神話の神々に立ち向かう。ダウンロードは無料だよ。"}, "rota": {"nome": "Rota Estelar", "dica": "Rota Estelarには本物の惑星が31個。宇宙へ出発する？🚀", "rec": "宇宙船、巨大なボス、そして太陽からいちばん遠い惑星まで、本物の惑星が31個。"}, "xodo": {"nome": "Xodó", "dica": "Xodóはブラジルの動物たちのバーチャルペット。しかも絶対に死なないよ！🐾", "rec": "90年代のキーホルダーみたいなバーチャルペット。カピバラ、マーモセット、アルマジロがいて、死なないよ。"}, "esconde": {"nome": "Esconde-Esconde", "dica": "Esconde-Escondeなら月の裏にだって隠れられる！🌙", "rec": "24か所でかくれんぼ。コンピューターとも、1台のスマホで友だちとも遊べるよ。"}, "turma": {"nome": "Turma Arial", "dica": "Turma Arialは無料。チーム分けも試合のスコアもおまかせ！👫", "rec": "無料。チーム分け、スコア記録、それにArial Gamerの全ゲームのミニゲームが入っているよ。"}, "acervo": {"nome": "Acervo", "dica": "何か集めてる？Acervoなら整理して、価値もわかるよ！🗂️", "rec": "時計、コイン、切手、レコード、カードを整理して、コレクションの価値を教えてくれるよ。"}}, "gostos": [["⚽ サッカー", ["gol", "golaco"]], ["🏐 バレー", ["volei"]], ["⚔️ アクション", ["deicida"]], ["🚀 宇宙", ["rota"]], ["🐾 ペット", ["xodo"]], ["👫 みんなで", ["turma", "esconde"]], ["🗂️ コレクション", ["acervo"]]]},
    zh: {"ui": {"fechar": "关闭视频", "apresenta": "你好，我是 Mascote Arial！", "joga": "Mascote 玩 {n}", "verSeta": "查看游戏 →", "conversar": "和 Mascote Arial 聊天", "ver": "查看游戏", "meVer": "▶ 看我玩", "indica": "💬 给我推荐游戏", "pergunta": "好呀！你喜欢哪种游戏？", "seu": "那最适合你的是 <b>{n}</b>！{r}", "outro": "换一个", "recomecar": "↺ 重新开始", "oi": "你好！我是 <b>Mascote Arial</b>，这里的游戏我全都玩过。想听个建议吗？", "conhecer": "▶ 认识我"}, "jogos": {"gol": {"nome": "Gol de Placa", "dica": "把点球踢进死角，或者当门将在最后一分钟扑出来！⚽", "rec": "3D点球和任意球：你可以射门也可以扑救，还能和朋友在线对战。"}, "golaco": {"nome": "Golaço Total", "dica": "五人制室内足球和沙滩足球，盘带过人加蓄力射门！⚽", "rec": "地道的五人制足球：传球、过人、蓄力射门，还有国家队锦标赛。一部手机就能两人对战。"}, "volei": {"nome": "Vôlei Total", "dica": "你在 Vôlei Total 里放出超级扣杀了吗？🏐", "rec": "六人制室内排球和二人制沙滩排球，还有超级扣杀。也能两人一起玩。"}, "deicida": {"nome": "Deicida", "dica": "一个凡人对抗11个神话的众神。敢来吗？⚔️", "rec": "电影般的动作游戏：一个凡人对抗11个神话的众神。免费下载。"}, "rota": {"nome": "Rota Estelar", "dica": "Rota Estelar 里有31颗真实的行星。出发去太空吗？🚀", "rec": "飞船、巨型首领和31颗真实的行星，从太阳一直到最遥远的行星。"}, "xodo": {"nome": "Xodó", "dica": "Xodó 是有巴西动物的电子宠物，而且永远不会死！🐾", "rec": "像90年代钥匙扣那样的电子宠物，有水豚、狨猴和犰狳。而且永远不会死。"}, "esconde": {"nome": "Esconde-Esconde", "dica": "在 Esconde-Esconde 里，连月亮后面都能藏！🌙", "rec": "在24个地点玩捉迷藏，可以对战电脑，也能和朋友用同一部手机对战。"}, "turma": {"nome": "Turma Arial", "dica": "Turma Arial 免费：帮你分队，还能记录比赛比分！👫", "rec": "免费：分队、记分，还有 Arial Gamer 每款游戏的小游戏。"}, "acervo": {"nome": "Acervo", "dica": "你在收藏什么吗？Acervo 帮你整理，还告诉你值多少钱！🗂️", "rec": "整理手表、硬币、邮票、唱片和卡牌，并告诉你收藏值多少钱。"}}, "gostos": [["⚽ 足球", ["gol", "golaco"]], ["🏐 排球", ["volei"]], ["⚔️ 冒险", ["deicida"]], ["🚀 太空", ["rota"]], ["🐾 电子宠物", ["xodo"]], ["👫 和朋友一起", ["turma", "esconde"]], ["🗂️ 收藏", ["acervo"]]]}
  };
  const LG = (() => { const l = (document.documentElement.lang || 'pt').slice(0, 2).toLowerCase(); return I18N[l] ? l : 'pt'; })();
  const T = I18N[LG];
  const SLUG = {"gol": "gol-de-placa", "golaco": "golaco", "volei": "volei-total", "deicida": "deicida", "rota": "rota-estelar", "xodo": "xodo", "esconde": "esconde-esconde", "turma": "turma", "acervo": "acervo"};
  const link = (id) => (LG === 'pt' ? '/' : `/${LG}/`) + SLUG[id] + '/';
  // página do mascote no idioma: fora dela (na home), o robô é um link para ela
  const PAG = (LG === 'pt' ? '/' : `/${LG}/`) + 'mascote/';
  const NA_PAG = location.pathname === PAG || location.pathname === PAG + 'index.html';
  const VER_PAG = {"pt": "Ver a página do Mascote Arial", "en": "See Mascote Arial's page", "es": "Ver la página de Mascote Arial", "de": "Seite von Mascote Arial ansehen", "fr": "Voir la page de Mascote Arial", "it": "Vedi la pagina di Mascote Arial", "ja": "Mascote Arialのページを見る", "zh": "查看 Mascote Arial 的页面"}[LG];
  // pasta dos vídeos por idioma (media/mascote/<pasta>/<id>.mp4): en e es têm os seus, de/fr/it/ja/zh usam os em inglês, pt usa a raiz
  const VID_LG = { en: 'en', es: 'es', de: 'en', fr: 'en', it: 'en', ja: 'en', zh: 'en' };
  const pasta = (id) => (VID_LG[LG] && (id === 'apresenta' || id in SLUG) ? VID_LG[LG] + '/' : '');

  // datas especiais, pela data do aparelho: gorro de Natal de 01/12 a 26/12 (todo ano) e fogos de 31/12/2026 a 01/01/2027.
  // Para testar: ?epoca=natal, ?epoca=ano-novo ou ?epoca=nenhuma. Os vídeos de época são narrados em português.
  const EPOCA = (() => {
    const q = new URLSearchParams(location.search).get('epoca');
    if (q === 'natal' || q === 'ano-novo') return q;
    if (q === 'nenhuma') return '';
    const h = new Date(), a = h.getFullYear(), m = h.getMonth() + 1, d = h.getDate();
    if (m === 12 && d <= 26) return 'natal';
    if ((a === 2026 && m === 12 && d === 31) || (a === 2027 && m === 1 && d === 1)) return 'ano-novo';
    return '';
  })();
  const EP_TX = {"pt": {"natal": "Feliz Natal! Quer ver eu jogar na neve?", "ano": "Feliz 2027! Bora ver a virada?", "btn": "▶ Ver o vídeo", "legNatal": "Feliz Natal do Mascote Arial", "legAno": "Feliz 2027 com o Mascote Arial"}, "en": {"natal": "Merry Christmas! Want to see me play in the snow?", "ano": "Happy 2027! Shall we watch the countdown together?", "btn": "▶ Watch the video", "legNatal": "Merry Christmas from Mascote Arial (in Portuguese)", "legAno": "Happy 2027 with Mascote Arial (in Portuguese)"}, "es": {"natal": "¡Feliz Navidad! ¿Quieres verme jugar en la nieve?", "ano": "¡Feliz 2027! ¿Vemos juntos el Año Nuevo?", "btn": "▶ Ver el video", "legNatal": "Feliz Navidad de Mascote Arial (en portugués)", "legAno": "Feliz 2027 con Mascote Arial (en portugués)"}, "de": {"natal": "Frohe Weihnachten! Willst du sehen, wie ich im Schnee spiele?", "ano": "Frohes 2027! Schauen wir zusammen ins neue Jahr?", "btn": "▶ Video ansehen", "legNatal": "Frohe Weihnachten von Mascote Arial (auf Portugiesisch)", "legAno": "Frohes 2027 mit Mascote Arial (auf Portugiesisch)"}, "fr": {"natal": "Joyeux Noël ! Tu veux me voir jouer dans la neige ?", "ano": "Bonne année 2027 ! On fête le passage ensemble ?", "btn": "▶ Voir la vidéo", "legNatal": "Joyeux Noël de Mascote Arial (en portugais)", "legAno": "Bonne année 2027 avec Mascote Arial (en portugais)"}, "it": {"natal": "Buon Natale! Vuoi vedermi giocare nella neve?", "ano": "Felice 2027! Festeggiamo insieme il nuovo anno?", "btn": "▶ Guarda il video", "legNatal": "Buon Natale da Mascote Arial (in portoghese)", "legAno": "Felice 2027 con Mascote Arial (in portoghese)"}, "ja": {"natal": "メリークリスマス！雪の中で遊ぶところ、見る？", "ano": "ハッピー2027！一緒に年越しを見よう？", "btn": "▶ 動画を見る", "legNatal": "Mascote Arialからメリークリスマス（ポルトガル語）", "legAno": "Mascote Arialとハッピー2027（ポルトガル語）"}, "zh": {"natal": "圣诞快乐！想看我在雪地里玩吗？", "ano": "2027 快乐！一起看跨年吧？", "btn": "▶ 看视频", "legNatal": "Mascote Arial 祝你圣诞快乐（葡萄牙语）", "legAno": "和 Mascote Arial 一起迎接 2027（葡萄牙语）"}};
  const EP = EP_TX[LG] || EP_TX.pt;
  const EP_LEG = { 'natal': EP.legNatal, 'ano-novo': EP.legAno };

  const JOGOS = T.jogos;
  const GOSTOS = T.gostos;

  const ROBO = `<svg viewBox="30 24 240 296" aria-hidden="true" focusable="false">
<defs><linearGradient id="mg-ouro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe28a"/><stop offset="1" stop-color="#eb9a14"/></linearGradient>
<radialGradient id="mg-tela" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#3b4ca6"/><stop offset="1" stop-color="#121842"/></radialGradient>
<linearGradient id="mg-azul" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f53be"/><stop offset="1" stop-color="#28368c"/></linearGradient></defs>
<g class="m-corpo">
<line class="m-antena" x1="150" y1="80" x2="150" y2="54" stroke="#1b1238" stroke-width="5" stroke-linecap="round"/>
<path class="m-estrela" d="M150 30 Q150 44 164 44 Q150 44 150 58 Q150 44 136 44 Q150 44 150 30Z" fill="#ff5fa8" stroke="#1b1238" stroke-width="2.5" stroke-linejoin="round"/>
<g class="m-braco"><path d="M104 232 Q72 222 64 190" fill="none" stroke="#1b1238" stroke-width="20" stroke-linecap="round"/><path d="M104 232 Q72 222 64 190" fill="none" stroke="url(#mg-azul)" stroke-width="12" stroke-linecap="round"/><circle cx="63" cy="184" r="12" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/></g>
<path d="M196 232 Q226 246 230 270" fill="none" stroke="#1b1238" stroke-width="20" stroke-linecap="round"/><path d="M196 232 Q226 246 230 270" fill="none" stroke="url(#mg-azul)" stroke-width="12" stroke-linecap="round"/><circle cx="231" cy="275" r="12" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="116" y="278" width="24" height="26" rx="8" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="3.5"/><rect x="160" y="278" width="24" height="26" rx="8" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="108" y="298" width="38" height="16" rx="8" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/><rect x="154" y="298" width="38" height="16" rx="8" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="98" y="204" width="104" height="84" rx="28" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="4"/>
<g class="m-marca"><defs><linearGradient id="mg-ouro-assin" gradientUnits="userSpaceOnUse" x1="0" y1="-105.9" x2="0" y2="57.3"><stop offset="0" stop-color="#ffe28a"/><stop offset="1" stop-color="#eb9a14"/></linearGradient><linearGradient id="mg-ouro-gamer" gradientUnits="userSpaceOnUse" x1="0" y1="264.8" x2="0" y2="277"><stop offset="0" stop-color="#ffe28a"/><stop offset="1" stop-color="#eb9a14"/></linearGradient><g id="mg-assin"><path d="M30.60 23.20Q-0.20 20.60-0.20-8.40Q-0.20-25.60 10.60-44.80Q17-56.40 26.70-67.40Q36.40-78.40 47.90-87.30Q59.40-96.20 71.50-101.40Q83.60-106.60 94.80-106.60Q114.60-106.60 114.60-92Q114.60-82.20 108.60-70.20Q102.60-58.20 96.40-55Q95.80-54.80 95-54.80Q94.40-54.80 94.40-55.20L101-66Q107.80-77.20 107.80-85.60Q107.80-91.60 104.60-97Q101.40-102.40 93.20-102.40Q83.20-102.40 72.70-96.80Q62.20-91.20 52.40-82Q42.60-72.80 34.60-61.70Q26.60-50.60 21.80-39.80Q11.60-16.80 11.60-2.60Q11.60 18.80 33.40 18.80Q54.20 18.80 89.80-8Q98-14.20 110.90-25.40Q123.80-36.60 141.20-52.60Q138.80-52.40 135.20-52.10Q131.60-51.80 126.80-51Q124.80-50.60 123-50.30Q121.20-50 119.60-50Q115.60-50.40 116.20-52Q117-59.40 123.80-59.40Q130-58.60 135.50-58.20Q141-57.80 146-57.80Q153.80-65 166.70-77.90Q179.60-90.80 197.40-109.60Q220.40-133.80 225.40-133.80Q227.60-133.80 227.60-129.80Q227.60-128.20 227.20-125.80Q226.80-123.40 226-120.20Q224-112.60 221.80-111Q215.60-106.60 211.50-99.70Q207.40-92.80 203.20-84.40Q199-75.80 195.50-69.10Q192-62.40 189.20-57.20L208.60-57.60Q215.80-57.60 215.80-56.60Q215.80-56.40 215.40-56Q212-53.80 186.60-52Q168-15.80 168-2.40Q168 6.80 173.80 6.80Q176 6.80 179.40 4Q182.60 1.40 183.40 1.40Q183.40 1 183.60 1.20Q183.80 1.40 183.40 1.40Q182.40 5 177.50 7.90Q172.60 10.80 167.20 10.80Q162.20 10.80 160.60 7.60Q159 4.40 159-1.20Q159-21.40 174.40-52.60L150.40-52Q123.60-25.80 96.60-6Q53.60 25.20 30.60 23.20M154-58L176.20-57.80Q178.60-62.40 185.80-74.50Q193-86.60 205.20-106L154-58M244.80 1Q236.20 1 233-3.50Q229.80-8 229.80-15.60Q229.80-24 235-35.60Q237-40.20 239.20-43.90Q241.40-47.60 243.80-50.80Q243-50.60 242.40-50.60Q241.80-50.60 241.20-50.60Q236.40-50.60 233.20-57.40L218.40-38.20Q206.60-22.80 204-22.80Q203-22.80 203-23.60Q203-24.60 204-26.20Q204.60-27.40 206.40-29.40Q214-38.20 220.40-46.80Q226.80-55.40 231-63.60Q235.60-81 242.60-81Q247.20-81 247.20-76.80Q247.20-73 242.20-66.80Q237.40-60.60 237.40-60.40Q237.40-56.20 243.60-56.20Q247.20-56.20 251.60-58.80L256.80-62Q257.20-62.20 258-62.20Q260.40-62.20 262.20-60.20Q264-58.20 263.40-56.60L249.60-39.20Q236.80-22.80 236.80-12.80Q236.80-3.80 245.60-3.80Q251.60-3.80 258.50-7.40Q265.40-11 271.90-16.30Q278.40-21.60 282.80-26.60L287.60-32.20Q288-32.60 288.60-33.20Q289.20-33.80 289.60-33.80Q291-33.80 291-32.40Q291-32 290.60-31Q290.20-30 289.20-28.80L282.80-21.60Q278.20-16.40 271.50-11.10Q264.80-5.80 257.70-2.40Q250.60 1 244.80 1M327-68.80Q323.60-68.80 321.10-71Q318.60-73.20 318.60-76Q318.60-81.60 326.20-81.60Q329-81.60 331.80-79.70Q334.60-77.80 334.60-75Q334.60-72.60 332-70.70Q329.40-68.80 327-68.80M290 2.20Q285.60 2.20 282.70-0.70Q279.80-3.60 279.80-11Q279.80-15.20 281.70-20.70Q283.60-26.20 286.50-31.80Q289.40-37.40 292.20-41.80Q303.40-60 310.60-60.20Q312.40-60.20 315-58.70Q317.60-57.20 317.60-55.40Q317.60-55.40 302.40-35.80Q287.40-16.40 287.40-8.20Q287.40-1.80 292.40-1.80Q295.60-1.80 300.70-4.50Q305.80-7.20 311.40-11.40Q317-15.60 322.10-20.40Q327.20-25.20 330.40-29.20Q332.40-31.80 333.90-32.80Q335.40-33.80 335.80-33.80Q336.60-33.80 336.60-32.60Q336.60-31.60 334.30-28.60Q332-25.60 328-21.60Q323.20-16.80 317.40-11.20Q311.60-5.60 304.80-1.70Q298 2.20 290 2.20M341.40 1Q336.60 1 331.80-2.40Q327-5.80 326.40-10.40Q324.40-25.80 345.80-47Q367-68.20 384-68.20Q388.60-68.20 391.20-66Q392.60-64.60 393.30-62.20Q394-59.80 394.40-59.80Q395.20-59.80 395.80-60.10Q396.40-60.40 397.20-60.40Q399.60-60.40 401.40-58.60Q403.20-56.80 403.40-55.40Q403.60-55 390.60-35.60Q377.60-16.60 378.80-9.80Q379.80-5.20 383.20-5.20Q393.60-5.20 421.20-39.60Q421.80-40.40 422.40-40.40Q423.40-40.40 423.40-39Q423.40-37.40 421.60-35Q396.20-0.80 382.60-0.80Q380.80-0.80 379.20-1.40Q370.40-4.80 370.40-14.60Q370.40-18 371.20-21.40L358.80-9.40Q353.20-3.80 348.70-1.40Q344.20 1 341.40 1M339.60-3.40Q351.20-3.40 371.20-28.80L392.40-58Q390.80-60.80 387.20-60.80Q375-60.80 354.20-41.20Q332.60-21.20 334.80-8.20Q335.80-3.40 339.60-3.40M425.60 0.40Q419.80 0.40 414.80-2.50Q409.80-5.40 409.80-12.20Q409.80-21.60 416.50-34.60Q423.20-47.60 431.80-61.60Q455.20-99.60 465-99.60Q467-99.60 469.10-98.10Q471.20-96.60 471.40-94.80L457.40-76Q449.20-65 442.60-55.70Q436-46.40 431.20-39Q428.80-35.20 425.80-30.40Q422.80-25.60 420.50-20.50Q418.20-15.40 418.20-10.20Q418.20-7.80 419.60-5.90Q421-4 424.60-4Q431-4 441.40-10.90Q451.80-17.80 462-30Q463-31.20 464.20-32.20Q465.40-33.20 466.20-33.20Q467.20-33.20 467.20-32Q467.20-31.40 465.90-29.70Q464.60-28 463.80-27L459-21.60Q455-17.20 449.50-12Q444-6.80 437.90-3.20Q431.80 0.40 425.60 0.40"/><path d="M 9.232000000000001 45.2 C 188.44 59.2 367.648 53.2 509.128 -4.799999999999997 C 367.648 60.2 188.44 66.2 9.232000000000001 45.2 Z"/></g></defs><g transform="translate(150 235) scale(0.179718) translate(-254.45 24.30) rotate(-5 235.6 -55.3)" stroke-linejoin="round" stroke-linecap="round"><use href="#mg-assin" fill="#1b1238" stroke="#1b1238" stroke-width="17.25"/><use href="#mg-assin" fill="url(#mg-ouro-assin)" stroke="url(#mg-ouro-assin)" stroke-width="5.01"/></g><text x="150" y="277" text-anchor="middle" font-family="'Baloo 2','Trebuchet MS',sans-serif" font-weight="800" font-size="17" letter-spacing="2.5" fill="url(#mg-ouro-gamer)" stroke="#1b1238" stroke-width="3" stroke-linejoin="round" paint-order="stroke">GAMER</text></g>
<rect x="40" y="82" width="220" height="122" rx="58" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="4"/>
<rect x="92" y="98" width="116" height="90" rx="18" fill="url(#mg-tela)" stroke="#1b1238" stroke-width="3"/>
<g class="m-rosto">
<g class="m-olhos"><ellipse cx="128" cy="138" rx="13" ry="17" fill="#fff"/><ellipse cx="172" cy="138" rx="13" ry="17" fill="#fff"/>
<g class="m-pupilas"><circle cx="131" cy="141" r="7.5" fill="#1b1238"/><circle cx="175" cy="141" r="7.5" fill="#1b1238"/><circle cx="134" cy="136" r="2.6" fill="#fff"/><circle cx="178" cy="136" r="2.6" fill="#fff"/></g></g>
<ellipse cx="110" cy="164" rx="7" ry="4" fill="#ff5fa8" opacity=".65"/><ellipse cx="190" cy="164" rx="7" ry="4" fill="#ff5fa8" opacity=".65"/>
<path class="m-sorriso" d="M134 164 Q150 178 166 164" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/>
<path class="m-fala" d="M136 161 Q150 186 164 161Z" fill="#ff6fae" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>
</g>
<g class="m-feliz"><path d="M115 143 L128 128 L141 143 M159 143 L172 128 L185 143" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M131 155 L169 155 Q169 175 150 175 Q131 175 131 155Z" fill="#ff6fae" stroke="#fff" stroke-width="3"/></g>
<path d="M59 126 h14 v9 h9 v14 h-9 v9 h-14 v-9 h-9 v-14 h9z" fill="#fff" stroke="#1b1238" stroke-width="3" stroke-linejoin="round"/>
<circle cx="234" cy="130" r="8" fill="#f9ce34" stroke="#1b1238" stroke-width="2.5"/><circle cx="222" cy="143" r="8" fill="#ff5fa8" stroke="#1b1238" stroke-width="2.5"/><circle cx="246" cy="143" r="8" fill="#3ccf5a" stroke="#1b1238" stroke-width="2.5"/><circle cx="234" cy="156" r="8" fill="#5b8cff" stroke="#1b1238" stroke-width="2.5"/>
</g></svg>`;
  const GORRO = '<g class="m-gorro"><path d="M70 80 C78 24,128 -4,180 4 C222 10,252 32,262 62 L246 66 C236 48,218 38,202 38 C214 52,228 66,230 80Z" fill="#d9303c" stroke="#1b1238" stroke-width="4" stroke-linejoin="round"/><path d="M104 56 C118 30,150 16,176 16" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/><circle cx="258" cy="70" r="17" fill="#fff" stroke="#1b1238" stroke-width="3.5"/><rect x="52" y="60" width="196" height="36" rx="18" fill="#fff" stroke="#1b1238" stroke-width="4"/></g>';
  const ROBO_EP = EPOCA === 'natal' ? ROBO.replace('</g></svg>', GORRO + '</g></svg>') : ROBO;

  // ---------- janela do vídeo ----------
  let modal;
  function abrirVideo(id, depois) {
    if (!modal) {
      modal = document.createElement('dialog');
      modal.className = 'masc-modal';
      modal.innerHTML = '<button class="masc-fechar" type="button" aria-label="' + T.ui.fechar + '">×</button><video controls playsinline preload="none"></video><p class="masc-legenda"></p>';
      document.body.appendChild(modal);
      const v = modal.querySelector('video');
      modal.querySelector('.masc-fechar').addEventListener('click', () => modal.close());
      modal.addEventListener('click', (e) => { if (e.target === modal) modal.close(); });
      modal.addEventListener('close', () => { v.pause(); v.removeAttribute('src'); v.load(); });
    }
    const v = modal.querySelector('video');
    const nome = id === 'apresenta' ? T.ui.apresenta : EP_LEG[id] ? EP_LEG[id] : T.ui.joga.replace('{n}', JOGOS[id] ? JOGOS[id].nome : '');
    v.poster = `/media/mascote/${pasta(id)}${id}.jpg`;
    v.src = `/media/mascote/${pasta(id)}${id}.mp4`;
    v.setAttribute('aria-label', nome);
    const leg = modal.querySelector('.masc-legenda');
    leg.innerHTML = '';
    leg.append(nome);
    if (JOGOS[id]) { const a = document.createElement('a'); a.href = link(id); a.textContent = T.ui.verSeta; a.addEventListener('click', () => modal.close()); leg.append(' · ', a); }
    modal.showModal();
    v.play().catch(() => {});
    if (depois) modal.addEventListener('close', depois, { once: true });
  }
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-mascote-video]');
    if (!b) return;
    e.preventDefault();
    abrirVideo(b.dataset.mascoteVideo);
  });

  // com mouse, passar o mouse num cartão já toca o vídeo ali mesmo (sem som, em loop), como os cartões da home;
  // o clique continua abrindo a janela com som. No celular e com "reduzir movimento" fica só o clique.
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !reduce) {
    const css = document.createElement('style');
    css.textContent = '.masc-previa { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; transition: opacity .25s; pointer-events: none }'
      + ' .masc-card.previa .masc-previa { opacity: 1 } .masc-card.previa::after { opacity: 0 } .masc-card span { z-index: 1 }';
    document.head.appendChild(css);
    document.querySelectorAll('.masc-card[data-mascote-video]').forEach((c) => {
      let v = null, dentro = false;
      c.addEventListener('mouseenter', () => {
        dentro = true;
        if (!v) {
          const id = c.dataset.mascoteVideo;
          v = document.createElement('video');
          v.className = 'masc-previa';
          v.muted = true; v.defaultMuted = true; v.loop = true; v.playsInline = true; v.preload = 'auto';
          v.setAttribute('aria-hidden', 'true');
          v.src = `/media/mascote/${pasta(id)}${id}.mp4`;
          c.querySelector('img').after(v);
        }
        v.currentTime = 0;
        v.play().then(() => { if (dentro) c.classList.add('previa'); else v.pause(); }).catch(() => {});
      });
      const parar = () => { dentro = false; c.classList.remove('previa'); if (v) v.pause(); };
      c.addEventListener('mouseleave', parar);
      c.addEventListener('click', parar);
    });
  }

  // ---------- o mascote que conversa ----------
  function montar(el) {
    const classe = `masc-bot${EPOCA ? ' ' + EPOCA : ''}`, pulo0 = `<span class="masc-pulo">${ROBO_EP}</span>`;
    el.innerHTML = (NA_PAG ? `<button class="${classe}" type="button" aria-label="${T.ui.conversar}">${pulo0}</button>`
                           : `<a class="${classe}" href="${PAG}" aria-label="${VER_PAG}" title="${VER_PAG}">${pulo0}</a>`) + `
<div class="masc-balao"><p class="masc-fala" aria-live="polite"></p><div class="masc-acoes"></div></div>`;
    const bot = el.querySelector('.masc-bot'), pulo = el.querySelector('.masc-pulo');
    const fala = el.querySelector('.masc-fala'), acoes = el.querySelector('.masc-acoes');
    const pupilas = el.querySelector('.m-pupilas');
    let timer = 0, digita = 0, dicaI = Math.floor(Math.random() * 9);

    const comemora = () => {
      if (reduce) return;
      pulo.classList.remove('pula'); void pulo.offsetWidth; pulo.classList.add('pula');
      bot.classList.add('feliz'); setTimeout(() => bot.classList.remove('feliz'), 1400);
    };
    // escreve a fala aos poucos, com a boca mexendo
    const diz = (html) => {
      clearInterval(digita);
      fala.innerHTML = html;
      if (reduce) return;
      const total = fala.textContent.length;
      const nos = []; const w = document.createTreeWalker(fala, NodeFilter.SHOW_TEXT); while (w.nextNode()) nos.push([w.currentNode, w.currentNode.textContent]);
      nos.forEach(([n]) => (n.textContent = ''));
      let k = 0; bot.classList.add('falando');
      digita = setInterval(() => {
        k += 2; let r = k;
        for (const [n, t] of nos) { n.textContent = t.slice(0, Math.max(0, r)); r -= t.length; }
        if (k >= total) { clearInterval(digita); bot.classList.remove('falando'); }
      }, 22);
    };
    const botao = (rotulo, fn, cls = '') => { const b = document.createElement('button'); b.type = 'button'; b.className = cls; b.textContent = rotulo; b.addEventListener('click', fn); return b; };
    const ancora = (rotulo, href, cls = '') => { const a = document.createElement('a'); a.href = href; a.className = cls; a.textContent = rotulo; return a; };

    let dicaN = 0;
    const epoca = () => {
      diz(EPOCA === 'natal' ? EP.natal : EP.ano); comemora();
      acoes.replaceChildren(botao(EP.btn, () => abrirVideo(EPOCA)), botao(T.ui.indica, perguntar, 'sec'));
      clearTimeout(timer); timer = setTimeout(dica, 8000);
    };
    const dica = () => {
      if (EPOCA && ++dicaN % 5 === 0) return epoca();
      const ids = ['deicida', 'labirinto', 'estilo', 'golaco', 'volei', 'xodo', 'rota', 'gol', 'esconde', 'gelada', 'turma', 'acervo', 'financas'].filter((k) => JOGOS[k]); const id = ids[dicaI++ % ids.length];
      diz(JOGOS[id].dica.replace(JOGOS[id].nome, `<b>${JOGOS[id].nome}</b>`));
      acoes.replaceChildren(ancora(T.ui.ver, link(id)), botao(T.ui.meVer, () => abrirVideo(id), 'sec'), botao(T.ui.indica, perguntar, 'sec'));
      clearTimeout(timer); timer = setTimeout(dica, 7000);
    };
    const perguntar = () => {
      clearTimeout(timer); comemora();
      diz(T.ui.pergunta);
      acoes.replaceChildren(...GOSTOS.map(([r, ids]) => botao(r, () => indicar(ids, 0))));
    };
    const indicar = (ids, i) => {
      clearTimeout(timer); comemora();
      const id = ids[i % ids.length], j = JOGOS[id];
      diz(T.ui.seu.replace('{n}', j.nome).replace('{r}', j.rec));
      const lista = [ancora(T.ui.ver, link(id)), botao(T.ui.meVer, () => abrirVideo(id), 'sec')];
      if (ids.length > 1) lista.push(botao(T.ui.outro, () => indicar(ids, i + 1), 'sec'));
      lista.push(botao(T.ui.recomecar, perguntar, 'sec'));
      acoes.replaceChildren(...lista);
    };

    if (NA_PAG) bot.addEventListener('click', perguntar);
    bot.addEventListener('pointerenter', comemora);
    el.addEventListener('focusin', () => clearTimeout(timer));
    // os olhos seguem o mouse (ou o dedo)
    if (!reduce) addEventListener('pointermove', (e) => {
      const r = bot.getBoundingClientRect(); if (!r.width) return;
      const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height * 0.36);
      const d = Math.hypot(dx, dy) || 1, m = Math.min(1, d / 300);
      pupilas.setAttribute('transform', `translate(${((dx / d) * 4.5 * m).toFixed(1)} ${((dy / d) * 5 * m).toFixed(1)})`);
    }, { passive: true });

    if (EPOCA) { epoca(); return; }
    diz(T.ui.oi);
    acoes.replaceChildren(botao(T.ui.indica, perguntar), botao(T.ui.conhecer, () => abrirVideo('apresenta'), 'sec'));
    timer = setTimeout(dica, 6500);
  }
  document.querySelectorAll('[data-mascote]').forEach(montar);
})();
