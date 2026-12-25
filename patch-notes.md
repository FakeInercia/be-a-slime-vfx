# Patch notes (Be a slime)

## v1.3.0
- **[NOVO] Evoluções na tela SLIMES:** o botão rosa EVOLUÇÕES mostra as 3 cartas de evolução do slime. Slime que você ainda não tem mostra "???"
- **[NOVO] Começo de partida mais forte:** toda partida tem um baú garantido com 1 minuto. Na partida tutorial ele é Raro ou melhor, e aos 2:30 você escolhe uma evolução de presente
- **[CORREÇÃO] Cartas de evolução:** o texto passava do tamanho da carta. O quadro do texto cresceu e a letra encolhe quando precisa, nos 3 idiomas. Vale para as outras cartas também
- **[NOVO] Página do jogo em inglês e espanhol**
- **[PATCH] Coop muito mais difícil** (2 ou mais jogadores): inimigos comuns com 2,5x de vida no começo, subindo até 5x aos 3 min, e 50% mais dano. Bosses com 10x mais vida. Torre, Desafio do Dia e Herói Lendário não mudam
- **[REMAKE] Baús de inimigo comum:** agora vêm por tempo, não por abate. Um a cada 1:15 sozinho e um a cada 2:30 para o time no coop (cada jogador abre o seu), até os 15 min
  - Ladrão Dourado: a cada 1:40 a 2:20 (antes 1:20 a 2:10), e um só por time no coop
  - Olho do Vazio: 1 baú extra a cada 3 min (antes 1% por abate). Mochila Aberta: +15/20/25% (antes +30/40/50%). Sorte de baú e Mochila encurtam a espera
- **[PATCH] Menos lag no servidor e na internet:** o cálculo das hordas grandes foi refeito e custa menos da metade. Máximo de inimigos vivos: 400 sozinho (era 500) e 450 no coop
- **[PATCH] Desempenho EXTREMO ainda mais leve:** inimigos e tiros fora da tela são desligados, cada inimigo comum é uma imagem só e as estrelas de XP viram cubinhos coloridos
- **[CORREÇÃO] Slime paralisado no coop:** depois de uma fusão de relíquias, o slime podia ficar sem andar até subir de nível. Agora ele volta a andar assim que a animação acaba
- **[NOVO] Desempenho EXTREMO** (Configs > JOGO), para celular fraco: sem partículas, números de dano, tremor, enfeites, neve e areia. Inimigos comuns não têm animação, baús e fusões abrem na hora e os efeitos rodam em menos quadros. Os avisos de ataque dos bosses continuam. Liga junto o modo desempenho
- **[PATCH] Jogo mais leve para todo mundo:**
  - A tela de Summon, mesmo fechada, era o script mais pesado da partida. Agora não gasta nada fechada
  - Enfeites do mapa, inimigos, estrelas de XP, explosões e números fora da tela não são mais desenhados nem animados
  - Partes escondidas do menu antigo pararam de rodar
- **[PATCH] Modo desempenho mais forte** (Configs > JOGO, antes "Modo leve"): 80% menos enfeites, sem brilho de iluminação, menos explosões ao mesmo tempo, ícones de status só nos bosses, estrelas de XP paradas e inimigos animados em menos quadros
- **[NOVO] Aviso de travamento:** se o jogo ficar lento por 10s, ele pergunta uma vez se você quer ligar o modo desempenho
- **[REMAKE] Menu inicial:** bem mais limpo. Ficam na tela Jogar, Coop, Summon, Slimes, Desafio do Dia, Missões, Ranking, Loja e Mais, com botões maiores que afundam ao clicar. Seu slime equipado aparece grande, pulando numa ilha: toque nele para trocar
  - Conquistas, Talentos, Relíquias, Inimigos, Códigos, Novidades, Comunidade, Reportar Bug e Créditos foram para o botão MAIS
  - O ranking abre direto na classificação completa, e o Pacote Inicial fica na Loja
