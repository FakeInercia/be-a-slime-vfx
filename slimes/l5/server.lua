--[[
	SLIME SURVIVORS - LEVA 5: CARTEIRO (epico), CAMALEAO (mitico) e MARIONETISTA (secreto)
	Tipo: ModuleScript (nome: SlimeLeva5) | Onde: ServerScriptService
	Numeros do tiro/ult no SlimeTypes; o resto na tabela N. Desenho: Slimeleva5 (cliente).
	Avisos: SlimeFx("leva5", oque, ...). Pecas no mundo: workspace.SlimeLeva5Fx
]]
local Players = game:GetService("Players")
local M = {}
local FLAT = Vector3.new(1, 0, 1)
local N = {
	carteiro = {
		cada = 5, prazo = 14, perto = 14, longe = 30, pega = 4.5, corre = 0.25, atropela = 1.1,
		premio = { raio = 13, poder = 6, xp = 5 }, seq = { dano = 0.08, vel = 0.03, max = 10 },
		bomba = { cresce = 10, estoura = 12, poder = 5, extra = 17, raio = 9, volta = 4, dor = 0.15 },   -- evolucao 1
		rota = { raio = 17, linha = 5, fecha = 9, volta = 4 },                                             -- evolucao 2
		alvo = { alcance = 45, pulo = 28, prazo = 5, poder = 7, raio = 9, bonus = 0.2, max = 10, volta = 3 }, -- evolucao 3
	},
	camaleao = {
		lingua = 5, alcance = 26, engole = 1.5,
		quimera = 0.75,                                                          -- evolucao 1
		camufla = { parado = 0.9, cresce = 3, max = 6, raio = 16, poder = 2 },   -- evolucao 2
		barriga = { max = 6, lingua = 1.3, poder = 3.5, raio = 6, combo = 0.15 }, -- evolucao 3
		cego = 2,
	},
	marionetista = {
		alcance = 42, corda = 36, vel = 46, cada = 0.34, golpes = 45, poder = 1.7, raio = 2.6, volta = 0.7,
		abates = { 60, 160 }, elenco = 0.03, elencoMax = 20, quebra = { raio = 8, poder = 6 },
		mestre = { vel = 95, giro = 13, max = 4 },                                   -- evolucao 1
		duble = { isca = 0.6, raio = 30, custo = 4, estouro = 10, poder = 8 },       -- evolucao 2
		corda5 = { fios = 5, alcance = 34, cada = 0.3, poder = 1.2, largura = 1.4, puxa = 8, volta = 1.5 }, -- evolucao 3
		boss = 25, executa = 0.25,
	},
}
M.N = N
-- quem foi engolido vira qual forma
local FORMS = {
	normal = "espada", elite = "espada", thief = "espada", skeleton = "espada", fast = "adaga", tank = "martelo",
	archer = "flecha", bomber = "granada", swarm = "granada", shielder = "escudo", cleric = "orbe", necro = "orbe", bard = "orbe",
}
local FORM_NAME = { espada = "ESPADA", adaga = "ADAGA", martelo = "MARTELO", flecha = "FLECHA", granada = "BOMBA", escudo = "ESCUDO", orbe = "MAGIA" }

