--[[
	DESAFIO DO DIA: regras e sorteio do dia. Tipo: ModuleScript | Onde: ReplicatedStorage (SlimeDesafios)
	Todo mundo joga o mesmo slime, mapa e regra. Troca a meia-noite de Brasilia. Servidor: SlimeDesafioServer | Tela: Slimedesafio
]]
local Types = require(script.Parent:WaitForChild("SlimeTypes"))
local M = { DURA = 600, ESTRELAS = 3, PREMIO = 300, EXTRA = 50, SEQ_MAX = 7, ICONES = "rbxassetid://81287431352074" }
local C = Color3.fromRGB
M.LIST = {
	{ id = "gigantes", name = "GIGANTES", desc = "Inimigos com o dobro do tamanho e da vida, mas são metade da horda.", color = C(170, 180, 205) },
	{ id = "formigueiro", name = "FORMIGUEIRO", desc = "Inimigos minúsculos e fracos. Só que são 3x mais!", color = C(255, 150, 90) },
	{ id = "sodash", name = "SÓ DASH", desc = "Você não atira. O dash atropela todo mundo e volta bem rápido.", color = C(110, 215, 255) },
	{ id = "vidro", name = "SLIME DE VIDRO", desc = "Você dá 5x de dano, mas 3 golpes te quebram.", color = C(170, 230, 255) },
	{ id = "ults", name = "ULT SEM PARAR", desc = "A ult volta em 5 segundos. O tiro normal fica bem lento.", color = C(255, 180, 70) },
	{ id = "escuro", name = "NO ESCURO", desc = "A luz apagou! Você só enxerga em volta do seu slime.", color = C(140, 130, 220) },
	{ id = "batata", name = "BATATA QUENTE", desc = "Uma bomba gruda em você. Encoste num inimigo pra passar antes que ela exploda!", color = C(255, 110, 70) },
	{ id = "baus", name = "CHUVA DE BAÚS", desc = "Um baú a cada 20 segundos, mas sem subir de nível.", color = C(255, 210, 80) },
	{ id = "troca", name = "TROCA-TROCA", desc = "A cada 1 minuto você vira outro slime.", color = C(190, 130, 255) },
	{ id = "lava", name = "CHÃO DE LAVA", desc = "Partes do chão pegam fogo e mudam de lugar. Queima você e os inimigos!", color = C(255, 90, 50) },
}
M.BY_ID = {}
for i, r in M.LIST do
	r.i = i
	M.BY_ID[r.id] = r
end
M.SLIMES = {} -- so os que qualquer um ve na colecao (sem divinos nem secretos)
for _, s in Types.LIST do
	if not s.secret then
		table.insert(M.SLIMES, s.id)
	end
end
table.sort(M.SLIMES)
local MAPAS = { "campo", "deserto", "gelo" }
M.MAPA_NOME = { campo = "CAMPO", deserto = "DESERTO", gelo = "NATAL" }
local OFFSET = 3 * 3600 -- meia-noite de Brasilia
function M.dayOf(t)
	return math.floor((t - OFFSET) / 86400)
end
function M.today(t)
	local day = M.dayOf(t)
	return {
		day = day, reset = (day + 1) * 86400 + OFFSET,
		rule = M.LIST[(day * 7 + 3) % #M.LIST + 1], -- (7 e 10 sem divisor comum: passa pelas 10 antes de repetir)
		slime = M.SLIMES[(day * 17 + 5) % #M.SLIMES + 1],
		map = MAPAS[day % #MAPAS + 1],
	}
end
function M.prize(streak)
	return M.PREMIO + M.EXTRA * (math.clamp(streak, 1, M.SEQ_MAX) - 1)
end
return M