- **[CORREÇÃO] Fumaça das explosões:** os últimos quadros sumiam num quadriculado, como fundo de imagem transparente. Agora a fumaça se desfaz em nuvenzinhas, na explosão colorida e na de fogo
- **[NOVO] Combos de coop:** quando seu amigo solta a ult, solte a sua em até 4s e as duas viram um poder só, com cena própria. São 22 combos especiais, como Furacão de Fogo (Fogo + Vento), Poça Elétrica (Água + Raio) e Rio de Mel (Doce + Abelha). Qualquer outra dupla também tem um combo. O primeiro libera com 1 min de partida, depois um a cada 1:30. O fichário ganhou a aba COMBOS, e alguns ficam em segredo até você descobrir
- **[NOVO] Desafio do Dia:** 10 minutos com o mesmo slime, o mesmo mapa e a mesma regra para todo mundo. São 10 regras: Gigantes, Formigueiro, Só Dash, Slime de Vidro, Ult sem Parar, No Escuro, Batata Quente, Chuva de Baús, Troca-Troca e Chão de Lava. Terminar dá 300 diamantes, e dias seguidos aumentam o prêmio até 600. Tem ranking de abates do dia e troca à meia-noite (horário de Brasília)
- **[NOVO] Slime Carteiro (Épico):** cartas que perseguem o inimigo. Uma encomenda aparece perto: pegue e corra até a caixa de correio em 14s. Cada entrega dá onda de choque, XP, +8% de dano e +3% de velocidade (até 10 seguidas); atrasou, perde metade. Ult Correio Aéreo. Evoluções: Entrega Explosiva, Rota Relâmpago e Encomenda Surpresa. Maestria: Correio Real
- **[NOVO] Slime Camaleão (Mítico):** a língua engole um inimigo e você vira ele, com 7 formas e um ataque para cada uma. Guarda 2 e o dash troca. Ult Mil Faces. Evoluções: Quimera, Camuflagem e Barriga Cheia. Maestria: Mestre dos Disfarces
- **[REMAKE] Som das partidas:** menos sons ao mesmo tempo. Tiros, ults e XP têm limite de vozes, som repetido fica mais baixo e não empilha, o fundo abaixa quando algo grande toca e os tons seguem a mesma escala. Slime Música: de 12 para 5 sons juntos em média. Carteiro: de 11 para 4
- **[PATCH] O jogo agora conta 64 slimes**, com os secretos incluídos
- **[REMAKE] Tutorial do primeiro acesso:** a tela escurece e só o botão do passo fica aceso e clicável, com a ordem no topo: 1 SUMMON, 2 EQUIPAR, 3 JOGAR. A coleção abre sozinha no slime novo e fecha depois de equipar. O LOGIN DIÁRIO e as novidades esperam o tutorial e a primeira partida acabarem
- **[CORREÇÃO] Tutorial para quem já joga:** se o salvamento demorasse a carregar, uma conta antiga podia cair no tutorial. Agora ele espera o salvamento, e quem já tem recorde nunca o vê
- **[PATCH] Sorte base do Summon 3x maior:** Raro ou melhor sai 3x mais nos dois banners, sem evento. No Banner de Diamante os Raros deixam de sair: agora é Épico ou melhor. Eventos de sorte multiplicam por cima. A tela mostra as chances reais, também de cada divino
- **[NOVO] 26 conquistas:** 21 dão diamantes (9.300 ao todo) e 5 liberam um slime. O que já estava feito é pago ao entrar. Partida no modo teste não conta
- **[NOVO] Slimes de conquista:** 5 slimes novos deixam de sair no Summon para quem ainda não tem e são liberados por conquista, com cena própria. O Fliperama é um deles (andar 100 da Torre). Depois de liberado, ele entra no Summon daquela pessoa. Quem já tinha continua com ele
- **[CORREÇÃO] Relíquia Tiro Dividido:** os pedaços contavam o dano do tiro duas vezes
- **[CORREÇÃO] Slime Alien:** o mutante do Laboratório e os aliados do Experimento mostravam a folha inteira de desenhos; agora andam com a animação do próprio inimigo. O disco da Abdução segue o inimigo e fica em cima dele, com feixe novo, e o inimigo sobe aos poucos
- **[CORREÇÃO] Dano contado duas vezes em evoluções:** Pedra Rolante (Golem) vai de 2,25x para 0,5x do dano do golpe, cada tiro do Reflexo Duplicado (Espelho) de 1,1x para 0,5x e o da Fenda Dimensional (Vazio) de 0,9x para 0,6x
- **[PATCH] Casa de Doces (Slime Doce) mais fraca:** engole no máximo 25 inimigos (antes não tinha limite), puxa de mais perto (até 42 studs, antes passava de 120 com cartas de tamanho), dura 6s em vez de 8s, dano 14 para 12 e recarga de 40s para 50s, que só começa depois da explosão. Pegar o mesmo doce de novo renova os 10s em vez de somar o bônus
- **[CORREÇÃO] Cartas nos slimes novos:** tamanho, velocidade de tiro, projétil extra, crítico e duração agora valem para todos os poderes deles
  - Panela Quente (Pipoca) contava o tamanho duas vezes
  - Mil Cortes (Ninja) agora dá mais cortes com duração maior
  - Fliperama: o que passa do limite de 14 bolas vira dano
  - Coelhos do Mágico batem mais rápido com velocidade de tiro
  - Gosma Duradoura aparece para o Mágico. Gosma Perfurante não aparece mais para quem já atravessa tudo
- **[NOVO] 23 relíquias com mecânica própria:** Pato de Borracha, Sapo de Bolso, Casca de Banana, Despertador, Megafone, Ovo Misterioso, Porquinho Cofre, Vara de Pesca, Fogos de Artifício, Dado do Destino, Bola de Demolição, Portal de Bolso, Vulcão de Feira, Globo de Neve, Contrato do Diabinho, Troféu de Caça, Vela da Última Hora, Caixa de Pandora, Coroa de Vidro, Lâmpada Mágica, Botão Vermelho, Espada na Pedra e Meteoro de Estimação. Agora são 92 relíquias
- **[NOVO] Fusões:** 16 pares secretos de relíquias se juntam na partida e viram uma nova, com animação própria. O fichário ganhou a seção FUSÕES, que mostra na receita só o que você já descobriu
- **[NOVO] Despertar:** a 3ª cópia de 26 relíquias antigas ganha um efeito visível
- **[PATCH] Efeitos nos inimigos:** fogo, veneno, sangue e os outros aparecem em cima da cabeça, com o número de acúmulos. Vale também para a barra do boss
- **[PATCH] Quadro NOVIDADES e aviso da Update 2** agora mostram as relíquias. O aviso grande aparece mais uma vez para todo mundo
- **[CORREÇÃO] Tradução:** relíquias com mais de um efeito são traduzidas parte por parte, e nomes em maiúsculas com acento saem certos (ERUPÇÃO)
  - Scripts: SlimeRelicNovas (servidor, números na tabela N), Slimerelq (cliente) e SlimeRelics (lista)
- **[CORREÇÃO] Inglês e espanhol revisados:** todas as notas de versão, o quadro NOVIDADES, avisos de combate e textos do menu agora saem no idioma do jogador
  - Notas de versões antigas no quadro NOVIDADES e o aviso "EVOLUÇÃO: NOME DA CARTA" apareciam em português
  - Letras com acento agora sobem para maiúscula certa nos nomes traduzidos
  - Scripts: Slimelang (cliente) e SlimeLangData3 (linhas novas de tradução entram aqui; o SlimeLangData2 está perto do limite)