function M.install(E, H)
	local ctx
	local during, after, near, dmgOf = H.during, H.after, H.forEachNear, H.dmgOf
	local folder = workspace:FindFirstChild("SlimeLeva5Fx") or Instance.new("Folder")
	folder.Name = "SlimeLeva5Fx"
	folder:ClearAllChildren()
	folder.Parent = workspace
	local clock = 0
	local MINE = { carteiro = true, camaleao = true, marionetista = true }

	local function fx(...)
		ctx.fxEvent:FireAllClients("leva5", ...)
	end
	local function state(player, id)
		local p = player and ctx.P[player]
		if p and p.el and p.el.id == id then
			if not p.l5 or p.l5.id ~= id then
				p.l5 = { id = id, seq = 0, nextT = clock + 2, forms = {}, seen = {}, belly = {}, puppets = {}, pins = {}, kills = 0, cast = 0, tongueT = clock + 1 }
			end
			return p, p.l5
		end
	end
	local function sizeMul(player)
		return 1 + math.min(ctx.stat(player, "size"), 2) * 0.5
	end
	local function long(player)
		return 1 + math.min(ctx.stat(player, "duration"), 0.5)
	end
	local function set(player, name, value)
		if player:GetAttribute(name) ~= value then
			player:SetAttribute(name, value)
		end
	end
	local function piece(kind, position, owner, attrs)
		local a = Instance.new("Part")
		a.Name = kind
		a.Anchored, a.CanCollide, a.CanQuery, a.CanTouch, a.CastShadow, a.Transparency, a.Size = true, false, false, false, false, 1, Vector3.one
		a.Position = position
		a:SetAttribute("Tipo", kind)
		a:SetAttribute("Dono", owner.UserId)
		for k, v in attrs or {} do
			a:SetAttribute(k, v)
		end
		a.Parent = folder
		return a
	end
	local function drop(part)
		if part then
			part:Destroy()
		end
	end
	-- ponto em volta do jogador, sempre dentro da arena
	local function spot(root, angle, distance)
		local at = root.Position + Vector3.new(math.cos(angle), 0, math.sin(angle)) * distance
		local floor = workspace:FindFirstChild("Arena") and workspace.Arena:FindFirstChild("Floor")
		if floor then
			local c, x, z = floor.Position, floor.Size.X / 2 - 14, floor.Size.Z / 2 - 14
			at = Vector3.new(math.clamp(at.X, c.X - x, c.X + x), at.Y, math.clamp(at.Z, c.Z - z, c.Z + z))
		end
		return at
	end
	-- golpe que e o "tiro" do slime: vale tudo que vale pra tiro (condicionais, boss, marca, projetil extra, critico)
	local function strike(player, st, enemyPart, power)
		if clock >= (st.modsT or 0) then
			st.modsT = clock + 0.25
			st.mods = ctx.shotMods(player)
			st.base = ctx.CONFIG.ShotDamage * (1 + ctx.fullBonus(player)) * (1 + 0.3 * E.multi(player) + E.repeats(player))
		end
		local crit = math.random() < ctx.stat(player, "crit")
		E.strike(player, enemyPart, st.base * power * (crit and 2 + ctx.stat(player, "critDmg") or 1), st.mods, false, crit)
	end
	local function listNear(at, radius)
		local list = {}
		near(at, radius, function(enemyPart)
			table.insert(list, enemyPart)
		end)
		return list
	end
	-- inimigos encostados no trecho a-b
	local function along(a, b, width, fn)
		local d = (b - a) * FLAT
		local len = d.Magnitude
		local dir = len > 0.01 and d.Unit or Vector3.xAxis
		local list = {}
		for enemyPart in ctx.enemies do
			local rel = (enemyPart.Position - a) * FLAT
			local t = math.clamp(rel:Dot(dir), 0, len)
			if (rel - dir * t).Magnitude < width + enemyPart.Size.X / 2 then
				table.insert(list, enemyPart)
			end
		end
		for _, enemyPart in list do
			if ctx.enemies[enemyPart] then
				fn(enemyPart, ctx.enemies[enemyPart])
			end
		end
	end
	-- o mais forte por perto (sem boss, sem repetir)
	local function strongest(at, range, skip)
		local best, bestHp
		for enemyPart, enemy in ctx.enemies do
			if not enemy.kind.isBoss and not enemy.invul and not (skip and skip[enemyPart]) and ((enemyPart.Position - at) * FLAT).Magnitude < range then
				local hp = enemy.maxHealth or 0
				if not bestHp or hp > bestHp then
					best, bestHp = enemyPart, hp
				end
			end
		end
		return best
	end

	----------------------------------------------------------------
	-- CARTEIRO
	----------------------------------------------------------------
	local C = N.carteiro
	local function setSeq(player, p, st, n)
		n = math.clamp(n, 0, C.seq.max)
		local d = n - st.seq
		if d ~= 0 then
			p.buffs.dmg = (p.buffs.dmg or 0) + d * C.seq.dano
			p.buffs.speed = (p.buffs.speed or 0) + d * C.seq.vel
			st.seq = n
			ctx.refreshStats(player)
		end
	end
	local function carry(player, p, st, on)
		if (st.fast == true) ~= on then
			st.fast = on
			p.buffs.speed = (p.buffs.speed or 0) + (on and C.corre or -C.corre)
			ctx.refreshStats(player)
		end
		set(player, "Encomenda", on and (E.evo(player, "carteiro", 1) and "bomba" or "pacote") or nil)
	end
	local function mailOff(player, p, st)
		for _, key in { "box", "goal" } do
			drop(st[key])
			st[key] = nil
		end
		for _, r in st.route or {} do
			drop(r.part)
		end
		st.route, st.phase, st.target, st.bombAt = nil, nil, nil, nil
		carry(player, p, st, false)
	end
	local function reward(player, p, st, at, bonus)
		setSeq(player, p, st, st.seq + 1)
		st.total = (st.total or 0) + 1
		fx("entregue", player, at, st.seq)
		ctx.hitArea(at, C.premio.raio * sizeMul(player), dmgOf(player, C.premio.poder * (1 + (bonus or 0))), player, true)
		for _ = 1, 3 + math.floor(st.seq / 2) do
			E.dropXP(at + Vector3.new(math.random(-4, 4), 0, math.random(-4, 4)), C.premio.xp)
		end
		if E.divine(player, "carteiro") then -- Correio Real
			local _, hum = ctx.getAlive(player)
			if hum then
				hum.Health = math.min(hum.MaxHealth, hum.Health + hum.MaxHealth * 0.08)
			end
		end
	end
	local function fail(player, p, st)
		fx("atrasou", player)
		setSeq(player, p, st, math.floor(st.seq / 2))
	end
	local function throwBomb(player, p, st, root, goal)
		local B = C.bomba
		local k = math.min(1, (clock - st.bombAt) / B.cresce)
		mailOff(player, p, st)
		st.nextT = clock + B.volta
		fx("joga", root.Position, goal, 0.5, k)
		after(0.5, function()
			if ctx.P[player] ~= p then
				return
			end
			local radius = B.raio * (1 + k * 0.6) * sizeMul(player)
			fx("estouro", goal, radius)
			ctx.hitArea(goal, radius, dmgOf(player, B.poder + B.extra * k), player, true)
			if k >= 0.95 then
				setSeq(player, p, st, st.seq + 1)
			end
		end)
	end
	local function stepMail(player, p, st, root, hum, dt)
		local at = root.Position
		local evo = p.evo
		local label = "x" .. st.seq
		if evo == "carteiro1" then -- ENTREGA EXPLOSIVA: a encomenda e uma bomba que cresce na sua mao
			if st.phase ~= "bomba" then
				if st.phase then
					mailOff(player, p, st)
					st.nextT = clock + 1
				elseif clock >= st.nextT then
					st.phase, st.bombAt = "bomba", clock
					carry(player, p, st, true)
				end
			else
				local held = clock - st.bombAt
				set(player, "EncomendaForca", math.floor(math.min(1, held / C.bomba.cresce) * 20) / 20)
				label = math.floor(math.min(1, held / C.bomba.cresce) * 100) .. "%"
				if held >= C.bomba.estoura then -- segurou demais
					hum.Health = math.max(1, hum.Health - hum.MaxHealth * C.bomba.dor)
					throwBomb(player, p, st, root, at)
					setSeq(player, p, st, math.floor(st.seq / 2))
				end
			end
		elseif evo == "carteiro2" then -- ROTA RELAMPAGO: 4 caixas em volta; visitar todas fecha a rota
			local R = C.rota
			if st.phase ~= "rota" then
				if st.phase then
					mailOff(player, p, st)
					st.nextT = clock + 1
				elseif clock >= st.nextT then
					st.phase, st.route, st.last, st.first = "rota", {}, nil, nil
					local a0 = math.random() * 6.28
					for k = 1, 4 do
						local s = spot(root, a0 + k * math.pi / 2, R.raio)
						table.insert(st.route, { at = s, part = piece("caixa", s, player) })
					end
					st.deadline = clock + 25 * long(player)
				end
			else
				local left = 0
				for _, r in st.route do
					if not r.done then
						if ((r.at - at) * FLAT).Magnitude < C.pega then
							r.done = true
							r.part:SetAttribute("Aberta", true)
							if st.last then
								fx("rota", st.last, r.at)
								along(st.last, r.at, 3 * sizeMul(player), function(enemyPart)
									ctx.damageEnemy(enemyPart, dmgOf(player, R.linha), player, true)
								end)
							else
								st.first = r.at
							end
							st.last = r.at
						else
							left += 1
						end
					end
				end
				label = "x" .. st.seq .. "  " .. (4 - left) .. "/4"
				if left == 0 then
					local center = Vector3.zero
					for _, r in st.route do
						center += r.at / 4
					end
					fx("rota", st.last, st.first)
					reward(player, p, st, center, 0.5)
					ctx.hitArea(center, (R.raio + 2) * sizeMul(player), dmgOf(player, R.fecha), player, true)
					fx("estouro", center, R.raio + 2)
					mailOff(player, p, st)
					st.nextT = clock + R.volta
				elseif clock >= st.deadline then
					mailOff(player, p, st)
					fail(player, p, st)
					st.nextT = clock + R.volta
				end
			end
		elseif evo == "carteiro3" then -- ENCOMENDA SURPRESA: o endereco e um inimigo
			local A = C.alvo
			local function aim(target, chain)
				st.phase, st.target, st.chain, st.deadline = "alvo", target, chain, clock + (chain == 0 and 10 or A.prazo) * long(player)
				st.goal = st.goal or piece("alvo", target.Position, player)
			end
			if st.phase ~= "alvo" then
				if st.phase then
					mailOff(player, p, st)
					st.nextT = clock + 1
				elseif clock >= st.nextT then
					local target = strongest(at, A.alcance)
					if target then
						aim(target, 0)
						carry(player, p, st, true)
					end
				end
			else
				local target = st.target
				if not ctx.enemies[target] then -- morreu antes: passa pro mais perto
					target = ctx.nearest(st.goal.Position, A.pulo)
					if target then
						st.target = target
					end
				end
				if target then
					st.goal.Position = Vector3.new(target.Position.X, at.Y, target.Position.Z)
				end
				label = "x" .. st.seq .. (st.chain > 0 and "  CORRENTE " .. st.chain or "")
				if target and ((target.Position - at) * FLAT).Magnitude < target.Size.X / 2 + 3.4 then
					local here = target.Position
					st.chain += 1
					local mul = 1 + math.min(st.chain, A.max) * A.bonus
					fx("estouro", here, A.raio)
					p.grace = math.max(p.grace or 0, os.clock() + 0.6) -- (passar pelo endereco nao machuca)
					ctx.hitArea(here, A.raio * sizeMul(player), dmgOf(player, A.poder * mul), player, true)
					if st.chain % 3 == 0 then
						reward(player, p, st, here)
					end
					local nextOne = ctx.nearest(here, A.pulo, { [target] = true })
					if nextOne then
						fx("pula", here, nextOne.Position)
						aim(nextOne, st.chain)
					else
						mailOff(player, p, st)
						st.nextT = clock + A.volta
					end
				elseif clock >= st.deadline then
					if st.chain == 0 then
						fail(player, p, st)
					end
					mailOff(player, p, st)
					st.nextT = clock + A.volta
				end
			end
		else -- ENTREGA ESPECIAL: pega o pacote, acha a caixa e chega a tempo
			if not st.phase then
				if clock >= st.nextT then
					st.phase = "busca"
					st.box = piece("pacote", spot(root, math.random() * 6.28, C.perto), player)
					fx("chegou", player)
				end
			elseif st.phase == "busca" then
				if ((st.box.Position - at) * FLAT).Magnitude > 60 then -- ficou pra tras: aparece de novo perto
					st.box.Position = spot(root, math.random() * 6.28, C.perto)
				end
				if ((st.box.Position - at) * FLAT).Magnitude < C.pega then
					drop(st.box)
					st.box = nil
					st.phase, st.total0 = "leva", C.prazo * long(player)
					st.deadline = clock + st.total0
					st.goal = piece("caixa", spot(root, math.random() * 6.28, C.longe), player, { Destino = true })
					carry(player, p, st, true)
					fx("pegou", player)
				end
			else
				label = "x" .. st.seq .. "  " .. math.max(0, math.ceil(st.deadline - clock)) .. "s"
				if ((st.goal.Position - at) * FLAT).Magnitude < C.pega + 0.8 then
					local here = st.goal.Position
					mailOff(player, p, st)
					reward(player, p, st, here)
					st.nextT = clock + C.cada
				elseif clock >= st.deadline then
					mailOff(player, p, st)
					fail(player, p, st)
					st.nextT = clock + C.cada
				end
			end
		end
		if st.fast and clock >= (st.runT or 0) then -- correndo com a encomenda: atropela
			st.runT = clock + 0.3
			ctx.hitArea(at, 4.2 * sizeMul(player), dmgOf(player, C.atropela), player, true)
		end
		set(player, "NovoNome", st.phase == "bomba" and "BOMBA" or "ENTREGAS")
		set(player, "NovoValor", label)
	end
	local function airMail(player, p, ult, root)
		local n = 0
		during(ult.seconds, ult.seconds / ult.count, function()
			local now = ctx.getAlive(player)
			if not now or ctx.P[player] ~= p then
				return false
			end
			n += 1
			local list = listNear(now.Position, 44)
			local goal = #list > 0 and list[math.random(#list)].Position or now.Position + Vector3.new(math.random(-20, 20), 0, math.random(-20, 20))
			if n % 4 == 1 then
				goal = E.bestCluster(now.Position, 44) or goal
			end
			goal = Vector3.new(goal.X, now.Position.Y, goal.Z)
			fx("aviao", now.Position, goal, 0.6, ult.radius)
			after(0.6, function()
				if ctx.P[player] == p then
					ctx.hitArea(goal, ult.radius, dmgOf(player, ult.power), player, true)
				end
			end)
		end)
	end

	----------------------------------------------------------------
	-- CAMALEAO
	----------------------------------------------------------------
	local K = N.camaleao
	local function formCap(player)
		return E.divine(player, "camaleao") and 3 or 2
	end
	local function showForm(player, st)
		local f = st.forms[1]
		set(player, "Forma", not (E.evo(player, "camaleao", 3)) and f and f.art or nil)
		local names = {}
		for _, form in st.forms do
			table.insert(names, FORM_NAME[form.kind])
		end
		if E.evo(player, "camaleao", 3) then
			set(player, "NovoNome", "BARRIGA")
			set(player, "NovoValor", #st.belly .. "/" .. (K.barriga.max + (E.divine(player, "camaleao") and 2 or 0)))
		else
			set(player, "NovoNome", "FORMA")
			set(player, "NovoValor", #names > 0 and table.concat(names, E.evo(player, "camaleao", 1) and " + " or " / ") or "NENHUMA")
		end
	end
	local function gain(player, st, kind, art)
		st.seen[kind] = true
		for i, form in st.forms do
			if form.kind == kind then
				form.art = art
				table.insert(st.forms, 1, table.remove(st.forms, i))
				return
			end
		end
		table.insert(st.forms, 1, { kind = kind, art = art })
		while #st.forms > formCap(player) do
			table.remove(st.forms) -- a mais antiga vai embora
		end
	end
	local function kindOf(enemy)
		return FORMS[(tostring(enemy.kindName or "normal")):gsub("^[di]_", "")] or "espada"
	end
	-- acha a presa: de preferencia uma forma que voce ainda nao tem
	local function prey(player, st, at, range)
		local best, score
		local have = {}
		for _, f in st.forms do
			have[f.kind] = true
		end
		for enemyPart, enemy in ctx.enemies do
			if not enemy.kind.isBoss and not enemy.invul then
				local d = ((enemyPart.Position - at) * FLAT).Magnitude
				if d < range then
					local s = d + (have[kindOf(enemy)] and 40 or 0)
					if not score or s < score then
						best, score = enemyPart, s
					end
				end
			end
		end
		return best
	end
	local function tongue(player, st, root, target)
		local enemy = ctx.enemies[target]
		local belly = E.evo(player, "camaleao", 3)
		local kind, art = kindOf(enemy), target:GetAttribute("Art")
		local to = target.Position
		st.tongueT = clock + (belly and K.barriga.lingua or K.lingua) / (1 + math.max(0, ctx.stat(player, "rate")) * 0.3)
		fx("lingua", player, to, art)
		along(root.Position, to, 1.6 * sizeMul(player), function(enemyPart)
			if enemyPart ~= target then
				strike(player, st, enemyPart, K.engole)
			end
		end)
		if ctx.enemies[target] then
			ctx.damageEnemy(target, enemy.health * 3 + 10, player, true) -- engolido
		end
		if belly then
			local max = K.barriga.max + (E.divine(player, "camaleao") and 2 or 0)
			if #st.belly < max then
				table.insert(st.belly, { art = art, kind = kind })
			end
		else
			local new = not (st.forms[1] and st.forms[1].kind == kind)
			gain(player, st, kind, art)
			if new then
				fx("virou", player, FORM_NAME[kind])
			end
		end
		showForm(player, st)
	end
	-- ataque de cada forma. d = info do tiro (dano ja com bonus), mul = forca
	local function attack(player, st, root, kind, direction, info, n, mul, target)
		local at = root.Position
		local damage = info.damage * (info.mods.dmgMul or 1) * mul * (info.critNow and info.critMul or 1)
		local big = sizeMul(player)
		local melee = damage * (1 + 0.3 * (n - 1))
		local function hitCone(range, open, power, push)
			for _, enemyPart in listNear(at, range * big) do
				local d = (enemyPart.Position - at) * FLAT
				if d.Magnitude < enemyPart.Size.X / 2 + 2 or d.Unit:Dot(direction) > open then
					E.strike(player, enemyPart, melee * power, info.mods, false, info.critNow)
					local enemy = ctx.enemies[enemyPart]
					if push and enemy and not enemy.kind.isBoss and d.Magnitude > 0.1 then
						enemyPart.Position += d.Unit * push
					end
				end
			end
		end
		local function shots(count, spread, power, id, change)
			for i = 1, count do
				local mods = table.clone(info.mods)
				change(mods)
				local a = (i - (count + 1) / 2) * spread
				local dir = CFrame.Angles(0, a, 0):VectorToWorldSpace(direction)
				local shotPart, shot = ctx.spawnShot(player, at + dir * 2.5, dir, info.damage * mul * power * (info.critNow and info.critMul or 1), mods, info.critNow)
				if shot then
					shotPart:SetAttribute("Shot", id)
				end
			end
		end
		if kind == "espada" then
			fx("golpe", player, "corte", at, direction, 10 * big)
			hitCone(10, -0.1, 1.1)
		elseif kind == "escudo" then
			fx("golpe", player, "escudo", at, direction, 8 * big)
			hitCone(8, 0.1, 0.95, 6)
		elseif kind == "martelo" then
			local spotAt = at + direction * 6
			fx("golpe", player, "martelo", spotAt, direction, 8 * big)
			after(0.16, function()
				for _, enemyPart in listNear(spotAt, 8 * big) do
					local enemy = ctx.enemies[enemyPart]
					if enemy then
						if not enemy.kind.isBoss then
							enemy.frozenUntil = math.max(enemy.frozenUntil or 0, os.clock() + 0.5)
						end
						E.strike(player, enemyPart, melee * 1.5, info.mods, false, info.critNow)
					end
				end
			end)
		elseif kind == "granada" then
			local goal = target and target.Position or at + direction * 14
			goal = Vector3.new(goal.X, at.Y, goal.Z)
			for i = 1, math.min(n, 5) do
				local spread = i == 1 and Vector3.zero or Vector3.new(math.random(-6, 6), 0, math.random(-6, 6))
				fx("granada", at, goal + spread, 0.42, 7 * big)
				after(0.42, function()
					ctx.hitArea(goal + spread, 7 * big, damage * (i == 1 and 1.15 or 0.6), player, false)
				end)
			end
		elseif kind == "adaga" then
			shots(2 + n, 0.16, 0.5, "camaadaga", function(m)
				m.pierce, m.speed, m.fx = (m.pierce or 1) + 1, m.speed * 1.25, nil
			end)
		elseif kind == "flecha" then
			shots(n, 0.12, 1, "camaflecha", function(m)
				m.pierce, m.speed, m.life, m.fx = 99, m.speed * 1.6, 1.4, nil
			end)
		elseif kind == "orbe" then
			shots(1 + n, 0.5, 0.65, "camaorbe", function(m)
				m.homing, m.life, m.fx = math.max(m.homing or 0, 3.5), 2, nil
			end)
			local _, hum = ctx.getAlive(player)
			if hum then
				hum.Health = math.min(hum.MaxHealth, hum.Health + hum.MaxHealth * 0.004)
			end
		else -- sem forma: chicotada de lingua
			local goal = at + direction * 15 * big
			fx("lingua", player, goal)
			along(at, goal, 1.8 * big, function(enemyPart)
				E.strike(player, enemyPart, melee * 1.05, info.mods, false, info.critNow)
			end)
		end
	end
	local function fireCama(owner, p, st, direction, n, info)
		local root = ctx.getAlive(owner)
		if not root then
			return
		end
		info.critNow = math.random() < info.crit
		if E.evo(owner, "camaleao", 2) and st.hidden then
			return -- Camuflagem: escondido nao ataca, carrega
		end
		local belly = E.evo(owner, "camaleao", 3)
		if clock >= st.tongueT and not (belly and #st.belly >= K.barriga.max + (E.divine(owner, "camaleao") and 2 or 0)) then
			local target = prey(owner, st, root.Position, K.alcance)
			if target then
				tongue(owner, st, root, target)
			end
		end
		local target = ctx.nearest(root.Position, 40)
		if belly or #st.forms == 0 then
			attack(owner, st, root, "nada", direction, info, n, 1, target)
		elseif E.evo(owner, "camaleao", 1) then -- Quimera: todas as formas juntas
			for _, form in st.forms do
				attack(owner, st, root, form.kind, direction, info, n, K.quimera, target)
			end
		else
			attack(owner, st, root, st.forms[1].kind, direction, info, n, 1, target)
		end
	end
	local function stepCama(player, p, st, root, dt)
		showForm(player, st)
		if not E.evo(player, "camaleao", 2) then
			return
		end
		local V = K.camufla
		local moving = root.AssemblyLinearVelocity.Magnitude > 2
		if not moving then
			st.still = (st.still or 0) + dt
			if st.still >= V.parado then
				if not st.hidden then
					st.hidden = clock
					set(player, "Camuflado", true)
				end
				near(root.Position, 60, function(_, enemy) -- ninguem acha voce
					if not enemy.kind.isBoss then
						enemy.blindUntil = math.max(enemy.blindUntil or 0, os.clock() + 0.35)
					end
				end)
				local k = math.min(1, (clock - st.hidden) / V.cresce)
				set(player, "NovoNome", "EMBOSCADA")
				set(player, "NovoValor", math.floor(k * 100) .. "%")
			end
		else
			if st.hidden then -- saiu do esconderijo: bote
				local k = math.min(1, (clock - st.hidden) / V.cresce)
				st.hidden = nil
				set(player, "Camuflado", nil)
				local radius = V.raio * sizeMul(player)
				fx("bote", player, root.Position, radius)
				for _, enemyPart in listNear(root.Position, radius) do
					strike(player, st, enemyPart, V.poder * (1 + (V.max - 1) * k))
				end
			end
			st.still = 0
		end
	end
	local function spit(player, p, st, root)
		local B = K.barriga
		local n = #st.belly
		local list = listNear(root.Position, 40)
		for i, eaten in st.belly do
			local goal = i == 1 and E.bestCluster(root.Position, 40) or (#list > 0 and list[math.random(#list)].Position) or root.Position + Vector3.new(math.cos(i), 0, math.sin(i)) * 14
			goal = Vector3.new(goal.X, root.Position.Y, goal.Z)
			after(0.07 * (i - 1), function()
				if ctx.P[player] ~= p then
					return
				end
				fx("cospe", player, goal, eaten.art, 0.35, B.raio)
				after(0.35, function()
					if ctx.P[player] == p then
						local heavy = eaten.kind == "martelo" and 1.6 or eaten.kind == "granada" and 1.4 or 1
						ctx.hitArea(goal, B.raio * sizeMul(player) * (heavy > 1 and 1.25 or 1), dmgOf(player, B.poder * heavy * (1 + B.combo * n)) * (1 + 0.3 * E.multi(player)), player, true)
					end
				end)
			end)
		end
		table.clear(st.belly)
		showForm(player, st)
	end
	local function mimic(player, p, st, ult, root)
		local list = {}
		for kind in st.seen do
			table.insert(list, kind)
		end
		for _, kind in { "espada", "flecha", "orbe" } do -- (no minimo 3)
			if #list < 3 and not st.seen[kind] then
				table.insert(list, kind)
			end
		end
		near(root.Position, 48, function(_, enemy)
			if not enemy.kind.isBoss then
				enemy.blindUntil = math.max(enemy.blindUntil or 0, os.clock() + K.cego)
			end
		end)
		set(player, "Mimetismo", workspace:GetServerTimeNow() + ult.seconds)
		local i = 0
		during(ult.seconds, 0.6 / #list, function()
			local here = ctx.getAlive(player)
			if not here or ctx.P[player] ~= p or not (p.el and p.el.id == "camaleao") then
				return false
			end
			i = i % #list + 1
			local target = ctx.nearest(here.Position, 42)
			local d = target and (target.Position - here.Position) * FLAT or Vector3.xAxis
			local info = { damage = dmgOf(player, ult.power), mods = ctx.shotMods(player), critMul = 2 + ctx.stat(player, "critDmg"), critNow = math.random() < ctx.stat(player, "crit") }
			info.mods.dmgMul = 1
			attack(player, st, here, list[i], d.Magnitude > 0.1 and d.Unit or Vector3.xAxis, info, 1 + math.min(E.multi(player), 6), 1, target)
		end)
	end

	----------------------------------------------------------------
	-- MARIONETISTA
	----------------------------------------------------------------
	local T = N.marionetista
	local function puppetCap(player, st)
		if E.evo(player, "marionetista", 3) then
			return 0
		end
		local n = 1 + (E.divine(player, "marionetista") and 1 or 0)
		for _, need in T.abates do
			n += st.kills >= need and 1 or 0
		end
		return n
	end
	local function newPuppet(player, st, at, size, art, seconds)
		local doll = E.evo(player, "marionetista", 2) and not seconds
		table.insert(st.puppets, {
			part = piece("marionete", at, player, { Art = art, Tam = size, Duble = doll or nil, Chefe = seconds and true or nil }),
			size = size, left = math.floor(T.golpes * long(player)), untilT = seconds and clock + seconds or nil, nextHit = clock + 0.4, phase = math.random() * 6.28, vel = 0,
		})
		fx("prende", player, at)
	end
	local function cast(player, p, st)
		if st.cast < T.elencoMax then
			st.cast += 1
			p.buffs.dmg = (p.buffs.dmg or 0) + T.elenco
			ctx.refreshStats(player)
		end
	end
	local function breakPuppet(player, p, st, i, quiet)
		local m = table.remove(st.puppets, i)
		local at = m.part.Position
		m.part:Destroy()
		if quiet then
			return
		end
		local radius = (T.quebra.raio + (m.untilT and 6 or 0)) * sizeMul(player)
		fx("quebra", at, radius)
		ctx.hitArea(at, radius, dmgOf(player, T.quebra.poder * (m.untilT and 2 or 1)), player, true)
		cast(player, p, st)
		st.stringT = clock + T.volta
	end
	local function aimOf(player, p, st, root, dt)
		if player:GetAttribute("MiraUlt") == nil then
			player:SetAttribute("MiraUlt", true)
			st.aiming = true
		end
		-- mouse parado ha 4s (controle, AFK): a marionete luta sozinha
		if p.aim and st.lastAim and (p.aim - st.lastAim - root.Position + st.aimRoot).Magnitude < 0.5 then
			st.stillAim = (st.stillAim or 0) + dt
		else
			st.stillAim = 0
		end
		st.lastAim, st.aimRoot = p.aim, root.Position
		return p.aim and os.clock() - (p.aimAt or 0) < 0.7 and st.stillAim < 4 and p.aim or nil
	end
	local function stepPuppets(player, p, st, root, dt)
		local at = root.Position
		if st.act then
			return -- no meio do Grande Espetaculo
		end
		local cap = puppetCap(player, st)
		local mine = 0
		for _, m in st.puppets do
			mine += m.untilT and 0 or 1
		end
		if mine < cap and clock >= (st.stringT or 0) then
			local target = strongest(at, T.alcance)
			if target then
				local size, art, pos = target.Size.X, target:GetAttribute("Art"), target.Position
				ctx.enemies[target] = nil -- sai da horda e vira sua
				target:Destroy()
				newPuppet(player, st, Vector3.new(pos.X, at.Y, pos.Z), size, art)
				st.stringT = clock + 0.5
			end
		end
		local whip = E.evo(player, "marionetista", 1)
		local doll = E.evo(player, "marionetista", 2)
		local aim = aimOf(player, p, st, root, dt)
		local total = #st.puppets
		for i = total, 1, -1 do
			local m = st.puppets[i]
			local here = m.part.Position
			local side = Vector3.new(math.cos(m.phase + i * 6.28 / total), 0, math.sin(m.phase + i * 6.28 / total)) * (total > 1 and 2.6 + m.size * 0.4 or 0)
			local goal
			if aim then
				goal = aim + side
			elseif whip then -- chicote: gira em volta de voce
				local a = clock * 5 + i * 6.28 / total
				goal = at + Vector3.new(math.cos(a), 0, math.sin(a)) * T.mestre.giro
			else
				if not (m.target and ctx.enemies[m.target]) or clock >= (m.thinkT or 0) then
					m.thinkT = clock + 1
					m.target = i == 1 and ctx.nearest(at, T.corda) or ctx.nearest(here, 24)
				end
				goal = m.target and m.target.Position or at + side + Vector3.new(5, 0, 0)
			end
			local off = (goal - at) * FLAT
			local range = T.corda * (1 + math.min(ctx.stat(player, "range"), 1.5) * 0.4)
			if off.Magnitude > range then
				goal = at + off.Unit * range
			end
			local d = (goal - here) * FLAT
			local speed = (whip and T.mestre.vel or T.vel) * (1 + math.min(ctx.stat(player, "shotSpeed"), 1.5) * 0.4)
			local move = math.min(d.Magnitude, speed * dt)
			if d.Magnitude > 0.05 then
				m.part.Position = Vector3.new(here.X, at.Y, here.Z) + d.Unit * move
			end
			m.vel += (move / math.max(dt, 0.001) - m.vel) * math.min(1, dt * 10)
			if m.untilT and clock >= m.untilT then
				breakPuppet(player, p, st, i)
			elseif clock >= m.nextHit then
				local list = listNear(m.part.Position, (T.raio + m.size * 0.5) * sizeMul(player))
				if #list > 0 then
					m.nextHit = clock + T.cada / E.allyRate(player)
					local mul = T.poder * (1 + math.clamp(m.size - 3, 0, 8) * 0.14)
					if whip then
						mul *= math.clamp(m.vel / 24, 0.6, T.mestre.max)
					end
					m.part:SetAttribute("Golpe", workspace:GetServerTimeNow())
					for _, enemyPart in list do
						strike(player, st, enemyPart, mul)
					end
					m.left -= 1
					if m.left <= 0 and not m.untilT then
						breakPuppet(player, p, st, i)
					end
				else
					m.nextHit = clock + 0.08
				end
			end
			if doll and m.part.Parent and clock >= (m.lureT or 0) then -- DUBLE: a horda corre atras dela
				m.lureT = clock + 0.5
				near(m.part.Position, T.duble.raio, function(enemyPart, enemy)
					if not enemy.kind.isBoss and not (enemy.lure and enemy.lure.Parent) and math.random() < T.duble.isca then
						enemy.lure = m.part
					end
				end)
			end
		end
	end
	-- EVOLUCAO 3: FIOS CORTANTES
	local function stepPins(player, st, root)
		local F = T.corda5
		local at = root.Position
		local skip, n = {}, 0
		for i = #st.pins, 1, -1 do
			local pin = st.pins[i]
			local far = ctx.enemies[pin.target] and ((pin.target.Position - at) * FLAT).Magnitude > F.alcance * 1.35
			if not ctx.enemies[pin.target] or far then
				drop(pin.part)
				table.remove(st.pins, i)
			else
				n += 1
				skip[pin.target] = true
				pin.part.Position = pin.target.Position
			end
		end
		local max = F.fios + math.min(E.multi(player), 4)
		while n < max and clock >= (st.pinT or 0) do
			local target = ctx.nearest(at, F.alcance, skip)
			if not target then
				break
			end
			skip[target] = true
			n += 1
			table.insert(st.pins, { target = target, part = piece("agulha", target.Position, player) })
		end
		if clock >= (st.cutT or 0) then
			st.cutT = clock + F.cada / E.allyRate(player)
			for _, pin in table.clone(st.pins) do
				if ctx.enemies[pin.target] then
					local enemy = ctx.enemies[pin.target]
					enemy.slow, enemy.slowUntil = math.max(os.clock() < enemy.slowUntil and enemy.slow or 0, 0.4), os.clock() + 0.6
					along(at, pin.target.Position, F.largura * sizeMul(player), function(enemyPart)
						strike(player, st, enemyPart, F.poder)
					end)
				end
			end
		end
		set(player, "NovoNome", "FIOS")
		set(player, "NovoValor", n .. "/" .. max)
	end
	local function yank(player, p, st, root)
		local F = T.corda5
		if #st.pins == 0 then
			return
		end
		local at = root.Position
		fx("puxao", player, at)
		for _, pin in st.pins do
			local enemy = ctx.enemies[pin.target]
			if enemy and not enemy.kind.isBoss then
				local a = math.random() * 6.28
				enemy.pulledUntil = os.clock() + 0.6
				pin.target.Position = Vector3.new(at.X + math.cos(a) * 4, pin.target.Position.Y, at.Z + math.sin(a) * 4)
			end
			drop(pin.part)
		end
		local n = #st.pins
		table.clear(st.pins)
		st.pinT = clock + F.volta
		p.grace = math.max(p.grace or 0, os.clock() + 0.7)
		after(0.12, function()
			if ctx.P[player] == p then
				ctx.hitArea(at, 9 * sizeMul(player), dmgOf(player, F.puxa * (0.5 + n * 0.15)), player, true)
			end
		end)
	end
	-- ULT: GRANDE ESPETACULO
	local function show(player, p, st, ult, root)
		st.act = true
		local at = root.Position
		fx("palco", player, ult.seconds)
		during(ult.seconds, 0.45, function()
			local here = ctx.getAlive(player)
			if not here or ctx.P[player] ~= p then
				return false
			end
			at = here.Position
			local list = listNear(at, ult.radius)
			local now = os.clock()
			for i = 1, #list, 2 do -- em pares: um bate no outro
				local a, b = list[i], list[i + 1]
				local ea, eb = ctx.enemies[a], b and ctx.enemies[b]
				if ea and not ea.kind.isBoss then
					ea.blindUntil = math.max(ea.blindUntil or 0, now + 0.8)
				end
				if eb and not eb.kind.isBoss then
					eb.blindUntil = math.max(eb.blindUntil or 0, now + 0.8)
				end
				if ea and eb then
					local d = (b.Position - a.Position) * FLAT
					if d.Magnitude > 5 then
						local step = d.Unit * math.min(4, d.Magnitude / 2 - 2)
						if not ea.kind.isBoss then
							a.Position += step
						end
						if not eb.kind.isBoss then
							b.Position -= step
						end
					end
				end
				local base = dmgOf(player, ult.power * 0.13)
				local hitA = eb and (eb.kind.damage or 5) * (eb.dmgMul or 1) * 0.6 or 0
				local hitB = ea and (ea.kind.damage or 5) * (ea.dmgMul or 1) * 0.6 or 0
				if ea then
					ctx.damageEnemy(a, base + math.min(hitA, base * 3), player, true)
				end
				if eb and ctx.enemies[b] then
					ctx.damageEnemy(b, base + math.min(hitB, base * 3), player, true)
				end
			end
		end)
		after(ult.seconds, function()
			st.act = nil
			if ctx.P[player] ~= p then
				return
			end
			fx("fim", player, at, ult.radius)
			for _, enemyPart in listNear(at, ult.radius) do -- corta os fios: todo mundo cai
				local enemy = ctx.enemies[enemyPart]
				if enemy then
					local damage = dmgOf(player, ult.power)
					if not enemy.kind.isBoss and enemy.health - damage <= enemy.maxHealth * T.executa then
						damage = enemy.health + 1
					end
					ctx.damageEnemy(enemyPart, damage, player, true)
				end
			end
		end)
	end

	----------------------------------------------------------------
	-- GANCHOS
	----------------------------------------------------------------
	local ATTRS = { "Encomenda", "EncomendaForca", "Forma", "Camuflado", "Mimetismo", "NovoNome", "NovoValor" }
	local function clean(player, p)
		local st = p and p.l5
		if not st then
			return
		end
		if st.id == "carteiro" then
			mailOff(player, p, st)
			setSeq(player, p, st, 0)
		elseif st.id == "marionetista" then
			for _, m in st.puppets do
				drop(m.part)
			end
			for _, pin in st.pins do
				drop(pin.part)
			end
			p.buffs.dmg = (p.buffs.dmg or 0) - st.cast * T.elenco
			if st.aiming then
				player:SetAttribute("MiraUlt", nil)
			end
		end
		for _, name in ATTRS do
			set(player, name, nil)
		end
		p.l5 = nil
	end
	local old = {}
	for _, name in { "init", "apply", "fire", "onDeath", "onDash", "onEvo", "onHurt", "hurtMul", "castUlt", "step", "clear" } do
		old[name] = E[name]
	end
	function E.init(c)
		ctx = c
		return old.init(c)
	end
	function E.apply(player, slime, scale)
		clean(player, ctx.P[player])
		return old.apply(player, slime, scale)
	end
	function E.onEvo(player, id)
		local p = ctx.P[player]
		local st = p and p.l5
		if st then
			if id:sub(1, 8) == "carteiro" then
				mailOff(player, p, st)
				st.nextT = clock + 1
			elseif id == "marionetista3" then
				for i = #st.puppets, 1, -1 do
					breakPuppet(player, p, st, i, true)
				end
			elseif id == "marionetista2" then
				for _, m in st.puppets do
					m.part:SetAttribute("Duble", true)
				end
			end
		end
		return old.onEvo(player, id)
	end
	function E.fire(owner, front, direction, n, fire, rotate, info)
		local p, st = state(owner, "camaleao")
		if st then
			fireCama(owner, p, st, direction, n, info)
			return true
		end
		if state(owner, "marionetista") then
			return true -- quem luta e a marionete
		end
		return old.fire(owner, front, direction, n, fire, rotate, info)
	end
	function E.onDeath(shooter, enemyPart, position, xpValue, crit)
		local p, st = state(shooter, "marionetista")
		if st then
			local before = puppetCap(shooter, st)
			st.kills += 1
			if puppetCap(shooter, st) > before then
				fx("elenco", shooter)
			end
			local art = enemyPart:GetAttribute("Art")
			if art and art:sub(1, 5) == "boss_" and E.divine(shooter, "marionetista") and not E.evo(shooter, "marionetista", 3) then -- CASA CHEIA: o boss vira marionete
				local size = enemyPart.Size.X * 0.62
				task.defer(function()
					if ctx.P[shooter] == p and p.l5 == st then
						newPuppet(shooter, st, Vector3.new(position.X, position.Y, position.Z), size, art, T.boss)
					end
				end)
			end
		end
		return old.onDeath(shooter, enemyPart, position, xpValue, crit)
	end
	function E.onDash(player)
		local root = ctx.getAlive(player)
		local p, st = state(player, "carteiro")
		if root and st and st.phase == "bomba" then
			local aim = p.aim and os.clock() - (p.aimAt or 0) < 1.5 and p.aim
			local goal = aim or E.bestCluster(root.Position, 40) or root.Position + Vector3.new(12, 0, 0)
			local d = (goal - root.Position) * FLAT
			if d.Magnitude > 40 then
				goal = root.Position + d.Unit * 40
			end
			throwBomb(player, p, st, root, Vector3.new(goal.X, root.Position.Y, goal.Z))
		end
		p, st = state(player, "camaleao")
		if root and st then
			if E.evo(player, "camaleao", 3) then
				if #st.belly > 0 then
					spit(player, p, st, root)
				end
			elseif E.evo(player, "camaleao", 1) then -- Quimera: o dash ja engole quem estiver perto
				local target = prey(player, st, root.Position, 22)
				if target then
					tongue(player, st, root, target)
				end
			elseif #st.forms > 1 then
				table.insert(st.forms, table.remove(st.forms, 1))
				showForm(player, st)
				fx("virou", player, FORM_NAME[st.forms[1].kind])
			end
		end
		p, st = state(player, "marionetista")
		if root and st then
			if E.evo(player, "marionetista", 3) then
				yank(player, p, st, root)
			elseif E.evo(player, "marionetista", 2) and st.puppets[1] then -- DUBLE: troca de lugar e explode onde voce estava
				local m = st.puppets[1]
				local here, there = root.Position, m.part.Position
				root.CFrame = CFrame.new(Vector3.new(there.X, here.Y, there.Z)) * root.CFrame.Rotation
				m.part.Position = here
				p.grace = math.max(p.grace or 0, os.clock() + 0.7)
				fx("troca", player, here, there)
				ctx.hitArea(here, T.duble.estouro * sizeMul(player), dmgOf(player, T.duble.poder), player, true)
			end
		end
		return old.onDash(player)
	end
	function E.onHurt(player, p, humanoid, amount, now, attackerPart)
		local _, st = state(player, "marionetista")
		if st and E.evo(player, "marionetista", 2) and st.puppets[1] and not (attackerPart and ctx.enemies[attackerPart] and ctx.enemies[attackerPart].kind.isBoss) then
			local m = st.puppets[1]
			m.left -= T.duble.custo -- o duble apanha no seu lugar
			fx("duble", player, m.part.Position)
			if m.left <= 0 then
				breakPuppet(player, p, st, 1)
			end
			return true
		end
		return old.onHurt(player, p, humanoid, amount, now, attackerPart)
	end
	function E.hurtMul(player, p, now, amount, attackerPart)
		local mul = old.hurtMul(player, p, now, amount, attackerPart)
		local _, st = state(player, "camaleao")
		if st then
			local quimera = E.evo(player, "camaleao", 1)
			for i, form in st.forms do
				if form.kind == "escudo" and (i == 1 or quimera) then
					mul *= 0.7
				elseif form.kind == "martelo" and (i == 1 or quimera) then
					mul *= 0.85
				end
			end
		end
		return mul
	end
	function E.castUlt(player, p, slime)
		if not MINE[slime.id] then
			return old.castUlt(player, p, slime)
		end
		local root = ctx.getAlive(player)
		local _, st = state(player, slime.id)
		if root and st then
			ctx.fxEvent:FireAllClients("ult", slime.ult.name, slime.color, false, player)
			local ult = E.sizedUlt(player, slime.ult)
			if slime.id == "carteiro" then
				airMail(player, p, ult, root)
			elseif slime.id == "camaleao" then
				mimic(player, p, st, ult, root)
			else
				show(player, p, st, ult, root)
			end
		end
		return true
	end

	local tick = 0
	function E.step(dt, now)
		clock += dt
		tick += dt
		local slow = tick >= 0.1
		for _, player in Players:GetPlayers() do
			local p = ctx.P[player]
			if p and p.el and MINE[p.el.id] and ctx.playing(player) then
				local root, hum = ctx.getAlive(player)
				local _, st = state(player, p.el.id)
				if root and st then
					if st.id == "marionetista" then
						if E.evo(player, "marionetista", 3) then
							if slow then
								stepPins(player, st, root)
							end
						else
							stepPuppets(player, p, st, root, dt)
							if slow then
								set(player, "NovoNome", "MARIONETES")
								set(player, "NovoValor", #st.puppets .. "/" .. puppetCap(player, st) .. (st.cast > 0 and "  ELENCO " .. st.cast or ""))
							end
						end
					elseif slow then
						if st.id == "carteiro" then
							stepMail(player, p, st, root, hum, tick)
						else
							stepCama(player, p, st, root, tick)
						end
					end
				end
			end
		end
		if slow then
			tick = 0
		end
		return old.step(dt, now)
	end
	function E.clear()
		for _, player in Players:GetPlayers() do
			clean(player, ctx.P[player])
		end
		folder:ClearAllChildren()
		return old.clear()
	end
end

return M
