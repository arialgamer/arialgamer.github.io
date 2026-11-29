// Mascote Arial: o robozinho "cabeça de console" que conversa com quem visita o site.
// Fala o idioma da página; "Ver o jogo" abre a página do jogo naquele idioma.
// - #mascote-topo: o mascote acena, dá dicas dos jogos e, se a pessoa clicar, recomenda um jogo e mostra o vídeo dele jogando.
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

  const JOGOS = T.jogos;
  const GOSTOS = T.gostos;

  const ROBO = `<svg viewBox="30 24 240 296" aria-hidden="true" focusable="false">
<defs><linearGradient id="mg-ouro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe28a"/><stop offset="1" stop-color="#eb9a14"/></linearGradient>
<radialGradient id="mg-tela" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#3b4ca6"/><stop offset="1" stop-color="#121842"/></radialGradient>
<linearGradient id="mg-azul" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f53be"/><stop offset="1" stop-color="#28368c"/></linearGradient></defs>
<g class="m-corpo">
<line x1="150" y1="80" x2="150" y2="54" stroke="#1b1238" stroke-width="5" stroke-linecap="round"/>
<path class="m-estrela" d="M150 30 Q150 44 164 44 Q150 44 150 58 Q150 44 136 44 Q150 44 150 30Z" fill="#ff5fa8" stroke="#1b1238" stroke-width="2.5" stroke-linejoin="round"/>
<g class="m-braco"><path d="M104 232 Q72 222 64 190" fill="none" stroke="#1b1238" stroke-width="20" stroke-linecap="round"/><path d="M104 232 Q72 222 64 190" fill="none" stroke="url(#mg-azul)" stroke-width="12" stroke-linecap="round"/><circle cx="63" cy="184" r="12" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/></g>
<path d="M196 232 Q226 246 230 270" fill="none" stroke="#1b1238" stroke-width="20" stroke-linecap="round"/><path d="M196 232 Q226 246 230 270" fill="none" stroke="url(#mg-azul)" stroke-width="12" stroke-linecap="round"/><circle cx="231" cy="275" r="12" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="116" y="278" width="24" height="26" rx="8" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="3.5"/><rect x="160" y="278" width="24" height="26" rx="8" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="108" y="298" width="38" height="16" rx="8" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/><rect x="154" y="298" width="38" height="16" rx="8" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3.5"/>
<rect x="98" y="204" width="104" height="84" rx="28" fill="url(#mg-azul)" stroke="#1b1238" stroke-width="4"/>
<circle cx="150" cy="242" r="15" fill="url(#mg-ouro)" stroke="#1b1238" stroke-width="3"/><path d="M150 232 Q150 242 160 242 Q150 242 150 252 Q150 242 140 242 Q150 242 150 232Z" fill="#fff"/>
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
    const nome = id === 'apresenta' ? T.ui.apresenta : T.ui.joga.replace('{n}', JOGOS[id] ? JOGOS[id].nome : '');
    v.poster = `/media/mascote/${id}.jpg`;
    v.src = `/media/mascote/${id}.mp4`;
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

  // ---------- o mascote que conversa ----------
  function montar(el) {
    el.innerHTML = `<button class="masc-bot" type="button" aria-label="${T.ui.conversar}"><span class="masc-pulo">${ROBO}</span></button>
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

    const dica = () => {
      const ids = Object.keys(JOGOS); const id = ids[dicaI++ % ids.length];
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

    bot.addEventListener('click', perguntar);
    bot.addEventListener('pointerenter', comemora);
    el.addEventListener('focusin', () => clearTimeout(timer));
    // os olhos seguem o mouse (ou o dedo)
    if (!reduce) addEventListener('pointermove', (e) => {
      const r = bot.getBoundingClientRect(); if (!r.width) return;
      const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height * 0.36);
      const d = Math.hypot(dx, dy) || 1, m = Math.min(1, d / 300);
      pupilas.setAttribute('transform', `translate(${((dx / d) * 4.5 * m).toFixed(1)} ${((dy / d) * 5 * m).toFixed(1)})`);
    }, { passive: true });

    diz(T.ui.oi);
    acoes.replaceChildren(botao(T.ui.indica, perguntar), botao(T.ui.conhecer, () => abrirVideo('apresenta'), 'sec'));
    timer = setTimeout(dica, 6500);
  }
  document.querySelectorAll('[data-mascote]').forEach(montar);
})();