- **[PATCH] Quadro NOVIDADES e aviso da Update 2 atualizados:** 7 slimes novos, Deusa Slime, eventos aleatórios e ults novas. O aviso grande aparece mais uma vez para todo mundo
- **[PATCH] O jogo agora conta 60 slimes**, com os secretos incluídos
- **[NOVO] 7 slimes novos**, todos com shiny, 3 evoluções, Maestria e tradução:
  - **Pipoca (Comum):** milho que estoura no acerto e solta 3 pipocas, estouro em volta a cada 10 abates e ult Panela Quente (chuva de pipoca)
  - **Neve (Incomum):** bola que rola e cresce a cada inimigo, andar carrega um tiro gigante e ult Avalanche
  - **Cogumelo (Raro):** planta cogumelos que crescem e explodem até 3x mais forte e ult Floresta Viva (explode em corrente)
  - **Pirata (Épico):** bala de canhão, dobrões que dão +0,5% de dano cada (até 120) e ult Navio Fantasma
  - **Mágico (Lendário):** leque de 3 cartas com naipes diferentes, coelho que leva um golpe por você e ult Grande Truque (inimigos viram coelhos aliados)
  - **Ninja (Lendário):** shuriken que vai e volta, clone que atrai e explode no dash e ult Mil Cortes
  - **Fliperama (Mítico):** bola que quica nas bordas da tela e fica mais forte, fases que aumentam o dano e ult Fase Bônus (pontos viram explosão)
  - Scripts: SlimeNovos (servidor, números na tabela N) e Slimenovos (cliente)
- **[REMAKE] Tiro do Slime Lua:** os raios giram em volta do slime numa espiral de Arquimedes que vai abrindo, com um braço por fase da lua (dano 3 para 2,6, porque agora acerta em toda a volta)
- **[NOVO] Deusa Slime:** ela desce do céu no meio da partida e cada jogador escolhe 1 de 3 bênçãos, que valem até o fim da partida (Força +25% de dano, Fúria +20% de velocidade de tiro, Vida +30%, Vento +12% de velocidade, Tempo -15% de recarga da ult, Colosso +20% de tamanho, Cura +4 de vida por segundo, Sorte +30%). No máximo 2 vezes por partida
- **[NOVO] Eventos aleatórios em todos os mapas**, um por vez: o primeiro entre 1:30 e 2:10, os outros a cada 1:50 a 2:50. Não começam com boss vivo, no Herói, na Torre nem na partida tutorial
  - **Altar Amaldiçoado:** fique 8s no círculo enquanto a horda vem e ganhe um baú Raro ou melhor
  - **Caçada:** um campeão marcado com 5x de vida. Mate em 30s e todo mundo ganha uma carta extra
  - **Mercador Misterioso:** troque 20% da vida máxima por uma relíquia Épica, 2.000 moedas por uma Lendária, ou uma relíquia sua (sorteada) por outra 2 raridades acima
