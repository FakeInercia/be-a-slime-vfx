# Patch notes (Be a slime)

## v1.3.0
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

## v0.7.28
- **LANÇAMENTO!** Todo mundo começa do zero, com ranking novo
- **Códigos agora só funcionam pra quem está na comunidade do jogo**, e cada código vale uma vez
- **Use o código RELEASE e ganhe 3.000 moedas!**

## v0.7.27
- **BÔNUS ATIVOS na tela:** Sorte (com o tempo que falta), VIP e Premium aparecem no menu e no Summon

## v0.7.26
- **ROBLOX PREMIUM:** quem tem Premium paga 10% a menos em todo Summon (soma com o VIP)

## v0.7.25
- **PACOTES DE DIAMANTES na Loja:** pelo triplo do preço dos pacotes de moedas, com os mesmos bônus
- **VIP agora deixa todo Summon 10% mais barato** e dá +10% de diamantes
- O Banner de Diamante agora custa 50 diamantes por Summon (450 no x10)
- Menu mais organizado: os atalhos ficaram alinhados e Códigos foi pro cantinho de baixo
- Os diamantes não ficam mais escondidos atrás das abas no Summon

## v0.7.24
- **JOGO EM 3 IDIOMAS!** Escolha Português, English ou Español pelas bandeiras nas Configurações
- **DIAMANTES!** Uma moeda nova que cai nas partidas (mais no Deserto e ainda mais no Natal)
- **BANNER DE DIAMANTE no Summon:** só slimes raros ou melhores, pagos com diamantes
- **Passe SUMMON RÁPIDO na Loja:** pula a animação do Summon
- **Como jogar com letras grandes:** WASD ou SETAS para mover, Q para a ult, Espaço ou Shift para o dash
- **Créditos com os nomes de todos os testers.** Obrigado!
- O Summon voltou a funcionar normalmente

## v0.7.23
- **Pacotes de moedas maiores rendem mais:** Baú de Moedas com +10% de bônus (2.750) e Tesouro de Moedas com +30% (13.000)

## v0.7.22
- **LOJA NOVA!** Abra pelo botão Loja ou clicando nas suas moedas: VIP e pacotes de moedas (em breve)
- **VIP: +25% de moedas em toda partida**, tag [VIP] dourada no chat, nome dourado no ranking e moldura dourada no perfil

## v0.7.21
- Slime Bolha: o estouro do tiro agora é mesmo um respingo de bolha (a explosão rosa saiu de vez)
- **Slime Supernova: cada onda e a explosão final da Estrela Viva agora tocam o som e dão o dano no mesmo instante**, mesmo se o jogo pausar

## v0.7.20
- **SONS NOVOS! 16 slimes ganharam som de ataque próprio e 17 ganharam som de ult próprio**: fogo de verdade, gelo estilhaçando, cristal de vidro, forja de lava, rugido do dragão, trovoada, laser da luz e muito mais
- **Slime de Terra: o Terremoto agora abre uma fenda gigante atravessando o mapa**
- Slime Supernova: cada onda de choque da Estrela Viva tem seu estrondo, no ritmo da ult
- Slime Bolha: o acerto agora é um respingo de bolha (sem a explosão rosa)
- Slime Aurora: o ataque básico usa o brilho da ult, bem mais baixinho

## v0.7.19
- **Inimigos redesenhados: contorno escuro e sombra embaixo dos pés**, bem mais fáceis de ver no chão
- **Inimigos na última evolução (10+ min) ficam maiores, com brilho e faíscas em volta**
- Inimigos piscam em branco ao levar dano e dão pulinhos ao andar
- **Campeão Dourado com dourado brilhante de verdade e aura dourada**

## v0.7.18
- **Perfil e ranking agora mostram sua posição exata até o top 100.** Abaixo disso aparece uma estimativa por faixa (TOP 500, TOP 1000...)

## v0.7.17
- **PERFIL!** Clique no seu nome no topo do menu para ver suas partidas, vitórias, recordes, abates, bosses, coleção e sua colocação no ranking

