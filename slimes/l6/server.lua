--[[
	SLIME SURVIVORS - ATLAS (divino): carrega o mundo nas costas, joga, o mundo rola esmagando e cresce
	Tipo: ModuleScript (nome: SlimeAtlas) | Onde: ServerScriptService
	Numeros do tiro/ult no SlimeTypes; o resto na tabela N. Desenho: Slimeatlas (cliente).
	Avisos: SlimeFx("atlas", oque, ...). Pecas no mundo: workspace.SlimeAtlasFx
	massa: 0 a 1 = quanto o mundo ja cresceu (evolucao 2 vai ate 2). fase: carrega, rola, parado, volta, poco, monta, orbita
]]
local Players = game:GetService("Players")
local M = {}
local FLAT = Vector3.new(1, 0, 1)
local N = {
	cresce = { morte = 0.012, golpe = 0.003, tempo = 0.006 },
	tam = { 4.5, 6.5 },                                    -- diametro: base + isso * massa
	carrega = { lento = 0.16, casca = 0.35, passo = 0.55, raio = 5.5, poder = 1.5 },
	leve = { vel = 0.3, rate = 0.35 },
	rola = { vel = 62, freia = 34, cada = 0.4, poder = 3.2, extra = 6.5 },
	cheio = { raio = 20, poder = 20, sobra = 0.35 },       -- mundo em 100%: a queda explode
	parado = { dura = 6, raio = 15, puxa = 7, cada = 0.5, poder = 1.4, pega = 3.2 },
	volta = { vel = 85, raio = 9, poder = 4 },
	sistema = { base = 3, max = 8, cada = 40, raio = 7, passo = 3.1, poder = 2, toque = 0.45, abre = 1.6, longe = 1.9 }, -- evolucao 1
	monta = { max = 2, sobe = 2.2, vel = 0.45, casca = 0.55, poder = 2.4, extra = 4, toque = 0.38, pulo = 11, pancada = 9 }, -- evolucao 2
	poco = { dura = 8, raio = 25, gira = 26, puxa = 9, cada = 0.4, poder = 1.1, fim = 8, porAlma = 0.9, max = 30 }, -- evolucao 3
}
M.N = N
-- onde fica cada mundo do Sistema Solar (servidor e cliente usam a mesma conta)
function M.orbit(i, t, open)
	local S = N.sistema
	local radius = (S.raio + ((i - 1) % 4) * S.passo) * open
	local a = t * (3.4 - ((i - 1) % 4) * 0.55) + i * 2.4
	return Vector3.new(math.cos(a), 0, math.sin(a)) * radius
end