- **Painel TESTE (Extras):** botões para começar cada evento. Scripts: SlimeEventos (servidor), Slimeeventos (cliente) e SlimeFolhaEventos (desenhos)
- **[CORREÇÃO] Slimes corpo a corpo alcançam qualquer boss:** Metal Vivo, Sangue, Samurai e auras agora contam o tamanho do inimigo. Antes o Metal dava dano 0 em boss sozinho
- **[REMAKE] Ults de Dragão, Hidra, Sangue, Fantasma e Tempestade** no pixel dos próprios slimes: chama saindo da boca, 3 cabeças de pescoço comprido, coração batendo com sangue escorrendo na tela, fantasminhas e nuvem com raios caindo
- **[PATCH] Mais fracos:** Gravidade (dano 6 para 3,6 e só os 10 mais perto levam o dano cheio, o resto 40%), Tempo (o DoT vale 40% em boss) e a ult do Buraco Negro (engole até 60 inimigos, 120 com Maestria)
- **[PATCH] Mais fortes:** Lua (dano 2 para 3, um raio a mais por fase, até 4, e +12% de dano por inimigo atravessado, até 10), Hidra (dano 0,5 para 0,7, alcance maior e na ult as 3 cabeças cospem), Kraken (dano 2,2 para 3, a tinta espirra em volta e os tentáculos batem em área), Invocador (2 aliados por portal, começa invocando e cada aliado deixa o bando 3% mais forte, até 60%), Aurora (dano 2 e +1 de perfuração), Espelho (dano 2,2) e Dragão (dano 0,5 para 0,75, alcance um pouco maior)
- **[NOVO] Vencer o Herói Lendário:** título MATADOR DE LENDAS e 10.000 diamantes (só na primeira vez) e ranking VS HERÓI, de quem vence mais rápido sozinho
- **[NOVO] Tempo da luta com o boss** embaixo do timer. Depois de 2 min com o boss vivo, os inimigos comuns param de dar XP e baú ("LENTO! SEM XP")
- **[PATCH] Aviso da sorte global** saiu de cima do perfil e do ranking: agora fica na pílula verde do menu
- **[PATCH] Herói Lendário solta os 5 baús** mesmo depois dos 15 min
- **[NOVO] Herói Lendário é 1 contra 1:** quando ele chega, os inimigos comuns somem e nada mais nasce até ele morrer (nem Ladrão Dourado, nem evento de mapa)
- **[PATCH] Recordes de tempo acima de 30:00 viram 30:00** (geral, times, mapas, soma, por slime e semanal do Natal; a Torre não muda)
- **[NOVO] Boss trava o timer:** o tempo da partida para enquanto houver boss vivo e volta a andar quando ele morre (normal e infinito; a Torre continua igual)
- **[PATCH] Samurai Cibernético:** as 3 espadadas dão +30% de dano (a ult continua igual)
- **[REMAKE] Slime do Tempo:** o tiro dá pouco dano na hora e deixa um DoT de tempo que acumula até 5. A cada 10 acertos o tempo para sozinho por 1s. Na ult **Parar o Tempo** (5s, +0,3s por abate, até 10s) você quebra inimigos como estátuas encostando neles, os tiros ficam no ar e disparam todos juntos quando o tempo volta. A recarga da ult só conta depois da parada
- **[REMAKE] Samurai Cibernético:** o golpe normal virou 3 espadadas em sequência (arco, horizontal e vertical, que vai bem mais longe). A ult agora é **Cem Cortes**: tudo fica preto e branco, com frames de impacto de anime, e cada 1% de energia vira 1 corte (de 1 a 100)
- **[REMAKE] Ults do Multiverso, Luz, Lava e Raio** no pixel dos próprios slimes: portais, feixe em camadas, rio de lava rachado e raio que pula de inimigo em inimigo
- **[PATCH] Escudeiros só defendem pra onde estão olhando** e demoram mais pra virar. Pegue eles pelas costas!
- **[NOVO] BOSS O HERÓI LENDÁRIO (30 min do infinito, volta a cada 30 min mais forte):** 4,32 milhões de vida (100x o 3º boss), golpes comuns 300 e fortes 900 de dano, 3 fases com arte e moveset próprios (Herói, Escolhido, Corrompido), cena de entrada, trocas de fase em 66% e 33% que não dá pra pular, Carregar Save (+15% de vida, uma vez) e 5 baús na derrota. Imune a congelar e lentidão. Scripts: SlimeHeroi (servidor) e Slimeheroi (cliente)
- **Cartas de nível esperam as cenas do Herói** acabarem para abrir
- **Painel TESTE:** botões "HERÓI (30 min)" e "HERÓI: próxima fase"
- **[REMAKE] Todos os inimigos e bosses no estilo "heróis sombrios":** 19 tipos de inimigo comum (com os 6 de Deserto e Natal), 11 deles com 3 evoluções, todos com animação de andar
- **[NOVO] Animação própria para cada golpe dos bosses:** Rei (martelo, escudo no chão, escudo-torre, investida), Rainha (leque, investida, giro/tornado), Arquimago (conjurar, rajada, giro, teleporte), Cavaleiro de Metal (golpe, investida, conjurar, giro e tombo)
- **[REMAKE] Arquimago só se move por teleporte** e cada forma dos bosses (fase 2 e infinito) tem cores e enfeites próprios
- **[REMAKE] Cavaleiro de Metal:** 3 corpos diferentes (Lata, Aço, Negro)
- **UPDATE 2 — janela de novidades nova** ("UPDATE 2 CHEGOU!"): Slimes Novos (Música, Golem, Doce, Abelha), Nova Ordem dos bosses e Status Novos. Os divinos ficam de fora das novidades (escondidos também das notas do jogo e da descrição)
- **[NOVO] Códigos UPDATE2! e ELCODE:** 2.000 diamantes cada
- **[NOVO] Nova ordem dos bosses (partida normal):** Rainha das Lâminas aos 5 min, Rei Paladino aos 10 e Arquimago do Vazio como boss final aos 15 (vida/dano seguem o horário; a Torre continua igual). Novos tipos internos nboss5 / nboss10 / nfinal
- **Ults que duram pegam quem nasce durante elas:** Congelar, Tempestade de Areia, Parar o Tempo, Eclipse, Esmagamento, Kraken, Floresta (raízes prendem quem entra na área), Lua de Sangue, Terremoto, Crash, Dança da Morte e Corte Celestial (sistema E.linger / E.onSpawn)
- **Corte Celestial (Samurai):** ult refeita como cena de tela cheia (fio de luz, lâmina, céu abrindo em V, clarão rosa)
- **[NOVO] Animações de summon:** Lua, Sol, Hidra e Samurai Cibernético
- **Coleção:** grade rola (arrastar no celular) e fica em ordem de raridade
- **Celular:** missões da partida ao lado da ult, sem sair da tela
- **[NOVO] 4 DIVINOS:** Slime Lua (fases da lua 25%→100% a cada 30s com +25% de dano por fase; tiro Raio Lunar que atravessa tudo; ult Lua de Sangue: inimigos se atacam por 5s e depois Lua Cheia forçada por 10s), Slime Sol (aura de fogo com Insolação, mais dano perto do centro; ult Sol Cruel: um sol desce em você por 10s), Slime Hidra (1 cabeça +1 por boss morto, até 3: fogo, veneno e gelo, com desenho de 1, 2 e 3 cabeças; ult Fúria da Hidra) e Slime Samurai Cibernético (primeiro divino corpo a corpo, Overclock por energia, corte com rastro de luz na tela; ult Corte do Horizonte: nuvens, tempo para, um corte abre o céu azul). Cada um com shiny, 3 evoluções e Maestria
- **[NOVO] Slime Música (Mítico):** tiros tocam Dó Ré Mi Fá Sol Lá Si (cada nota com som e cor; Lá 3x, Si 5x); ult Sinfonia com 7 ondas na tela toda; evoluções Acorde, Bis e Eco; Maestria Afinação Perfeita; shiny disco de ouro
- **[NOVO] Slime Golem (Mítico):** pedregulho lento que explode em área, camadas de pedra que reduzem dano; ult Despertar do Colosso (soco em área gigante a cada 3s por 15s, dano escala com armadura, vida e ataque)
- **[NOVO] Slime Doce (Lendário):** balas de goma que quicam e deixam lento, inimigos soltam doces com buffs; ult Casa de Doces
- **[NOVO] Slime Abelha (Incomum):** ferrões teleguiados com veneno; ult Colmeia com abelhas
- **Raridade Prismático removida dos slimes:** os prismáticos viraram Míticos e a chance de Mítico ficou a antiga chance de Prismático
- **Queimadura agora acumula como veneno** (até 50 acúmulos); limite de veneno 10 → 50
- **[NOVO] Status Insolação** (ícone de sol): dobro de dano de fogo
- **Status:** inimigos mostram todos os status juntos; o boss mostra os dele na barra de vida grande
- **Traduções (inglês e espanhol):** modo nerd sai no idioma do jogador; status do TAB, animações de summon, recompensas diárias, Hacker do Glitch, legenda do controle, títulos, conquistas, relíquias, nomes de maestrias/ults e avisos do servidor que faltavam; categoria de dano e nome da maestria na Coleção agora traduzem
- **[NOVO] Modo nerd** (Configs > JOGO): números exatos na Coleção (dano por acerto, área, projéteis, poder/raio/duração/recarga da ult, bônus fixos do passivo, maestria), nas cartas de nível e evolução (antes → depois com os seus status; raridade = base × multiplicador) e nas relíquias (efeito por cópia e como empilha)
- **Status do TAB:** lista com rolagem (não vaza mais do painel), atualiza a cada 1s (Hacker, Aurora, Fúria mudavam sem aparecer), DANO TOTAL com o Multiplicador elemental, tiro a cada X segundos real e status extras quando você tem (rajada dupla, quiques, dano em boss, roubo de vida, cargas de dash...)
- **[NOVO] Animações de summon:** Engenheiro (planta azul com engrenagens e barra de montagem), Rei Mago (círculo mágico e grimório que solta luz) e Morte (sino, caveira com olhos vermelhos e corte de foice)
- **[NOVO] SHINY:** todo slime do Summon tem 1% de chance de vir shiny: paleta nova, estrelinhas douradas, estrelas azuis na coleção e +20% de dano com a skin. Alterna normal/shiny na tela de slimes. Tiros, ults, dashes, poças, explosões, construções e faíscas seguem a paleta shiny (clarões de tela continuam normais); aliados do Invocador usam a skin shiny do próprio elemento
- **[NOVO] Summon x500** nos banners de moedas e de diamante, com resumo agrupado (cópias, novos, shiny, moedas devolvidas)
- **[NOVO] Reconectar:** caiu no meio da partida → 3 min com botão VOLTAR PRA PARTIDA; volta pro mesmo servidor com nível, cartas, relíquias, evolução e tempo (servidor fechado: abre um novo e restaura)
- **[NOVO] TORRE INFINITA:** sem último andar; depois do 300 bosses voltam mais fortes (II, III...); baú a cada 3 andares; a cada 20 andares bosses +5% de velocidade (até +100%); bosses -25% vida e +20% dano
- **[NOVO] Ranking semanal da Torre:** top 3 ganha 30.000 / 15.000 / 5.000 💎; 1º vira REI DA TORRE. Ranking da Torre zerado (nova temporada). Semanal do Natal: 12.000 / 10.000 / 5.000 💎
- **[NOVO] Títulos** no perfil (aparecem no chat e nos rankings) e perfil de outros jogadores pelo ranking
- **[NOVO] Slime Glitch — passiva Hacker:** a cada 2 min sorteia dano 0-100%, velocidade de tiro 0-100%, tamanho do tiro 0-100% e +0 a 2 tiros, com tela de servidor no canto (sai o +25% fixo)
- **[NOVO] Cartas:** Gosma Corrosiva (dano ao longo do tempo), Gosma Duradoura (máx. +50%), Gosma Disparada; Gosma Densa só fixa e Essência virou Multiplicador; Corpo Gelatinoso -30%
- **Balanceamento (teste de força aos 14 min):** mais raros mais fortes (Tempestade, Metal, Fantasma, Vazio, Gravidade, Estelar, Alien, Buraco Negro, Supernova, Tempo, Multiverso, Glitch, Kraken, Engenheiro, Rei Mago, Morte); Bolha e Lava mais fracas (Núcleo Derretido cresce 20% do que crescia, até 3x; Maestria da Bolha solta 1 mini bolha; Cadeia de Bolhas 12%)
- **Slimes:** Raio (Velocidade da Luz) vira TP de raio 60% mais longo; Lava com tiro explosivo; Kraken com ult na tela toda; Morte junta ~3 foices/s e lança sozinha a cada 1s (explosão no boss até 25x o dano); Veneno sem limite de acúmulos; Dragão Celestial com ult nova (linha grossa de fogo, visual em pixel art); Arcanjo com asas refeitas; Metal com serras que aceleram com velocidade de tiro; Filhote de Slime usa 25% da velocidade de tiro
- **Bosses:** estilos próprios (Arquimago bullet hell, Rainha cortes rápidos, Rei Paladino faixas gigantes), animação antes de cada ataque, Mago (1º boss) 25% mais lento
- **Correções:** Chuva de Estrelas do Rei Mago não pisca mais a tela; Lâminas Ricocheteantes limitadas (chuva de engrenagens perto do boss)