## v0.7.16
- **Conquistas novas: a página do fichário foi refeita**, com categorias, medalhas de Bronze, Prata, Ouro e Divina e as quase prontas no topo
- **26 conquistas novas (56 no total)**, incluindo cartas divinas e coop
- **9 relíquias agora são liberadas por conquistas**: Ímã de Gosma, Gosma Ricocheteira, Sino do Caos, Gosma Primordial, Slime Fantasma, Espinhos de Gel, Coroa de Gosma, Coração de Geleia e Laço de Amizade
- Enciclopédia agora pode ser completada e Todos os Slimes conta os slimes novos

## v0.7.15
- **11 RELÍQUIAS NOVAS:** Gota de Orvalho, Sapatilha de Gel, Ímã de Gosma, Gosma Ricocheteira, Espinhos de Gel, Coração de Geleia, Sino do Caos, Slime Fantasma, Coroa de Gosma, Gosma Primordial e Laço de Amizade (coop)!
- Tempestade de Gotas: agora caem gotas de veneno que estouram num respingo de chuva.

## v0.7.14
- **COOP: ALTAR DE RESSURREIÇÃO!** 3 minutos depois de um amigo cair, nasce um altar dourado onde ele morreu. Fique 10s parado em cima dele para revivê-lo!

## v0.7.13
- **Balanceamento das relíquias:**
- Gosto de Multidão: +1,5% de dano por inimigo perto (era 3%).
- Leque de Gosma agora é Épica.
- Casco Espelhado: devolve 40% do dano recebido (era 100%).
- Sanguessuga: no máximo 15% do dano vira vida.
- Pele Imortal: só dá pra ter 1.
- Ampulheta Mole: -12% na recarga da ult (era 8%). Casca Mole: -10% de dano recebido (era 6%).
- Fôlego de Geleia: agora também dá +5% de velocidade sempre.
- Colecionador: +2% de dano por ponto de raridade (era 1,2%).

## v0.7.12
- **Fichário: aba nova DIVINAS** com as 31 cartas divinas. Elas ficam escondidas até você conseguir cada uma!
- A carta divina agora aparece em destaque, com um brilho dourado atrás.

## v0.7.11
- Slime Supernova: o dano da Estrela Viva agora sai junto com cada explosão (e são 5 explosões com a carta Nova Eterna).
- Slime Supernova: as explosões da Estrela Viva dão mais dano.
- Slime Arcanjo: o raio de luz do Juízo Final agora cai certinho em cima do inimigo.

## v0.7.10
- **Ranking novo para o COOP:** abas DUO, TRIO e SQUAD com o melhor tempo de cada time!
- Slime Arcanjo: no Juízo Final cada inimigo ganha UM raio de luz que fica nele até dar todo o dano.

## v0.7.9
- **CARTAS DIVINAS!** Cada slime tem sua própria carta divina, tão rara quanto as míticas, que muda o tiro, a passiva ou a ult dele. Só aparece pro slime que você está usando!
- Slime da Água: com a carta Maremoto vêm duas tsunamis, uma de cada lado, que se chocam no meio.
- Slime Glitch: com a carta Erro Fatal os tiros podem apagar inimigos num glitch.
- **Slime Multiverso:** cada portal agora mira num inimigo diferente (o mais perto, o mais perigoso, o de mais vida, o mais longe e o de menos vida).
- Slime Multiverso: portais novos em pixel art e as 3 cópias da ult têm 5 portais cada.

## v0.7.8
- Relíquia Soco Pesado removida (tiros não empurram mais os inimigos).
- Pele Elástica: agora só dá pra ter 1 e dá 0,1s de invencibilidade ao levar dano.
- O Arquimago não recupera mais vida do nada (os Clérigos não curam mais bosses).
- **Arquimago e Rainha das Lâminas com 3x mais vida e Rei Paladino com 6x mais vida.**
- Bardos mais fortes: deixam a horda bem mais rápida e numa área maior.

## v0.7.7
- **Quem joga pela primeira vez agora começa com 1.000 moedas!**

