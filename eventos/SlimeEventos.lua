--[[
	SLIME SURVIVORS - EVENTOS ALEATORIOS DA PARTIDA
	Tipo: ModuleScript (nome: SlimeEventos) | Onde: ServerScriptService
	ALTAR AMALDICOADO: fique 8s no circulo com a horda vindo -> bau raro ou melhor.
	CACADA: um campeao marcado; mate em 30s -> carta extra pra todo mundo.
	MERCADOR: chegue perto dele e troque vida, moedas ou uma reliquia por outra melhor.
	DEUSA SLIME: desce do ceu e cada jogador escolhe 1 de 3 bencaos (valem ate o fim da partida).
	Um evento por vez. Nao comecam com boss vivo, no Heroi, na Torre nem na partida tutorial.
	O cliente (Slimeeventos) desenha pelas pecas de workspace.SlimeEventosFx e pelos atributos dessa pasta.
]]
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local E = {}
local ctx
local FLAT = Vector3.new(1, 0, 1)
local FIRST, EVERY = { 90, 130 }, { 110, 170 } -- segundos de partida
local WEIGHT = { altar = 3, cacada = 3, mercador = 2.5, deusa = 1.5 }
local DEUSA_MAX = 2 -- por partida
local ALTAR = { raio = 9, segundos = 8, prazo = 45 }
local CACADA = { prazo = 30, vida = 5 }
local MERCADOR = { prazo = 30, raio = 7, moedas = 2000, vida = 20 }

local folder = workspace:FindFirstChild("SlimeEventosFx") or Instance.new("Folder")
folder.Name = "SlimeEventosFx"
folder:ClearAllChildren()
folder.Parent = workspace

local BENCAOS = {
	{ stat = "dmg", value = 25, name = "Bênção da Força", text = "+25% de dano" },
	{ stat = "rate", value = 20, name = "Bênção da Fúria", text = "+20% de velocidade de tiro" },
	{ stat = "hp", value = 30, name = "Bênção da Vida", text = "+30% de vida máxima" },
	{ stat = "speed", value = 12, name = "Bênção do Vento", text = "+12% de velocidade" },
	{ stat = "ultCd", value = 15, name = "Bênção do Tempo", text = "-15% no tempo de recarga da ult" },
	{ stat = "size", value = 20, name = "Bênção do Colosso", text = "+20% no tamanho de tiros, explosões, auras e golpes" },
	{ stat = "regen", value = 4, flat = true, name = "Bênção da Cura", text = "+4 de vida por segundo" },
	{ stat = "luck", value = 30, name = "Bênção da Sorte", text = "+30% de sorte (baús e cartas raras)" },
}

local run -- { lastT, next, last, deusas, ev = evento atual }

local function party()
	local list = {}
	for _, pl in Players:GetPlayers() do
		if ctx.playing(pl) and ctx.P[pl] and ctx.getAlive(pl) then
			table.insert(list, pl)
		end
	end
	return list
end
local function shout(list, text, color, size)
	for _, pl in list do
		ctx.fxEvent:FireClient(pl, "shout", text, color, 0.5, size or 36)
	end
end
local function spotNear(root, distance)
	local a = math.random() * math.pi * 2
	local p = root.Position + Vector3.new(math.cos(a), 0, math.sin(a)) * distance
	return Vector3.new(math.clamp(p.X, -285, 285), root.Position.Y - 2.85, math.clamp(p.Z, -285, 285))
end
local function marker(kind, position)
	local part = Instance.new("Part")
	part.Name = kind
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch = true, false, false, false
	part.Transparency = 1
	part.Size = Vector3.one
	part.Position = position
	part:SetAttribute("Evento", kind)
	part.Parent = folder
	return part
end
local function hud(kind, left, progress)
	folder:SetAttribute("Nome", kind)
	folder:SetAttribute("Resta", left and math.max(0, math.ceil(left)) or nil)
	folder:SetAttribute("Progresso", progress)
end
local function finish()
	local ev = run and run.ev
	if ev and ev.part then
		ev.part:Destroy()
	end
	if run then
		run.ev = nil
		run.next = run.lastT + math.random(EVERY[1], EVERY[2])
	end
	hud(nil, nil, nil)
end
local function queue(pl, request)
	local p = ctx.P[pl]
	if p then
		table.insert(p.queue, request)
		ctx.openNext(pl)
	end
end

local START, STEP = {}, {}

----------------------------------------------------------------
-- ALTAR AMALDICOADO
----------------------------------------------------------------
function START.altar(list, root)
	local ev = { left = ALTAR.prazo, done = 0, spawnT = 0, part = marker("altar", spotNear(root, 24)) }
	ev.part:SetAttribute("Raio", ALTAR.raio)
	shout(list, "ALTAR AMALDIÇOADO! FIQUE NO CÍRCULO", Color3.fromRGB(200, 110, 255))
	return ev