## v1.2.0
- **[NOVO] Slime Espelho (Prismático):** espelhos espalhados pela tela (10 base, 20 Maestria, 40 evo) refletem raios de luz infinitos; ult dobra os espelhos
- **[NOVO] Slime Engenheiro (Divino):** torretas automáticas a cada 5s (vida própria, limite 4) e MECHA na ult (metralhadora, mísseis em área, pisada); escudo de 3s ao nascer
- **[NOVO] Slime Alien (Mítico):** abduz 3 inimigos (6 Maestria) com discos voadores; ult Laboratório transforma o inimigo mais forte (não boss) num mutante aliado 400% maior e 300% mais forte; vários mutantes ao mesmo tempo
- **[NOVO] Slime Rei Mago (SECRETO, escondido nas notas):** roleta de 22 grimórios por raridade a cada 1:30 (1 min com evo); TROCAR ou MANTER (+1 nível; sem escolher em 15s = manter); Dupla Leitura usa os 2 tiros e as 2 ults juntos
- **Aliados (mecha, torretas, mutante):** puxam agro (20% / 5% / 10%); botão direito manda lutarem num ponto
- **[NOVO] Talentos:** 5 linhas x 5 talentos, liberadas pelo nível da conta (1/5/10/20/30), preços 2.500 a 125.000, 2 ativos por linha
- **[NOVO] Nível da conta:** 1 XP por segundo jogado (TempoTotal), até nível 50
- **[NOVO] Missões diárias:** Fácil 1.500 moedas, Normal 4.000 + 150 💎, Difícil 5.000 + 750 💎; trocam meia-noite (Brasília)
- **[NOVO] Ranking SEMANAL do Natal:** aba principal da tela inicial; zera segunda 00:00; 1º lugar ganha 10.000 💎
- **[NOVO] Coop:** lista de salas abertas, salas privadas só com código, dono troca aberta/privada
- **[NOVO] Tela de carregamento** ao ir pro mapa e ao voltar; VOLTAR AO MENU leva pro servidor principal
- **Medição (AnalyticsService):** funil de onboarding, funil de partida/torre, fim de partida e economia
- **Tela inicial:** atalhos Missões, Talentos, Relíquias+Inimigos, Config, Loja; Créditos pequeno no canto; Como Jogar removido
- **Bosses:** dobro de área e alcance em todas as skills, +50% dano, castam 2,25x mais rápido; imunes a efeitos por 3s depois de 3s sob efeito; Torre a cada 10 andares +200% vida
- **Modo normal:** 1º boss -25% vida, inimigos -10% vida
- **XP:** estrelas se juntam e crescem; +50% a cada 5 min; dobro do nível 20+; XP máx 150 estrelas
- **Modo leve:** sem números de dano, partículas de morte, sombras e brilhos
- **Correções:** tela de slimes quebrava sem ícone do Rei Mago (equipar/summon), sprite do mutante duplicado, vazamento de etiquetas (lag), Vazio cresce 60% menos, Sangue garras menores, Invocador crita, estrangeiros usam ataque próprio, Sanguessuga 1-3% com recarga 1,5s