## v0.7.6
- **Slime Arcanjo — JUÍZO FINAL redesenhado:** um sol sagrado surge no céu, um círculo dourado gira embaixo de você e pilares de luz caem em cada inimigo.
- **Slime Aurora — VÉU DA AURORA:** agora é uma cortina de aurora boreal (verde, roxa e rosa) varrendo a tela.
- Slime Glitch: som do tiro bem mais baixo.

## v0.7.5
- **Slime da Água — TSUNAMI redesenhada:** ondas gigantes enrolando com crista de espuma branca, sempre viradas pra onde vão, correndo em cima de água e espuma.
- Slime Bolha: som do tiro bem mais baixo e suave.

## v0.7.4
- **Slime Bolha: o tiro agora é uma bolha transparente que muda de cor**, balança no ar e estoura com som de bolha!

## v0.7.3
- **Slime da Água — TSUNAMI nova em pixel art:** um paredão de onda com espuma atravessa a tela com água correndo atrás e quebra em espirros no fim.
- Slime Magnético: o campo do Ímã agora aparece na hora em que você usa a ult.

## v0.7.2
- Slime Gravidade: no Esmagamento os inimigos sobem bem mais alto e despencam com tudo no chão.
- **Slime Supernova: durante a Estrela Viva você corre 3x mais rápido.**

## v0.7.1
- **Efeitos novos em pixel art!** Cada elemento agora tem sua própria explosão: o gelo estilhaça, a água espirra, o buraco negro suga tudo pra dentro, o raio solta faíscas elétricas, as plantas soltam folhas e muito mais.
- Faíscas de acerto e anéis de onda redesenhados.
- O teleporte do Mago agora mostra um círculo mágico de verdade no chão.

## v0.7.0
- **Slime Gravidade — nova ult ESMAGAMENTO:** todos os inimigos da tela flutuam no ar parados... e caem de uma vez levando muito dano (bosses ficam lentos).
- **Slime Buraco Negro — HORIZONTE DE EVENTOS novo:** o buraco engole os inimigos e CRESCE a cada um. No fim dispara um jato de luz, mais forte quanto mais ele comeu.
- Slime Buraco Negro no celular: o buraco nasce no maior monte de inimigos e o jato mira onde você tocar.
- **Slime Supernova — nova ult ESTRELA VIVA:** você vira uma estrela invencível por 5s, solta 3 ondas de choque que empurram e queimam e no fim explode a tela inteira.

## v0.6.9
- Coop: quem está assistindo agora mira os tomates com uma mirinha vermelha.
- Partidas com o MODO TESTE ligado não contam pro ranking nem pro recorde.

## v0.6.8
- Coop: quando alguém pausa o jogo, todo mundo fica parado e aparece AGUARDANDO "fulano pausou".

## v0.6.7
- **Celular:** as ults que seguem o mouse (Furacão, Bolha, Colapso, Buraco Negro, Raio Celestial, Tsunami...) agora miram sozinhas no monte de inimigos mais cheio. Encostar o dedo na tela mira onde você tocar.
- Celular: o Slime do Vazio ganhou o botão ORBE (segure pra carregar, solte pra disparar).

## v0.6.6
- **Ressurreição do Arcanjo nova:** ele sobe brilhando num pilar de luz, asas gigantes surgem atrás dele e ele desce revivendo numa explosão de luz sagrada!

## v0.6.5
- Coop: a recarga da ult e do dash para de correr na tela enquanto alguém escolhe carta ou abre baú.
- **Segure TAB:** além das relíquias, agora mostra os STATUS do seu slime (dano, vida máxima, velocidade de tiro, crítico, recarga da ult e muito mais).
- **Ranking da partida** no canto da tela: dano e abates de cada jogador ao vivo.

## v0.6.4
- Slime Gravidade: a aura dá dano bem mais rápido, e fica ainda mais rápida com velocidade de tiro.
- Quando tem inimigo demais em volta, os novos começam a nascer um pouco mais longe.