function M.install(E, H)
	local ctx
	local during, after, near, dmgOf = H.during, H.after, H.forEachNear, H.dmgOf
	local folder = workspace:FindFirstChild("SlimeAtlasFx") or Instance.new("Folder")
	folder.Name = "SlimeAtlasFx"
	folder:ClearAllChildren()
	folder.Parent = workspace
	local clock = 0

	local function fx(...)
		ctx.fxEvent:FireAllClients("atlas", ...)
	end
	local function set(object, name, value)
		if object:GetAttribute(name) ~= value then
			object:SetAttribute(name, value)
		end
	end
	local function sizeMul(player)
		return 1 + math.min(ctx.stat(player, "size"), 2) * 0.5
	end
	local function long(player)
		return 1 + math.min(ctx.stat(player, "duration"), 0.5)
	end
	local function diameter(player, st)
		return (N.tam[1] + N.tam[2] * st.mass) * (1 + (sizeMul(player) - 1) * 0.6)
	end
	local function state(player)
		local p = player and ctx.P[player]
		if p and p.el and p.el.id == "atlas" then
			if not p.l6 then
				p.l6 = { mass = E.divine(player, "atlas") and 0.5 or 0.1, phase = "carrega", hits = {}, kills = 0, speed = 0, rate = 0, mom = 0 }
			end
			return p, p.l6
		end
	end
	-- peso: muda a velocidade em degraus (nao recalcula os status toda hora)
	local function weigh(player, p, st, speed, rate)
		speed = math.floor(speed * 25 + 0.5) / 25
		if speed ~= st.speed or rate ~= st.rate then
			p.buffs.speed = (p.buffs.speed or 0) + speed - st.speed
			p.buffs.rate = (p.buffs.rate or 0) + rate - st.rate
			st.speed, st.rate = speed, rate
			ctx.refreshStats(player)
		end
	end
	local function grow(player, st, amount)
		local max = E.evo(player, "atlas", 2) and N.monta.max or 1
		local before = st.mass
		st.mass = math.min(max, st.mass + amount * (E.divine(player, "atlas") and 1.5 or 1))
		if before < 1 and st.mass >= 1 then
			fx("cheio", player)
		end
	end
	local function inside(at)
		local floor = workspace:FindFirstChild("Arena") and workspace.Arena:FindFirstChild("Floor")
		if not floor then
			return at, false, false
		end
		local c, x, z = floor.Position, floor.Size.X / 2 - 6, floor.Size.Z / 2 - 6
		local to = Vector3.new(math.clamp(at.X, c.X - x, c.X + x), at.Y, math.clamp(at.Z, c.Z - z, c.Z + z))
		return to, to.X ~= at.X, to.Z ~= at.Z
	end
	local function planet(player, st, root)
		if not (st.part and st.part.Parent) then
			local a = Instance.new("Part")
			a.Name = "mundo"
			a.Anchored, a.CanCollide, a.CanQuery, a.CanTouch, a.CastShadow, a.Transparency, a.Size = true, false, false, false, false, 1, Vector3.one
			a.Position = root.Position
			a:SetAttribute("Tipo", "mundo")
			a:SetAttribute("Dono", player.UserId)
			a:SetAttribute("Fase", st.phase)
			a:SetAttribute("Massa", st.mass)
			a.Parent = folder
			st.part = a
		end
		return st.part
	end
	-- esmaga quem encosta (cada inimigo so leva de novo depois de um tempinho)
	local function crush(player, st, at, radius, power, gap, push)
		local n = 0
		near(at, radius + 3, function(enemyPart, enemy)
			local d = (enemyPart.Position - at) * FLAT
			if d.Magnitude < radius + enemyPart.Size.X / 2 and clock >= (st.hits[enemyPart] or 0) then
				st.hits[enemyPart] = clock + gap
				n += 1
				if push and not enemy.kind.isBoss and d.Magnitude > 0.1 then
					enemyPart.Position += d.Unit * push
				end
				ctx.damageEnemy(enemyPart, dmgOf(player, power), player, true)
			end
		end)
		if n > 0 then
			grow(player, st, n * N.cresce.golpe)
		end
		return n
	end
	local function pull(at, radius, amount, spin)
		near(at, radius, function(enemyPart, enemy)
			if enemy.kind.isBoss then
				return
			end
			local d = (at - enemyPart.Position) * FLAT
			if d.Magnitude > 2.5 then
				local dir = d.Unit
				enemyPart.Position += dir * math.min(amount, d.Magnitude - 2) + Vector3.new(-dir.Z, 0, dir.X) * (spin or 0)
			end
			if spin then
				enemy.pulledUntil = math.max(enemy.pulledUntil or 0, os.clock() + 0.15)
			end
		end)
	end
	-- mundo em 100%: ao parar, explode e volta a ser pequeno
	local function bang(player, st, at)
		if st.mass < 1 then
			return
		end
		local radius = N.cheio.raio * sizeMul(player)
		fx("impacto", at, radius, true)
		ctx.hitArea(at, radius, dmgOf(player, N.cheio.poder), player, true)
		st.mass = E.divine(player, "atlas") and 0.5 or N.cheio.sobra
	end
	local function catch(player, st, root)
		st.phase = "carrega"
		fx("pegou", player, root.Position)
		ctx.hitArea(root.Position, N.volta.raio * sizeMul(player), dmgOf(player, N.volta.poder * (0.6 + st.mass)), player, true)
	end
	local function throw(player, st, root, hum)
		local dir = hum.MoveDirection * FLAT
		if dir.Magnitude < 0.1 then
			local goal = E.bestCluster(root.Position, 42)
			dir = goal and (goal - root.Position) * FLAT or Vector3.xAxis
		end
		dir = dir.Magnitude > 0.1 and dir.Unit or Vector3.xAxis
		local part = planet(player, st, root)
		part.Position = root.Position + dir * 2
		st.phase, st.vel, st.full = "rola", dir * N.rola.vel * (1 + math.min(ctx.stat(player, "shotSpeed"), 1) * 0.25), st.mass >= 1
		table.clear(st.hits)
		fx("joga", player, st.mass)
	end

	local function stepWorld(player, p, st, root, hum, dt)
		local at = root.Position
		local part = planet(player, st, root)
		local size = diameter(player, st)
		local radius = size / 2
		local moving = hum.MoveDirection.Magnitude > 0.1
		grow(player, st, N.cresce.tempo * dt)
		if E.evo(player, "atlas", 1) then -- SISTEMA SOLAR
			st.phase = "orbita"
			local S = N.sistema
			part.Position = at
			local count = math.min(S.max, S.base + math.floor(st.kills / S.cada) + math.min(E.multi(player), 3))
			set(part, "Mundos", count)
			local left = (st.openT or 0) - clock
			local open = left > 0 and 1 + (S.longe - 1) * math.sin(math.clamp(left / S.abre, 0, 1) * math.pi) or 1
			local t = workspace:GetServerTimeNow()
			for i = 1, count do
				local r = (2.4 + (i % 4) * 0.7) / 2 * (1 + st.mass * 0.5) * sizeMul(player)
				crush(player, st, at + M.orbit(i, t, open), r, (S.poder + (i % 4) * 0.35) * (1 + st.mass * 0.8) * (left > 0 and 1.6 or 1), S.toque / E.allyRate(player))
			end
			weigh(player, p, st, 0, 0)
			return
		elseif E.evo(player, "atlas", 2) then -- EM CIMA DO MUNDO
			local O = N.monta
			st.phase = "monta"
			part.Position = at
			st.mom = math.clamp(st.mom + (moving and dt / O.sobe or -dt / 0.8), 0, 1)
			set(part, "Embalo", math.floor(st.mom * 10) / 10)
			crush(player, st, at, radius + 0.6, (O.poder + O.extra * st.mass) * (0.35 + st.mom * 0.9), O.toque / E.allyRate(player), 1 + st.mom * 2.5)
			weigh(player, p, st, O.vel * st.mom, 0)
			return
		end
		if st.phase == "orbita" or st.phase == "monta" then
			st.phase = "carrega"
		end
		if st.phase == "carrega" then
			part.Position = at
			weigh(player, p, st, -N.carrega.lento * st.mass, 0)
			if moving and clock >= (st.stepT or 0) then -- passo pesado: o chao treme
				st.stepT = clock + N.carrega.passo
				local r = (N.carrega.raio + 3.5 * st.mass) * sizeMul(player)
				fx("passo", player, r)
				ctx.hitArea(at, r, dmgOf(player, N.carrega.poder * (0.7 + st.mass * 1.3)), player, true)
			end
			return
		end
		weigh(player, p, st, N.leve.vel, N.leve.rate) -- sem o peso: rapido e atirando mais
		local here = part.Position
		if st.phase == "rola" then
			local to, hitX, hitZ = inside(here + st.vel * dt)
			if hitX or hitZ then -- bate na beirada e volta
				st.vel = Vector3.new(hitX and -st.vel.X or st.vel.X, 0, hitZ and -st.vel.Z or st.vel.Z)
				table.clear(st.hits)
			end
			part.Position = Vector3.new(to.X, at.Y, to.Z)
			crush(player, st, part.Position, radius + 0.8, N.rola.poder + N.rola.extra * st.mass, N.rola.cada, 2.5)
			local v = st.vel.Magnitude - N.rola.freia * dt
			if v < 6 then
				if E.evo(player, "atlas", 3) then
					st.phase, st.untilT = "poco", clock + N.poco.dura * long(player)
				else
					st.phase, st.untilT = "parado", clock + N.parado.dura * long(player)
				end
				if st.full then
					bang(player, st, part.Position)
				else
					fx("impacto", part.Position, 6 + radius, false)
				end
			else
				st.vel = st.vel.Unit * v
			end
		elseif st.phase == "poco" then -- MUNDO DEVORADOR: todo mundo gira em volta ate ele se fechar
			local W = N.poco
			local r = W.raio * (1 + (sizeMul(player) - 1) * 0.5)
			pull(here, r, W.puxa * dt, W.gira * dt)
			if clock >= (st.tickT or 0) then
				st.tickT = clock + W.cada
				ctx.hitArea(here, r, dmgOf(player, W.poder * (1 + st.mass)), player, true)
			end
			if clock >= st.untilT then
				local souls = 0
				near(here, r, function()
					souls += 1
				end)
				fx("fecha", here, r)
				ctx.hitArea(here, r, dmgOf(player, W.fim + W.porAlma * math.min(souls, W.max)), player, true)
				st.phase = "volta"
				table.clear(st.hits)
			end
		elseif st.phase == "parado" then
			local A = N.parado
			pull(here, A.raio * sizeMul(player), A.puxa * dt)
			if clock >= (st.tickT or 0) then
				st.tickT = clock + A.cada
				ctx.hitArea(here, radius + 2, dmgOf(player, A.poder * (1 + st.mass * 1.5)), player, true)
			end
			if ((here - at) * FLAT).Magnitude < radius + A.pega then
				catch(player, st, root)
			elseif clock >= st.untilT then
				st.phase = "volta"
				table.clear(st.hits)
			end
		else -- volta: rola de volta por cima de quem estiver no caminho
			local d = (at - here) * FLAT
			local move = N.volta.vel * dt
			if d.Magnitude <= move + 2 then
				catch(player, st, root)
			else
				part.Position = Vector3.new(here.X, at.Y, here.Z) + d.Unit * move
				crush(player, st, part.Position, radius + 0.8, (N.rola.poder + N.rola.extra * st.mass) * 0.8, N.rola.cada, 2)
			end
		end
	end
	-- ULT: o ceu cai
	local function skyfall(player, p, st, ult, root)
		local goal = E.bestCluster(root.Position, 34) or root.Position
		goal = inside(Vector3.new(goal.X, root.Position.Y, goal.Z))
		fx("ceu", player, goal, ult.radius, ult.seconds)
		during(ult.seconds, 0.05, function() -- a gravidade junta a horda embaixo
			if ctx.P[player] ~= p then
				return false
			end
			pull(goal, ult.radius * 1.35, 0.55)
		end)
		after(ult.seconds, function()
			if ctx.P[player] ~= p then
				return
			end
			ctx.hitArea(goal, ult.radius, dmgOf(player, ult.power), player, true)
			if p.l6 == st then
				grow(player, st, 0.5)
			end
			for k = 1, 8 do -- pedacos rolam pra todo lado
				local dir = Vector3.new(math.cos(k * math.pi / 4), 0, math.sin(k * math.pi / 4))
				for j = 1, 6 do
					after(0.09 * j, function()
						if ctx.P[player] == p then
							ctx.hitArea(goal + dir * (8 + j * 5), 3.4 * sizeMul(player), dmgOf(player, ult.power * 0.14), player, true)
						end
					end)
				end
			end
		end)
	end

	----------------------------------------------------------------
	-- GANCHOS
	----------------------------------------------------------------
	local function clean(player, p)
		local st = p and p.l6
		if not st then
			return
		end
		if st.part then
			st.part:Destroy()
		end
		p.buffs.speed = (p.buffs.speed or 0) - st.speed
		p.buffs.rate = (p.buffs.rate or 0) - st.rate
		for _, name in { "NovoNome", "NovoValor", "SemMundo" } do
			set(player, name, nil)
		end
		p.l6 = nil
	end
	local old = {}
	for _, name in { "init", "apply", "onDeath", "onDash", "hurtMul", "castUlt", "step", "clear" } do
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
	function E.onDeath(shooter, ...)
		local _, st = state(shooter)
		if st then
			local worlds = math.floor(st.kills / N.sistema.cada)
			st.kills += 1
			grow(shooter, st, N.cresce.morte)
			if E.evo(shooter, "atlas", 1) and math.floor(st.kills / N.sistema.cada) > worlds and worlds + N.sistema.base < N.sistema.max then
				fx("novo", shooter)
			end
		end
		return old.onDeath(shooter, ...)
	end
	function E.onDash(player)
		local root, hum = ctx.getAlive(player)
		local p, st = state(player)
		if root and st then
			if E.evo(player, "atlas", 1) then
				st.openT = clock + N.sistema.abre
				if st.part then
					st.part:SetAttribute("Abre", workspace:GetServerTimeNow())
				end
			elseif E.evo(player, "atlas", 2) then -- pula com o mundo junto e cai esmagando
				if clock >= (st.jumpT or 0) then
					st.jumpT = clock + 0.6
					fx("pulo", player, 0.38)
					after(0.38, function()
						local now = ctx.getAlive(player)
						if now and ctx.P[player] == p and p.l6 == st then
							local r = (N.monta.pulo + 5 * st.mass) * sizeMul(player)
							fx("impacto", now.Position, r, st.mass >= 1)
							ctx.hitArea(now.Position, r, dmgOf(player, N.monta.pancada * (0.6 + st.mass)), player, true)
						end
					end)
				end
			elseif st.phase == "carrega" then
				throw(player, st, root, hum)
			elseif st.phase == "parado" then
				st.phase = "volta"
				table.clear(st.hits)
			elseif st.phase == "poco" then
				st.untilT = clock -- fecha na hora
			end
		end
		return old.onDash(player)
	end
	function E.hurtMul(player, p, now, amount, attackerPart)
		local mul = old.hurtMul(player, p, now, amount, attackerPart)
		local _, st = state(player)
		if st then
			if st.phase == "monta" then
				mul *= N.monta.casca
			elseif st.phase == "carrega" then
				mul *= 1 - N.carrega.casca * math.min(1, st.mass)
			end
		end
		return mul
	end
	function E.castUlt(player, p, slime)
		if slime.id ~= "atlas" then
			return old.castUlt(player, p, slime)
		end
		local root = ctx.getAlive(player)
		local _, st = state(player)
		if root and st then
			ctx.fxEvent:FireAllClients("ult", slime.ult.name, slime.color, false, player)
			skyfall(player, p, st, E.sizedUlt(player, slime.ult), root)
		end
		return true
	end
	local LABEL = { rola = "ROLANDO", parado = "NO CHÃO", poco = "DEVORANDO", volta = "VOLTANDO" }
	local slowT, sweepT = 0, 0
	function E.step(dt, now)
		clock += dt
		local slow = clock >= slowT
		if slow then
			slowT = clock + 0.12
		end
		for _, player in Players:GetPlayers() do
			local p = ctx.P[player]
			if p and p.el and p.el.id == "atlas" and ctx.playing(player) then
				local root, hum = ctx.getAlive(player)
				local _, st = state(player)
				if root and st then
					stepWorld(player, p, st, root, hum, dt)
					if slow then
						set(player, "SemMundo", true)
						set(st.part, "Fase", st.phase)
						set(st.part, "Massa", math.floor(st.mass * 40) / 40)
						set(st.part, "Tam", math.floor(diameter(player, st) * 10) / 10)
						set(player, "NovoNome", "MUNDO")
						set(player, "NovoValor", math.floor(st.mass * 100) .. "%" .. (LABEL[st.phase] and "  " .. LABEL[st.phase] or ""))
						if clock >= sweepT then
							for enemyPart in st.hits do
								if not ctx.enemies[enemyPart] then
									st.hits[enemyPart] = nil
								end
							end
						end
					end
				end
			end
		end
		if clock >= sweepT then
			sweepT = clock + 3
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