## v1.1.5
- **Câmera:** opção nova MUITO LONGE (2x a LONGE)
- **Água (Maré Tóxica):** slime, tiros e habilidades ficam verdes de veneno
- **Terra (Indiana Jones):** o slime some dentro de uma bola maior por 2,5s: invencível, 100% mais rápido e causando dano por onde passa (mesmo inimigo a cada 0,5s)
- **Areia:** zona da evolução ganha cactos em pixel art
- **Vento (Vento Obediente):** a lâmina volta de verdade
- **Lava:** dano que cresce com o tempo escala metade (0,5 → 0,25 por tick)
- **Estelar (Constelação Viva):** a cada 15 acertos (era 5)
- **Supernova:** forma de estrela +2s invencível, explosão final ainda na forma; explosões das evoluções usam os pulsos
- **Kraken (Rei dos Sete Mares):** tentáculo gigante nunca disparava (timer começava sempre 10s no futuro); consertado

## v1.1.4
- **Suporte a controle (console):** R1/X dash, Y/L1 ult, segurar R2 foices (Morte) e orbe (Vazio), segurar L2 relíquias e status, SELECT/START pausa. Nos menus o D-pad escolhe e A aperta (sempre tem um botão selecionado). Legenda dos botões no canto durante a partida
- **Códigos UPDATE1 e XEREX:** 2.000 moedas e 1.500 diamantes cada (só pra quem está na comunidade)
- Relíquia **Anel de Tiros** removida (forte demais)
- Com o **bônus de sorte** ativo, slime repetido no Summon devolve 75% menos moedas
- **Vikings e Campeões dourados** não ganham mais vida extra na evolução dos inimigos
- Asas do Arcanjo menores, sem cortar nas pontas

## v1.1.3
- **Bug grave:** o servidor e a tela de cartas estavam na versão de antes da UPDATE 1 no jogo publicado (as edições ficaram presas como rascunho no Team Create). Refeito: evolução no nível 20, vida (base 200, +3 por nível, carta em pontos), cartas FIXAS/PERCENTUAIS, cartas especiais Lendárias/Míticas, Essência com o nome do elemento, Dash Duplo, Maestria, Arcanjo com 2 ressurreições e corrompido, Morte segurando/soltando foices, chances do Secreto, perigo dos bosses da Torre, moedas e coop iguais pelo melhor, andar escolhendo carta no coop
- **Cartas de evolução** rosas e chamativas: clarão rosa, raios girando atrás, brilho pulsando e o desenho do próprio slime na carta
- **Menu de teste:** EVOLUÇÃO (abrir tela) e EVOLUÇÃO 1/2/3 pra pegar direto
- **Visuais:** bolhinhas furta-cor no acerto da Bolha, garras do Sangue em pixel art, Fortaleza do Metal virou escudo de placas de aço girando, asas novas do Arcanjo, foices da Morte girando no ar, marcas de caveira em cima dos inimigos e rastro sombrio da Morte

## v1.1.2
- **Foices da Morte:** desenho novo (lâmina curva grande e cabo longo com faixas roxas), bem maiores e girando no ar; as que orbitam também cresceram
- **Moedas:** teto removido; rende metade do que rendia antes da 1.1.0 (2,5 por minuto, 1 a cada 20 abates, infinito 4,5x)
- **Coop:** no fim da partida todo mundo do time fica com as moedas e diamantes de quem ganhou mais
- **Coop:** escolhendo carta o slime continua andando (sem atirar nem dar dash)
- **Aviso grande da UPDATE 1** ao entrar: Maestria, Evolução e Cartas Novas em cartões grandes com X pra fechar (aparece uma vez)

## v1.1.1
- **Tutorial do primeiro acesso:** quem entra pela primeira vez é guiado com uma seta e um balão: faz o primeiro SUMMON e depois equipa o slime novo na Coleção (dá pra pular). Quem já jogava não vê
- **Slime Morte redesenhado:** capuz rasgado, rosto de caveira com olhos roxos brilhando, foice gigante por cima e almas flutuando