## v0.6.3
- A aura do Slime Gravidade (e os efeitos das ults no chão) não entram mais embaixo do chão.
- Slime Gravidade: a aura dá dano sem som nem animação de tiro.
- O ponto de nascer não deixa mais o slime mais alto que o resto do mapa.

## v0.6.2
- Eventos de SORTE deixavam as cartas e os baús raros demais. Agora a sorte do evento vale com tudo no Summon e só um pouquinho nas cartas e baús.

## v0.6.1
- **Slime Gravidade não atira mais:** a AURA GRAVITACIONAL esmaga todo mundo dentro dela e deixa 60% mais lento. Passiva nova: +25% de vida.
- **Nova ult Colapso Gravitacional:** uma singularidade no mouse suga e gira todos os inimigos e explode no fim.
- **Carta nova: Gosma Gorda!** Aumenta o tamanho de tiros, explosões, buracos negros, auras e golpes.
- Slimes corpo a corpo: alcance aumenta a distância do golpe e tamanho deixa o golpe mais largo.

## v0.6.0
- **NOVO SLIME DIVINO: SLIME ARCANJO!** Só aparece no Summon (0,01%).
- Atira um leque de penas de luz douradas que perseguem os inimigos.
- **Ressurreição:** uma vez por partida, quando você morreria, volta com metade da vida numa explosão de luz sagrada.
- **Ult Juízo Final:** o céu se abre, lanças de luz chovem em todos os inimigos e os bosses levam um raio sagrado gigante.
- Se ele sair no Summon, os céus se abrem e o Arcanjo desce abrindo as asas!

## v0.5.7
- **A raridade SECRETO agora se chama DIVINO**, com cor dourada brilhante.
- Na roleta do Summon, os slimes PRISMÁTICOS e DIVINOS têm borda colorida mudando de cor.
- As chances do Summon na tela agora mostram a sorte do evento na hora.

## v0.5.6
- **Eventos de SORTE agora valem de verdade no Summon:** com 5X as raridades altas ficam 5 vezes mais fáceis, e com sorte muito alta comum e incomum nem aparecem mais.

## v0.5.5
- Eventos de SORTE agora mostram um trevo de 4 folhas brilhando na tela com o multiplicador.

## v0.5.4
- **Eventos de SORTE:** quando estiver ativo, aparece no topo da tela e Summon, baús e cartas ficam mais raros.
- **Slime da Água: nova ult TSUNAMI!** Uma onda gigante atravessa a tela e carrega todos os inimigos com ela.
- Slime Buraco Negro: o tiro e a ult agora mostram um buraco negro de verdade, com disco de luz girando.
- A aura do Slime Gravidade e a runa de teleporte do Mago agora ficam deitadas no chão.

## v0.5.3
- **Celular:** novo botão redondo de DASH no canto da tela, que enche enquanto recarrega.
- **Coop:** JOGAR DE NOVO puxa todo mundo da partida de volta pro mapa, com tempo zerado e sem inimigos.

## v0.5.2
- **Se o Slime Invocador sair no Summon:** rituais mágicos se desenham pela tela, se juntam num círculo gigante e o Invocador surge num pilar de luz com mini slimes girando!

## v0.5.1
- Na coleção, a borda dos slimes PRISMÁTICOS fica trocando de cor em arco-íris (e a dos SECRETOS pisca).

## v0.5.0
- **Slime de Vento:** o Furacão agora segue o seu mouse! Leve ele pra onde quiser.
- **Slime Planta:** raízes brotam do chão e enrolam os inimigos em vinhas.
- **Slime Bolha:** a ult virou uma BOLHA GIGANTE que prende todo mundo e estoura em bolhinhas.
- **Slime de Cristal:** cristais de verdade caem do céu e estilhaçam nos inimigos.
- **Slime Estelar:** nova ult Chuva de Estrelas, com estrelas cadentes atravessando a tela.
- **Slime Supernova:** a estrela se comprime puxando tudo e EXPLODE em luz branca.
- **Slime Gravidade:** o campo agora deixa os inimigos 50% mais lentos e é maior. Big Bang com implosão e onda de choque.
- **Slime do Vazio:** segure o clique pra carregar um orbe gigante! Dimensão do Vazio com tela nova.
- **Slime Multiverso:** sai um tiro de cada portal.
- **Slime Invocador:** não atira mais, invoca aliados a cada 3s que ficam mais fortes com os seus status.
- **Slime Aurora:** o tiro deixa uma fita de luz ondulante na cor da fase.
- Eclipse Sombrio sem a lua no céu.
- **Novo ranking: TEMPO TOTAL jogado.**
- Configurações: botão de volume do som.
- Som de pegar XP trocado por um sininho brilhante mais suave.