end
function STEP.altar(ev, dt, list)
	local inside
	for _, pl in list do
		local root = ctx.getAlive(pl)
		if ((root.Position - ev.part.Position) * FLAT).Magnitude <= ALTAR.raio then
			inside = root
		end
	end
	if inside then
		ev.done += dt
		ev.spawnT -= dt
		if ev.spawnT <= 0 then -- a maldicao chama a horda
			ev.spawnT = 0.45
			for _ = 1, 2 do
				local a = math.random() * math.pi * 2
				ctx.spawnAt(inside, math.random() < 0.3 and "fast" or "normal", ev.part.Position + Vector3.new(math.cos(a), 0, math.sin(a)) * 26)
			end
		end
	else
		ev.left -= dt
		ev.done = math.max(0, ev.done - dt * 0.5)
	end
	hud("altar", ev.left, math.min(1, ev.done / ALTAR.segundos))
	if ev.done >= ALTAR.segundos then
		local at = ev.part.Position + Vector3.new(0, 1.35, 0)
		ctx.burst(at, 12, Color3.fromRGB(190, 90, 255))
		ctx.dropChest(at + Vector3.new(4, 0, 4), math.max(3, ctx.rollChestRarity(list[1])))
		shout(list, "MALDIÇÃO QUEBRADA! PEGUE O BAÚ!", Color3.fromRGB(255, 210, 74))
		return true
	elseif ev.left <= 0 then
		shout(list, "O ALTAR SE APAGOU...", Color3.fromRGB(200, 200, 220), 24)
		return true
	end
end