## v1.1.0 (UPDATE 1)
- **Evolução no nível 20:** aparecem 3 cartas rosas exclusivas do seu slime; escolha 1 e ela muda a mecânica dele durante a partida. Todos os 36 slimes têm as 3
- **Maestria:** a antiga carta divina vira efeito permanente quando o slime chega a 5 estrelas (não sai mais nas cartas de nível). Estrelas redesenhadas, cintilando com 5★. Fichário: aba MAESTRIAS. Ímã: Maestria agora é +500% de alcance de coleta
- **Cartas de nível:** do Épico pra cima podem vir FIXAS (valor tradicional, ex.: +80 de vida) ou PERCENTUAIS (multiplicam o total atual, ex.: +24% da vida atual)
- **Dano elemental:** cada slime tem uma categoria (Físico, Combustão, Aquático, Eletrizante, Imaginário, Quântico) e a carta "Essência" da sua categoria
- **Cartas especiais:** Lendárias de crítico (Olho Crítico, Golpe Brutal, Instinto Assassino) e Míticas que mudam o jogo (+1 projétil, tiro pra trás, Dash Duplo com 2 cargas, Rajada Dupla, +2 quiques, +2 perfuração)
- **Vida:** base 200 (era 100), +3 por nível, carta de vida em pontos e 0,2s sem levar outro golpe depois de apanhar
- **Tamanho:** a carta Gosma Gorda também aumenta ults, explosões e relíquias de área
- **Elementais refeitos:** Terra atira torres de pedra que atordoam (ult 2x maior), Fogo com anel de fogo até a borda da tela, Gelo que acelera você e deixa inimigos lentos, Bolha com ult lançada que captura no caminho, Água com ult de pouco dano e muito controle, furacão do Vento em pixel art, nuvem tóxica de verdade e acúmulos de veneno em cima dos inimigos, garras de Sangue, serras do Metal girando de verdade, jato do Buraco Negro novo
- **Divinos:** dashes novos (Glitch teleporta bugado, Invocador troca de lugar com a invocação, Arcanjo voa com asas de anjo, Rei Demônio deixa marcas demoníacas que queimam, Kraken é empurrado por um tentáculo). Dragão Celestial: baforada de fogo azul girando 360°. Rei Demônio: Despertar dura 10s e diabinhos redesenhados. Arcanjo: ressuscita 2x, +25% de dano a cada uma e fica corrompido
- **Raridade SECRETO** (quase preta com lampejos vermelhos) e o **Slime Morte**: marca da morte (3 marcas = execução), Coleção de Foices (segura pra juntar, solta pra lançar), ult Dança da Morte cinematográfica com almas ceifadas
- **Summon:** chances novas (Comum 50%, Incomum 30%, Raro 14%, Épico 4,5%, Lendário 1,2%, Mítico 0,25%, Prismático 0,04%, Divino 0,01%, Secreto 0,000005%; Diamante: Raro 65%, Épico 25%, Lendário 8%, Mítico 1,5%, Prismático 0,4%, Divino 0,05%, Secreto 0,0005%). Na roleta, slime que você não tem aparece só como sombra com "???"
- **Moedas:** abate vale 1 moeda a cada 40, minuto do infinito 2,5x, teto de 166 por minuto (5.000 em 30 min)
- **Torre:** cada boss bate mais forte, como o PERIGO do infinito (1x, 2x, 3x...); o HUD mostra "BOSS Nx"

## v1.0.6
- **Areia Movediça no Deserto** (no lugar do Oásis): de vez em quando aparecem 5 poças de areia girando em pixel art pelo mapa. Dentro delas o slime fica 50% mais lento. Aparecem no minimapa como círculos marrons
- **Minimapa novo:** cada jogador aparece com um mini do slime que está usando, baús viram bauzinhos em pixel art, lápide do coop vira caveira e o ponto de reviver vira um anel dourado pulsando
- **Coop:** barra de vida com nome em cima de cada amigo
- **Ranking Duo/Trio/Squad:** o pódio mostra o personagem e o nome de todo mundo do time (antes só aparecia um), e o slime de cada um (recordes novos; os antigos só tinham o slime do primeiro). Na lista do 4º ao 10º aparecem as cabecinhas de todos
- **Coop: baú igual às cartas:** abrir baú (mesmo com a animação) não pausa mais o jogo dos outros. Quem está abrindo fica parado, sem atirar e invencível; os outros seguem jogando
- **Celular:** minimapa menor, ranking da partida ao lado do minimapa e botão da ult no meio da esquerda (longe do controle de andar)
- **Botão de pausa novo:** um slimezinho azul com o sinal de pausa no rosto, respirando
- Baús 25% menores
- **Carta divina na Coleção:** o painel de cada slime ganhou uma faixa dourada brilhando. Antes de achar: "ESTE SLIME TEM UMA CARTA DIVINA SECRETA!". Depois de achar numa partida: nome e efeito da carta
- **XP durante a ult:** enquanto a ult está ativa, o XP fica guardado (a barra fica cheia) e a tela de cartas não abre no meio dela. Quando a ult acaba, sobe todos os níveis guardados de uma vez
- **Escudo dourado:** enquanto escolhe carta ou abre baú, e por mais **1s depois**, o slime fica invencível com uma bolha dourada em volta (pisca no último segundo). Os amigos também veem o escudo
- **Modo leve** (Configs > JOGO, pra celular fraco): esconde tiros, sons de tiro e efeitos de ult dos amigos, não desenha explosões longe de você, 1/4 da areia/neve na tela, ~1/3 dos enfeites do mapa, metade das pedras da borda e sem sombras. Nada disso muda a jogabilidade (o dano dos amigos continua igual)
- **Pausa:** botão novo **RELÍQUIAS E STATUS** abre a tela do TAB com o jogo pausado (com VOLTAR, ótimo pro celular). O botão de pausa e o menu de pausa seguem a cor da setinha escolhida nas Configs (verde, roxo ou azul)
- **Bug:** Jogar → mapa às vezes voltava pro menu e precisava clicar de novo (o aviso do servidor chegava antes da tela estar pronta)
- **Bug:** a lápide do coop não aparecia (era criada fora do mapa)
- **Torre com 300 andares:** 40 bosses novos depois do 100 (Cavaleiro, Arquimago, Rainha e Rei Paladino nas versões do Caos, Eterna, Celestial e Divina). O último, no andar 300, é o **IMPERADOR DA TORRE**. Do 101 em diante os inimigos e bosses ficam mais fortes num ritmo mais suave (sem one-shot), e cada leva traz no máximo 21 inimigos. A tag REI DA TORRE agora é de quem vence o andar 300
- **Bug do coop na Torre:** às vezes só um jogador jogava e os outros ficavam com 0 de dano, tempo 00:00 e vida 0/100. Agora quem entra junto ou chega depois cai no mesmo andar (sem reiniciar a Torre) e quem estava sem personagem renasce no centro do mapa
- **Bug:** na Coleção, descrição grande da ult passava por cima da carta divina. Os textos subiram e encolhem um pouco quando são longos
- **Bug do ranking:** o recorde de partida coop entrava no ranking geral (solo) quando o jogador voltava ao jogo. Agora o perfil guarda o melhor tempo sozinho separado, e só ele vai pro geral
- O aviso "VOCÊ ESTÁ ATRASADO!" some sozinho depois de 10 segundos
- **Relíquias Lendárias, Míticas e Prismáticas:** só dá pra ter 1 de cada (Épicas e abaixo continuam até 3)
- **Torre:** baú só no fim dos andares pares (1 a cada 2 andares). Inimigos, bosses, Ladrão Dourado e relíquias não soltam mais baú na Torre