## v0.4.6
- **Coop bem melhor:** quando um amigo escolhe carta ou abre baú, todo mundo fica parado e aparece AGUARDANDO com o nome dele.
- Coop: a barra de XP e o nível agora são sempre iguais pra todo mundo.
- Coop: cada jogador pega o seu baú (o baú fica no chão até todos pegarem). Baús caem com metade da frequência no coop.
- **Coop: quem morre vira espectador** e pode clicar na tela pra jogar TOMATES nos inimigos!
- A recarga da ult e do dash não corre mais enquanto você escolhe carta ou abre baú.
- JOGAR DE NOVO agora repete o mesmo mapa.
- Recarga da ult: cartas e relíquias juntas reduzem no máximo 50%.
- Configurações: a distância da câmera fica salva, opção de pular a animação do Summon e cor do mouse (verde, roxo ou azul).
- Quem tem o modo teste pode ligar e desligar ele nas configurações.
- O Trenó do Papai Noel agora joga enfeites verdes de cura e bombas de Natal.
- **Ults com visual próprio:** Maré, Erupção, Terremoto, Tempestade de Areia e Congelar.
- Rio de Lava bem mais largo e dura mais. Raio Celestial com o dobro da largura e muito mais alcance.

## v0.4.5
- Executor Gelatinoso: agora só executa inimigos que já estão abaixo de 20% de vida (antes matava inimigos com muito mais vida). Mesmo com várias cópias, nunca passa de 20%.

## v0.4.4
- **Slime das Sombras ganhou uma ult nova: Eclipse Sombrio!** O céu escurece em roxo, uma lua negra surge e as sombras caçam os inimigos, marcando todos pra levarem muito mais dano.
- Slime das Sombras: todo inimigo que morre agora explode numa sombra roxa bem mais forte.
- **Coop: todo mundo vê as ults e os efeitos de tela dos amigos** (Eclipse, Tempo Parado, Glitch, Vazio), com o nome de quem usou.

## v0.4.3
- **Todos os slimes agora têm som:** cada elemento tem seu tiro (pop, zap, whoosh, espada...) e cada ult tem seu efeito sonoro.
- **Slime do Tempo:** ao parar o tempo, a tela fica em sépia, um relógio gigante aparece e dá pra ouvir o tique-taque. Inimigos parados ganham um reloginho em cima.
- Slime Bolha mais forte: bolhas maiores e com mais dano, +15% de dano e a ult prende 14 inimigos.
- Slime Venenoso mais fraco: o veneno acumula menos e espalha menos.

## v0.4.2
- **Pegar XP agora faz plim!** Cada cor tem seu som, e pegando vários seguidos o som vai subindo.
- No modo teste, trocar de slime agora também troca a passiva (ex.: a cura por abate do Slime de Sangue).

## v0.4.1
- **Modo teste secreto:** com o código certo aparece um botão TESTE na partida para trocar de slime, pegar relíquias, chamar bosses e muito mais (partidas assim não entram no ranking).
- Subir de nível voltou a funcionar normalmente.

## v0.4.0
- **MODO COOP!** Crie uma sala, passe o código e jogue com até 4 amigos. Vocês sobem de nível juntos, pegam os baús juntos e escolhem as cartas ao mesmo tempo.
- Jogar sozinho agora abre uma partida só sua: ninguém mais entra no meio.
- Slime de Sangue cura um pouco mais a cada abate.