----------------------------------------------------------------
-- CACADA
----------------------------------------------------------------
function START.cacada(list, root)
	local spot = spotNear(root, 30)
	local part = ctx.spawnAt(root, "elite", spot)
	local enemy = part and ctx.enemies[part]
	if not enemy then
		return nil
	end
	enemy.health *= CACADA.vida * (1 + 0.6 * (#list - 1))
	enemy.maxHealth = enemy.health
	part:SetAttribute("Caca", true)
	shout(list, "CAÇADA! MATE O CAMPEÃO MARCADO", Color3.fromRGB(255, 80, 90))
	return { left = CACADA.prazo, target = part, enemy = enemy }
end
function STEP.cacada(ev, dt, list)
	ev.left -= dt
	if ctx.enemies[ev.target] ~= ev.enemy then
		if ev.enemy.health <= 0 then
			shout(list, "CAÇADA COMPLETA! CARTA EXTRA!", Color3.fromRGB(255, 210, 74))
			for _, pl in list do
				queue(pl, { kind = "caca", level = pl:GetAttribute("Nivel") or 1 })
			end
		end
		return true
	end
	hud("cacada", ev.left, math.clamp(ev.enemy.health / ev.enemy.maxHealth, 0, 1))
	if ev.left <= 0 then
		ctx.burst(ev.target.Position, 6, Color3.fromRGB(255, 80, 90))
		ctx.removeEnemy(ev.target)
		shout(list, "O ALVO FUGIU...", Color3.fromRGB(200, 200, 220), 24)
		return true
	end
end

----------------------------------------------------------------
-- MERCADOR MISTERIOSO
----------------------------------------------------------------
function START.mercador(list, root)
	local ev = { left = MERCADOR.prazo, seen = {}, part = marker("mercador", spotNear(root, 20)) }
	shout(list, "MERCADOR MISTERIOSO! CHEGUE PERTO DELE", Color3.fromRGB(110, 230, 170))
	return ev
end
function STEP.mercador(ev, dt, list)
	ev.left -= dt
	local waiting = false
	for _, pl in list do
		if not ev.seen[pl] then
			local root = ctx.getAlive(pl)
			if ((root.Position - ev.part.Position) * FLAT).Magnitude <= MERCADOR.raio and not ctx.P[pl].cards then
				ev.seen[pl] = true
				queue(pl, { kind = "mercador" })
			else
				waiting = true
			end
		end
	end
	hud("mercador", ev.left)
	if ev.left <= 0 or not waiting then
		ctx.burst(ev.part.Position + Vector3.new(0, 2, 0), 5, Color3.fromRGB(110, 230, 170))
		return true
	end
end

-- reliquia que pode sair na troca (sorteia uma das que ele tem, de Comum a Lendaria)
local function tradable(p)
	local ids = {}
	for id in p.stacks do
		local relic = ctx.Relics.BY_ID[id]
		if relic and relic.rarity <= 5 then
			table.insert(ids, id)
		end
	end
	return ids[1] and ids[math.random(#ids)]
end

----------------------------------------------------------------
-- DEUSA SLIME
----------------------------------------------------------------
function START.deusa(list)
	run.deusas += 1
	for _, pl in list do
		local p = ctx.P[pl]
		p.grace = math.max(p.grace or 0, os.clock() + 3.2) -- ninguem apanha enquanto ela desce
		ctx.fxEvent:FireClient(pl, "evento", "deusa")
	end
	return { left = 2.6 }
end
function STEP.deusa(ev, dt, list)
	ev.left -= dt
	if ev.left <= 0 then
		for _, pl in list do
			queue(pl, { kind = "bencao" })
		end
		return true
	end
end

----------------------------------------------------------------
-- CARTAS (o SlimeServer chama ao abrir a tela e ao escolher)
----------------------------------------------------------------
E.KINDS = { bencao = true, mercador = true }
function E.options(player, kind)
	local options = {}
	if kind == "bencao" then
		local pool = table.clone(BENCAOS)
		for _ = 1, 3 do
			local b = table.remove(pool, math.random(#pool))
			table.insert(options, { stat = b.stat, value = b.value, flat = b.flat, name = b.name, text = b.text, art = b.stat, rarity = 10 })
		end
		return options
	end
	local p = ctx.P[player]
	if ctx.stat(player, "hp") > -0.55 then
		table.insert(options, { trade = "vida", icon = 0, stat = "evo", value = 0, rarity = 11, name = "Pacto de Vida", text = "Perca " .. MERCADOR.vida .. "% da vida máxima e ganhe uma relíquia ÉPICA" })
	end
	if (player:GetAttribute("Moedas") or 0) >= MERCADOR.moedas then
		table.insert(options, { trade = "moedas", icon = 1, stat = "evo", value = 0, rarity = 11, name = "Saco de Moedas", text = "Pague 2.000 moedas e ganhe uma relíquia LENDÁRIA" })
	end
	local id = tradable(p)
	if id then
		table.insert(options, { trade = "reliquia", relic = id, icon = 2, stat = "evo", value = 0, rarity = 11, name = "Troca de Relíquia", text = "Entregue uma relíquia sua, sorteada, e ganhe outra 2 raridades acima" })
	end
	table.insert(options, { trade = "nada", icon = 3, stat = "evo", value = 0, rarity = 1, name = "Não, obrigado", text = "Ir embora sem trocar nada" })
	return options
end
function E.trade(player, option)
	local p = ctx.P[player]
	local rarity
	if option.trade == "vida" then
		p.buffs.hp = (p.buffs.hp or 0) - MERCADOR.vida / 100
		rarity = 4
	elseif option.trade == "moedas" then
		local coins = player:GetAttribute("Moedas") or 0
		if coins < MERCADOR.moedas then
			return
		end
		player:SetAttribute("Moedas", coins - MERCADOR.moedas)
		rarity = 5
	elseif option.trade == "reliquia" and (p.stacks[option.relic] or 0) > 0 then
		rarity = math.min(7, ctx.Relics.BY_ID[option.relic].rarity + 2)
		p.stacks[option.relic] -= 1
		if p.stacks[option.relic] <= 0 then
			p.stacks[option.relic] = nil
			local at = table.find(p.order, option.relic)
			if at then
				table.remove(p.order, at)
			end
		end
	end
	if rarity then
		ctx.giveRelic(player, ctx.pickRelicId(player, rarity), true)
	end
end

----------------------------------------------------------------
-- RELOGIO
----------------------------------------------------------------
local function allowed(list)
	for _, pl in list do
		if pl:GetAttribute("Boss") or pl:GetAttribute("Modo") == "torre" or pl:GetAttribute("PartidaTutorial") then
			return false
		end
	end
	return not ctx.heroFight()
end
local function begin(kind, list)
	local ev = START[kind](list, ctx.getAlive(list[math.random(#list)]))
	if ev then
		ev.kind = kind
		run.ev, run.last = ev, kind
	else
		run.next = run.lastT + 20
	end
end
local acc = 0
local function step(delta)
	acc += delta
	if acc < 0.1 then
		return
	end
	local dt = acc
	acc = 0
	local list = party()
	if #list == 0 then
		if run then
			finish()
			run = nil
		end
		return
	end
	if ctx.isPaused() then
		return
	end
	local t = 0
	for _, pl in list do
		t = math.max(t, pl:GetAttribute("Tempo") or 0)
	end
	if not run or t < run.lastT - 3 then -- partida nova
		if run then
			finish()
		end
		run = { lastT = t, next = t + math.random(FIRST[1], FIRST[2]), deusas = 0 }
	end
	run.lastT = t
	local ev = run.ev
	if ev then
		if ctx.heroFight() or STEP[ev.kind](ev, dt, list) then
			finish()
		end
	elseif t >= run.next and allowed(list) then
		local total, options = 0, {}
		for kind, w in WEIGHT do
			if kind ~= run.last and not (kind == "deusa" and run.deusas >= DEUSA_MAX) then
				total += w
				table.insert(options, { kind, w })
			end
		end
		local r = math.random() * total
		for _, o in options do
			r -= o[2]
			if r <= 0 then
				begin(o[1], list)
				break
			end
		end
	end
end

-- modo teste: comeca um evento agora
function E.force(kind)
	local list = party()
	if START[kind] and run and #list > 0 then
		finish()
		begin(kind, list)
	end
end

function E.init(context)
	ctx = context
	hud(nil, nil, nil)
	local warned = 0
	RunService.Heartbeat:Connect(function(dt)
		local ok, err = pcall(step, dt)
		if not ok and os.clock() - warned > 5 then
			warned = os.clock()
			warn("[SlimeEventos] " .. tostring(err))
		end
	end)
end

return E