## v1.0.5
- **Bug do tempo parado no coop:** se um amigo pausava e desistia pelo menu de pausa, o tempo travava pra quem continuava jogando ("O TEMPO NÃO ESTÁ CORRENDO"). Agora só quem está jogando pode pausar a partida
- Sorte do evento fica na mesma linha do VIP no Summon e não aparece mais durante a partida (só vale pro Summon)
- Novidades mostram os divinos novos só com nome e sombra (sem revelar o kit)
- **Divinos novos:** tiros com som (diabinho de fogo, sopro azul, jato de tinta borbulhando), asas de dragão em pixel art batendo durante o voo do Dragão Celestial e tentáculos do Kraken redesenhados em pixel art (saem de um buraco no chão, balançam com a ponta enrolada e afundam)
- **Contorno reforçado no XP:** opção nova nas Configs (aba JOGO) que deixa as estrelinhas de XP com contorno escuro grosso, bem mais fáceis de ver

## v1.0.4
- **3 slimes DIVINOS novos**, no padrão de arte dos outros:
  - **Rei Demônio:** Fúria (+1% de dano por abate, até +50%, zera após 4s sem matar). Tiro: diabinhos que perseguem, explodem e deixam fogo no chão. Ult **Despertar**: demônio gigante invencível por 6s com aura de fogo
  - **Dragão Celestial:** +30% de dano e voa (1s sem levar encostada depois do dash). Tiro: 3 chamas azuis em cone que queimam 25% do dano em 1s. Ult **Rugido Celestial**: rugido alto que atordoa a tela e chuva de fogo azul
  - **Kraken Abissal:** a cada 4s tentáculos prendem 3 inimigos. Tiro: jato de tinta que deixa lento e cego. Ult **Abraço das Profundezas**: tentáculos gigantes agarram e esmagam a tela toda
- **Summon com cinemática própria:** chão racha com fogo e trono (Rei), constelação de dragão no céu (Dragão), tela afunda no mar e um olho gigante abre (Kraken)
- **Banners:** Moedas: Glitch, Invocador, Kraken e Dragão Celestial a 0,01%. Diamante: Arcanjo e Rei Demônio a 0,2% (exclusivos), os outros divinos também podem vir
- Cartas divinas: Coroa Infernal, Estrela Cadente, Mil Braços

## v1.0.3
- **Coop sem pausa nas cartas:** quem escolhe carta fica parado e invencível, os outros seguem jogando
- **Lápide no coop:** fica onde o amigo caiu (o slime morto sai do mapa). Depois de 1 min vira ponto de reviver: 5s em cima e ele volta. Saindo da área, o progresso cai só 0,1s por segundo
- **Rankings separados:** Solo só conta partidas sozinho; Duo, Trio e Squad só contam o próprio time
- Tempo da Torre conta no tempo total do perfil
- Setas esquerda/direita andam; ENTER não começa mais a partida
- Contador da ult mostra o tempo certo quando a recarga diminui
- Inimigos puxados ou levantados não machucam
- Slime Gravidade não solta tiros das relíquias de tiro
- Passiva na coleção mostra os números já com o bônus das estrelas
- Campeão Dourado: chance de baú pela metade
- **Torre com 20 bosses:** um a cada 5 andares até o 100, cada um mais forte (vida x1,3 por boss: 5 mil no andar 5, 730 mil no 100), terminando no REI DA TORRE. Não acaba mais no andar 30

## v1.0.2
- **Música calminha no menu** e som de clique em todos os botões
- **Aviso de atualização:** quem estiver num servidor antigo vê no topo da tela "Você está atrasado! Nova atualização disponível"
- Eventos de sorte agora valem só no Summon
- **Torre com 100 andares:** quem vencer ganha a tag [REI DA TORRE] no chat (sem modo infinito na Torre)
- O XP agora aparece em qualquer parte do mapa

## v1.0.1
- **CAVALEIRO DE METAL:** o boss da Torre evolui a cada aparição. Cavaleiro de Lata (desajeitado, tropeça e fica caído), Cavaleiro de Aço (investida dupla, leque de espadas e giro) e Cavaleiro Negro (investida tripla, lâminas vermelhas, espinhos das trevas e cavaleiros sombrios)
- **Configurações novas:** tela redesenhada com Áudio, Jogo e Câmera/Mouse/Idioma. Mute separado para música, som dos tiros, som das habilidades e som do XP
- Botão Config. com engrenagem nova girando

## v1.0.0
- **MODO TORRE:** suba andar por andar, com 1 baú e 1 nível a cada andar vencido e um boss a cada 5 andares (começando pelo Soldadinho de Metal). Inimigos sombrios e mapas novos conforme você sobe
- **Bosses mais épicos:** ataques carregam mais devagar e batem mais forte, com tremor e impacto. Barra de vida nova com números e visual de cada boss
- **Bosses no coop:** Duo 1 boss com 2x vida, Trio 2 bosses com 1,75x, Squad 2 bosses com 2x (vale pros bosses de 10 e 15 min também)
- **Trilha sonora:** música para cada mapa e música de boss (dá pra desligar nas Configurações)
- **Ranking novo:** abas SOLO, COOP, MAPAS (recorde em cada mapa e soma dos 3), SLIMES (o ranking de cada slime em cada mapa) e TORRE
- **Balanceamento:** slime 20% mais rápido, cartas raras 15% mais fáceis, 25% menos XP depois do nível 10, Vazio carrega 3x mais devagar (metade com a carta divina)
- **Clérigos e bardos:** runa verde ao curar e notas azuis ao dar buff
- **Novidades repaginadas** e botão **Reportar Bug** ao lado de Códigos
- **Código RELEASE:** 3.000 moedas para quem está na comunidade

As versões v0.1 a v0.7.28 ficam em patch-notes-antigas.md.