## v0.3.4
- Slime de Sangue: as garras não curam mais a cada golpe (a cura por abate continua).

## v0.3.3
- **Novo slime SECRETO: Slime Invocador!** Abre portais e invoca mini slimes aliados sem parar, e os inimigos que ele derrota voltam como zumbis do seu lado. Só aparece no Summon...
- O Slime Rei Dourado foi substituído pelo Invocador (quem tinha o Rei ganhou o Invocador).

## v0.3.2
- Os slimes **SECRETOS** agora podem sair no Summon... com 0,01% de chance. Boa sorte!
- Se o Slime Glitch sair no Summon, a tela inteira buga antes de ele aparecer gigante.

## v0.3.1
- Baús caem com metade da frequência: cada baú vale mais!

## v0.3.0
- **Nova raridade: SECRETO!** Dois slimes que não saem no Summon... você vai ter que descobrir como conseguir.
- **Slime Glitch:** tiros bugados que se duplicam e teleportam, e a ult CRASH, que trava o jogo e apaga metade dos inimigos.
- **Slime Rei Dourado:** mais moedas no fim da partida, moedas que quicam e a ult Chuva de Ouro.
- **Corpo a corpo:** os slimes de Terra, Metal Vivo e Sangue agora lutam de perto: soco que empurra, serras girando e garras que roubam vida.
- As setas das investidas dos bosses agora apontam para o lado certo.

## v0.2.7
- **Carta nova: Gosma Apressada!** Sua ult recarrega mais rápido.
- A carta Gosma da Sorte ganhou um desenho novo com trevo de quatro folhas.
- As Gotas Orbitais giram bem mais longe do slime.
- O menu ficou mais limpo: as novidades agora ficam no botão da versão.

## v0.2.6
- O Slime Aurora agora muda de cor de verdade: fica verde, azul e roxo junto com o poder de cada cor.

## v0.2.5
- Os tiros do Slime Aurora ficaram maiores e brilhantes, com a cor bem forte.
- Os ícones de status agora aparecem em cima da cabeça dos inimigos.
- A Rainha não dá mais investidas enquanto você escolhe uma carta.

## v0.2.4
- **Agora dá pra ver o que está acontecendo com cada inimigo:** caveirinha quando está envenenado, foguinho quando está queimando, floco de neve quando está congelado e espiral quando está lento.
- **Curas brilham:** cruzinhas verdes sobem em volta do slime na ult de cura, no Oásis e nos presentes verdes.

## v0.2.3
- Os tiros dos bosses viraram **orbes brilhantes**, e as lâminas da Rainha giram no ar.
- **Raios de verdade!** Os ataques elétricos agora são raios em zigue-zague piscando.
- As poças borbulham no chão, e os redemoinhos e o Buraco Negro giram em espiral.
- O Cometa de Gosma cai como um meteoro em chamas, e a Tempestade de Gotas chove gotinhas de gosma.

## v0.2.2
- **Efeitos novos em pixel art!** As explosões agora são nuvens animadas que se desfazem em fumaça, na cor de cada poder.
- Os ataques dos bosses mostram um alvo no chão que vai enchendo até o impacto, e as investidas mostram setas no caminho.
- Cada acerto solta uma faísca, e os críticos brilham em dourado.

## v0.2.1
- **O Slime Aurora ficou muito mais forte!** Agora ele muda de cor a cada 8 segundos: verde dá mais dano e cura, azul atira mais rápido e roxo acerta mais críticos.
- Os tiros do Aurora mudam com a cor: o verde envenena, o azul deixa lento e o roxo marca o inimigo.
- **Nova ult do Aurora:** uma cortina de luz colorida varre a tela, destrói os inimigos, cura você e te protege por 5 segundos.

## v0.2.0
- **Menu novinho!** Mais colorido, com seu avatar do Roblox, seu recorde e suas moedas lá em cima.
- **Ranking repaginado:** veja o pódio dos melhores jogadores e com qual slime cada um bateu o recorde.
- **Classificação completa:** o top 10 de tempo e de abates, e onde você está nela.

## v0.1.9
- O mapa de Gelo entrou no clima: agora é **NATAL**! Enfrente Elfos Travessos, Renas Velozes e Soldados Quebra-Nozes.
- O **Trenó do Papai Noel** passa jogando presentes: o verde cura e dá XP, o vermelho explode!
- Cada mapa agora tem sua dificuldade: Campo NORMAL, Deserto DIFÍCIL e Natal EXTREMO.
- Os inimigos ficam bem mais fortes com o tempo. Prepare-se!
- Os bosses agora têm o triplo de vida.
- Nova opção nas configurações: mirar o tiro com o mouse.
- O Mago não teleporta mais enquanto você abre um baú, e uma runa no chão mostra onde ele vai aparecer.

## v0.1.8
- **Mapas novos!** Escolha entre Campo, Deserto e Gelo ao apertar JOGAR.
- **Deserto:** libera com recorde de 5:00 e dá mais moedas. Cuidado com a Tempestade de Areia e procure o Oásis pra se curar.
- **Gelo:** libera com recorde de 10:00 e dá ainda mais moedas. Enfrente a Nevasca e fuja da Chuva de Estalactites.
- Menu com moedas no topo e um ranking com os melhores jogadores.

## v0.1.7
- Melhorias por dentro do jogo pra deixar tudo mais estável.
- Os códigos de moedas agora funcionam pra todo mundo.

## v0.1.6
- **Novo inimigo: o Ladrão Dourado!** Ele aparece de vez em quando e sai correndo. Pegue antes que fuja e ganhe um baú.
- Quando você ganha uma relíquia, agora aparece o desenho dela.
- Leque de Gosma, Gosto de Multidão e Prisma Absoluto ganharam desenhos novos.

## v0.1.5
- As 60 relíquias ganharam desenhos novos em pixel art (com gosma!).
- O Slime Gravidade mostra uma aura roxa com o alcance da Repulsão.
- O Raio Celestial do Slime de Luz agora sai certinho de dentro do slime.

## v0.1.4
- O chão não cobre mais os inimigos, as poças e os avisos.
- A Marca Sombria do Slime das Sombras voltou a aparecer nos inimigos.
- As poças, como o Rio de Lava, voltaram a aparecer.
- O arqueiro agora atira flechas de verdade.
- A última evolução dos inimigos ficou com o visual mais limpo.
- Os inimigos soltam partículas da própria cor quando morrem.
- Ao acelerar o baú, dá pra ver a relíquia por mais tempo.
- Modo infinito dá 50% a mais de moedas.

## v0.1.3
- Inimigos e bosses agora seguram as armas na mão.
- O arqueiro tem arco e aljava, e o esqueleto ganhou um punho de osso.

## v0.1.2
- A tela de configurações voltou a funcionar.
- Letras com acento não aparecem mais estranhas.
- Menu e Summon mais limpos.

## v0.1.1
- **Slime do Vazio:** o tiro cresce a cada acerto, e a ult leva você pra dimensão do vazio.
- **Slime Gravidade:** agora empurra os inimigos pra longe.
- **Slime de Luz:** a ult é um raio de luz que segue o mouse.
- **Slime Multiverso:** os tiros saem de portais coloridos, cada cor com um poder diferente.
- O Roll virou **Summon**, com banners.
- O XP agora vem em orbes coloridos.
- Barra de XP e minimapa em lugares novos.
- Passe o mouse na ult pra ver o que ela faz.
- Novas opções: tirar o tremor da tela e pular a animação do baú.
- Ajustes nas relíquias Explosão Viscosa e Mochila Aberta e no Dragão.
- Os baús ficam mais raros com o tempo.
- As pedras grandes agora bloqueiam o slime.
- Os tiros já saem na direção certa.

## v0.1
- 28 slimes elementais, cada um com seu tiro e sua ult.
- 60 relíquias, 30 conquistas e um fichário pra colecionar.
- Muitos inimigos e 3 bosses.
- Aba de códigos.
