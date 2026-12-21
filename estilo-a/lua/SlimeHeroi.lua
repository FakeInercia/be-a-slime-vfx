--[[
	O HEROI LENDARIO: boss dos 30 min do modo infinito (a parede).
	3 fases, cada uma com o seu moveset: 1 Heroi (espada), 2 Escolhido (voando), 3 Corrompido (fera).
	Vida: 100x o 3o boss. Dano: golpe comum 10x (300), habilidade forte 30x (900).
	O dano nao deixa pular de fase: a vida para em 66% e em 33% ate a troca acontecer.
	Tipo: ModuleScript | Onde: ServerScriptService | Quem usa: SlimeFoes (BOSS.heroi)
]]
local Players = game:GetService("Players")

local COMUM, FORTE = 300, 900 -- 10x e 30x a base (30) do 3o boss
local FASES = {
	{ nome = "O HERÓI LENDÁRIO", piso = 0.66, passo = 1, espera = 1.1, fortes = 3 },
	{ nome = "O ESCOLHIDO", piso = 0.33, passo = 1.5, espera = 1, fortes = 3 },
	{ nome = "O CORROMPIDO", piso = nil, passo = 1.7, espera = 0.7, fortes = 2 }, -- fortes = a cada quantos golpes vem um forte
}
local AZUL, OURO, PODRE = Color3.fromRGB(110, 210, 255), Color3.fromRGB(255, 215, 90), Color3.fromRGB(255, 56, 200)
local FLAT = Vector3.new(1, 0, 1)
local PI = math.pi

return function(T)
	local function ctx() return T.ctx() end
	local function fx(...) ctx().fxEvent:FireAllClients("heroi", ...) end
	local function shout(text, color, size) ctx().fxEvent:FireAllClients("shout", text, color, 0.34, size or 30) end
	local function shake(n) ctx().fxEvent:FireAllClients("shake", n) end
	local function polar(a) return Vector3.new(math.cos(a), 0, math.sin(a)) end

	-- ainda vale? (o boss vive e nao trocou de fase no meio do golpe)
	local function ok(u, gen) return u.part.Parent ~= nil and u.gen == gen end
	local function wait(u, gen, s) T.pauseWait(s); return ok(u, gen) end
	local function dano(u, base) -- (mapa dificil e as proximas aparicoes batem mais forte)
		return base * (u.enemy.dmgMul or 1) * (1 + 0.6 * ((u.enemy.tier or 1) - 1))
	end
	-- acerta todo mundo que passa no teste (no coop vale pra todos)
	local function hitAll(u, base, test, done)
		for _, player in Players:GetPlayers() do
			local root = ctx().playing(player) and ctx().getAlive(player)
			if root and not (done and done[player]) and test(root.Position) then
				if done then done[player] = true end
				T.hurt(player, dano(u, base), u.part)
			end
		end
	end
	local function circle(u, base, spot, radius)
		hitAll(u, base, function(p) return T.flatDist(p, spot) < radius + 1 end)
	end
	local function aim(u)
		local player, root = T.target(u.enemy)
		if not player then return end
		local diff = (root.Position - u.part.Position) * FLAT
		return player, root, diff.Magnitude > 0.1 and diff.Unit or Vector3.xAxis, root.Position.Y - 2.9, diff.Magnitude
	end
	local function ground(u, y) return Vector3.new(u.part.Position.X, y, u.part.Position.Z) end
	-- desliza ate um ponto (alto = altura do pulo)
	local function move(u, gen, goal, dur, high, each)
		local from, t = u.part.Position, 0
		goal = Vector3.new(math.clamp(goal.X, -300, 300), from.Y, math.clamp(goal.Z, -300, 300))
		while t < dur do
			local step = task.wait()
			if not ok(u, gen) then return false end
			if not ctx().isPaused() then
				t = math.min(dur, t + step)
				u.part.Position = from:Lerp(goal, t / dur) + Vector3.new(0, math.sin(t / dur * PI) * (high or 0), 0)
				if each then each(t) end
			end
		end
		return true
	end
	-- projetil com desenho proprio (o cliente desenha: Slimeheroi)
	local function shot(u, player, pos, dir, speed, base, art, size, life)
		local b = T.bullet(player, pos, dir, speed, dano(u, base), OURO, size.X, life)
		b.part.Size = size
		b.part:SetAttribute("Fx", art)
		b.radius = size.X * 0.4 + 1.2
		return b
	end
	local function dash(u, gen, warn, dur, extra, width, base, color)
		local _, _, dir, y, dist = aim(u)
		if not dir then return true end
		local length = math.min(dist + extra, 95)
		T.tell(u, "investida", warn, color)
		T.warnLine(ground(u, y), dir, length, width, warn, color)
		if not wait(u, gen, warn) then return false end
		T.sfx("lunge", 0.7, 0.6)
		local done = {}
		return move(u, gen, u.part.Position + dir * length, dur, 0, function()
			hitAll(u, base, function(p) return T.flatDist(p, u.part.Position) < width / 2 + 3 end, done)
		end)
	end

	local GOLPES = {}
	----------------------------------------------------------------
	-- FASE 1: O HEROI
	----------------------------------------------------------------
	GOLPES[1] = {
		comum = {
			function(u, gen) -- COMBO DE 3 CORTES: avanca um passo a cada corte
				for i = 1, 3 do
					local _, _, dir, y, dist = aim(u)
					if not dir then return end
					local warn, r = i == 3 and 0.75 or 0.55, i == 3 and 19 or 15
					local step = math.clamp(dist - 9, 0, 24)
					local spot = ground(u, y) + dir * (step + 8)
					T.tell(u, "golpe", warn, AZUL)
					T.warnCircle(spot, r, warn, AZUL)
					if not move(u, gen, u.part.Position + dir * step, warn, 0) then return end
					T.sfx("slash", 0.55 + i * 0.1, 0.6)
					fx("corte", spot, r, i)
					shake(0.35)
					circle(u, COMUM, spot, r)
					if not wait(u, gen, 0.2) then return end
				end
			end,
			function(u, gen) -- INVESTIDA: duas seguidas
				for _ = 1, 2 do
					if not dash(u, gen, 0.8, 0.28, 18, 14, COMUM, AZUL) or not wait(u, gen, 0.25) then return end
				end
			end,
		},
		forte = {
			function(u, gen) -- CORTE QUE RACHA O MUNDO: fenda gigante, que explode de novo pros lados
				local _, _, dir, y = aim(u)
				if not dir then return end
				shout("CORTE QUE RACHA O MUNDO!", AZUL, 34)
				T.tell(u, "racha", 1.6, AZUL)
				T.sfx("riser", 1, 0.6)
				local from, L, W = ground(u, y), 130, 18
				T.warnLine(from, dir, L, W, 1.6, AZUL)
				if not wait(u, gen, 1.6) then return end
				T.sfx("slash", 0.4, 0.9); T.sfx("down", 0.7, 0.7)
				shake(1)
				fx("fenda", from, dir, L, W * 1.5, 1.5, 0)
				hitAll(u, FORTE, function(p) return T.onLine(p, from, dir, L, W) end)
				local side = Vector3.new(-dir.Z, 0, dir.X)
				local spots = {}
				for i = 0, 5 do -- os lados da fenda desabam (deixa vaos pra passar)
					for s = -1, 1, 2 do
						local spot = from + dir * (14 + i * 20 + (s == 1 and 10 or 0)) + side * s * 19
						table.insert(spots, spot)
						T.warnCircle(spot, 8.5, 0.9, AZUL)
					end
				end
				if not wait(u, gen, 0.9) then return end
				T.sfx("down", 1, 0.6)
				shake(0.5)
				local done = {}
				for _, spot in spots do
					T.bolt(spot, AZUL)
					hitAll(u, COMUM, function(p) return T.flatDist(p, spot) < 9.5 end, done)
				end
			end,
			function(u, gen) -- SALTO DO REI: cai em cima de voce e solta um anel de laminas
				local player, root, _, y = aim(u)
				if not player then return end
				shout("SALTO DO REI!", AZUL, 34)
				local r = 24
				local spot = Vector3.new(root.Position.X, y, root.Position.Z)
				T.tell(u, "salto", 1.5, AZUL)
				T.warnCircle(spot, r, 1.5, AZUL)
				T.sfx("riser", 1.3, 0.5)
				if not wait(u, gen, 0.7) or not move(u, gen, spot, 0.8, 42) then return end
				T.sfx("down", 0.6, 0.9)
				shake(1)
				T.boom(spot, r, player)
				fx("corte", spot, r, 3)
				circle(u, FORTE, spot, r)
				for i = 1, 14 do
					local a = i / 14 * PI * 2
					T.bullet(player, spot + polar(a) * 8 + Vector3.new(0, 2.5, 0), polar(a), 34, dano(u, COMUM), AZUL, 2.2, 2.2, "blade")
				end
				wait(u, gen, 0.5)
			end,
		},
	}
	----------------------------------------------------------------
	-- FASE 2: O ESCOLHIDO (voando)
	----------------------------------------------------------------
	GOLPES[2] = {
		comum = {
			function(u, gen) -- ESPADAS TELEGUIADAS: saem uma a uma e fazem curva atras de voce
				T.tell(u, "laminas", 1, OURO)
				T.sfx("sparkle", 0.7, 0.5)
				if not wait(u, gen, 1) then return end
				for i = 1, 7 do
					local player, root, _, y = aim(u)
					if not player then return end
					local a = i / 7 * PI * 2
					local b = shot(u, player, Vector3.new(u.part.Position.X, y + 2.6, u.part.Position.Z) + polar(a) * 9, polar(a), 33, COMUM, "hespada", Vector3.new(4.5, 0.2, 9), 4.5)
					b.homing, b.homingUntil = 3.2, os.clock() + 2.6
					T.sfx("lunge", 1.1 + i * 0.05, 0.35)
					if not wait(u, gen, 0.2) then return end
				end
			end,
			function(u, gen) -- LEQUE DE PENAS: 3 leques, cada um fecha o buraco do anterior
				for v = 1, 3 do
					local player, _, dir, y = aim(u)
					if not player then return end
					local warn = v == 1 and 0.9 or 0.5
					T.tell(u, "penas", warn, AZUL)
					if not wait(u, gen, warn) then return end
					player, _, dir, y = aim(u)
					if not player then return end
					T.sfx("whoosh", 1.2, 0.5)
					for i = -5, 5 do
						local d = T.rotate(dir, (i + (v % 2) * 0.5) * 0.2)
						shot(u, player, Vector3.new(u.part.Position.X, y + 2.6, u.part.Position.Z) + d * 6, d, 46, COMUM, "hpena", Vector3.new(3, 0.2, 6), 2.4)
					end
				end
			end,
		},
		forte = {
			function(u, gen) -- CHUVA DE MIL ESPADAS
				shout("CHUVA DE MIL ESPADAS!", OURO, 34)
				T.tell(u, "chuva", 1.1, OURO)
				T.sfx("bell", 0.8, 0.6)
				if not wait(u, gen, 0.7) then return end
				for i = 1, 30 do
					local _, root, _, y = aim(u)
					if not root then return end
					local spot = Vector3.new(root.Position.X, y, root.Position.Z)
					if i % 3 ~= 1 then -- 1 em cada 3 mira em voce; o resto fecha a area
						spot += polar(math.random() * PI * 2) * math.random(10, 34)
					end
					T.warnCircle(spot, 8, 1.05, OURO)
					T.later(0.83, function() if ok(u, gen) then fx("espada", spot) end end)
					T.later(1.05, function()
						if not ok(u, gen) then return end
						T.sfx("slash", 0.7 + math.random() * 0.3, 0.3)
						shake(0.25)
						circle(u, FORTE, spot, 7.5)
					end)
					if i % 10 == 0 then T.tell(u, "chuva", 0.4, OURO) end
					if not wait(u, gen, 0.14) then return end
				end
				wait(u, gen, 1.1)
			end,
			function(u, gen) -- JULGAMENTO: 3 raios de luz girando; corra junto
				local _, root, dir, y = aim(u)
				if not root then return end
				shout("JULGAMENTO!", OURO, 40)
				local L, W, N = 100, 8, 3
				local a0 = math.atan2(dir.Z, dir.X) + PI / N -- comeca com voce no meio de um vao
				local spin = (math.random() < 0.5 and -1 or 1) * 0.5
				local center = ground(u, y)
				T.tell(u, "julgamento", 1.5, OURO)
				T.sfx("riser", 0.9, 0.7)
				for i = 1, N do T.warnLine(center, polar(a0 + i * PI * 2 / N), L, W, 1.5, OURO) end
				if not wait(u, gen, 1.5) then return end
				T.sfx("zap", 0.4, 0.8)
				u.part:SetAttribute("RaioN", N)
				u.part:SetAttribute("Raio", a0)
				local t, last = 0, {}
				while t < 6.5 do
					local dt = task.wait()
					if not ok(u, gen) then return end
					if not ctx().isPaused() then
						t += dt
						a0 += spin * math.min(1, t) * dt
						u.part:SetAttribute("Raio", a0)
						hitAll(u, FORTE, function(p)
							for i = 1, N do
								if T.onLine(p, center, polar(a0 + i * PI * 2 / N), L, W) then return true end
							end
							return false
						end, setmetatable({}, { __index = last, __newindex = function(_, k) last[k] = true; T.later(0.8, function() last[k] = nil end) end }))
					end
				end
				u.part:SetAttribute("Raio", nil)
			end,
		},
	}
	----------------------------------------------------------------
	-- FASE 3: O CORROMPIDO (fera)
	----------------------------------------------------------------
	GOLPES[3] = {
		comum = {
			function(u, gen) -- GARRADA dupla
				for _ = 1, 2 do
					local _, _, dir, y, dist = aim(u)
					if not dir then return end
					local step = math.clamp(dist - 12, 0, 30)
					local spot = ground(u, y) + dir * (step + 10)
					T.tell(u, "garra", 0.65, PODRE)
					T.warnCircle(spot, 18, 0.65, PODRE)
					if not move(u, gen, u.part.Position + dir * step, 0.65, 0) then return end
					T.sfx("slash", 0.45, 0.7)
					fx("corte", spot, 18, 4)
					shake(0.5)
					circle(u, COMUM, spot, 18)
					if not wait(u, gen, 0.15) then return end
				end
			end,
			function(u, gen) -- MORDIDA: 3 botes rapidos
				for i = 1, 3 do
					if not dash(u, gen, i == 1 and 0.75 or 0.5, 0.24, 14, 16, COMUM, PODRE) or not wait(u, gen, 0.12) then return end
				end
			end,
		},
		forte = {
			function(u, gen) -- GARRA DO ABISMO: maos gigantes sobem do chao atras de voce
				shout("GARRA DO ABISMO!", PODRE, 34)
				T.tell(u, "abismo", 0.9, PODRE)
				T.sfx("ghost", 0.6, 0.6)
				if not wait(u, gen, 0.8) then return end
				local function claw(spot, r)
					T.warnCircle(spot, r, 0.9, PODRE)
					T.later(0.9, function()
						if not ok(u, gen) then return end
						fx("garra", spot, r)
						T.sfx("down", 1.1, 0.4)
						shake(0.35)
						circle(u, FORTE, spot, r)
					end)
				end
				for i = 1, 11 do
					local _, root, _, y = aim(u)
					if not root then return end
					local vel = root.AssemblyLinearVelocity * FLAT
					if vel.Magnitude > 30 then vel = vel.Unit * 30 end
					claw(Vector3.new(root.Position.X, y, root.Position.Z) + vel * (i % 2 == 0 and 0.55 or 0), 9)
					if i % 4 == 0 then
						claw(Vector3.new(root.Position.X, y, root.Position.Z) + polar(math.random() * PI * 2) * 20, 11)
					end
					if not wait(u, gen, 0.3) then return end
				end
				wait(u, gen, 0.9)
			end,
			function(u, gen) -- LAMINA PODRE: giro enorme em volta dele (corra pra longe) e laminas pra todo lado
				local player, _, _, y = aim(u)
				if not player then return end
				shout("LÂMINA PODRE! CORRA!", PODRE, 34)
				local r, center = 32, ground(u, y)
				T.tell(u, "giro", 1.5, PODRE)
				T.warnCircle(center, r, 1.5, PODRE)
				T.sfx("riser", 1.1, 0.6)
				if not wait(u, gen, 1.5) then return end
				T.sfx("slash", 0.35, 0.9)
				shake(1)
				T.boom(center, r, player)
				fx("corte", center, r, 5)
				circle(u, FORTE, center, r)
				for v = 0, 1 do
					for i = 1, 10 do
						local a = (i + v * 0.5) / 10 * PI * 2
						shot(u, player, center + polar(a) * 12 + Vector3.new(0, 2.6, 0), polar(a), 32, COMUM, "hpodre", Vector3.new(9, 0.2, 9), 3)
					end
					if not wait(u, gen, 0.5) then return end
				end
			end,
		},
	}
	-- CARREGAR SAVE: uma vez so, com pouca vida, ele volta um pedaco (bata nele enquanto carrega)
	local function save(u, gen)
		shout("CARREGANDO SAVE...", Color3.fromRGB(120, 255, 180), 34)
		fx("save", u.part, 3)
		T.tell(u, "save", 3, Color3.fromRGB(120, 255, 180))
		T.sfx("buzz", 0.6, 0.5)
		if not wait(u, gen, 3) then return end
		local e = u.enemy
		e.health = math.min(e.maxHealth * 0.33, e.health + e.maxHealth * 0.15)
		ctx().updateBossBar(e.bossOwner)
		shout("SAVE CARREGADO! +15% DE VIDA", Color3.fromRGB(120, 255, 180), 30)
		T.sfx("sparkle", 0.5, 0.7)
	end

	----------------------------------------------------------------
	-- TROCA DE FASE e ENTRADA
	----------------------------------------------------------------
	local function setPhase(u, n)
		local e = u.enemy
		u.phase, e.artStage, e.label = n, n, FASES[n].nome
		u.part:SetAttribute("Art", "boss_heroi_" .. n)
		e.floorHp = FASES[n].piso and e.maxHealth * FASES[n].piso or nil
		ctx().updateBossBar(e.bossOwner)
	end
	local function change(u, n)
		u.gen += 1
		local gen = u.gen
		u.busy = true
		u.enemy.invul, u.enemy.noTouch = true, true
		u.part:SetAttribute("Raio", nil)
		u.part:SetAttribute("Cast", nil)
		T.clearBullets()
		ctx().graceAll(3.8)
		task.spawn(function()
			local _, root = T.target(u.enemy)
			if root then u.part.Position = Vector3.new(u.part.Position.X, T.groundY(root, u.part), u.part.Position.Z) end
			fx("fase", u.part, n)
			T.sfx("riser", n == 2 and 1.2 or 0.7, 0.8)
			if not wait(u, gen, 1.5) then return end
			setPhase(u, n)
			T.sfx(n == 2 and "bell" or "ghost", n == 2 and 1 or 0.5, 0.9)
			shake(1)
			if not wait(u, gen, 1.7) then return end
			u.enemy.invul, u.enemy.noTouch = false, false
			u.count, u.ready, u.busy = 0, os.clock() + 0.4, false
		end)
	end
	-- a horda se ajoelha e abre um corredor ate o jogador
	local function kneel(u, root)
		local now = os.clock()
		local line = (u.part.Position - root.Position) * FLAT
		local dir, side = line.Unit, nil
		side = Vector3.new(-dir.Z, 0, dir.X)
		for part, e in ctx().enemies do
			if not e.kind.isBoss and part.Parent then
				e.haste, e.hasteUntil = 0, now + 0.35
				if not e.ajoelha then
					e.ajoelha = true
					part:SetAttribute("Ajoelha", true)
				end
				local rel = (part.Position - root.Position) * FLAT
				local off, along = rel:Dot(side), rel:Dot(dir)
				if along > -8 and along < line.Magnitude + 12 and math.abs(off) < 15 then
					part.Position += side * (off < 0 and -1 or 1) * math.min(2.2, 15 - math.abs(off))
				end
			end
		end
	end
	local function entrance(u)
		local gen, _, root = u.gen, nil, nil
		for _ = 1, 40 do
			_, root = T.target(u.enemy)
			if root then break end
			task.wait(0.1)
		end
		if root and u.part.Parent then
			local far = root.Position * FLAT
			local dir = far.Magnitude > 170 and -far.Unit or polar(math.random() < 0.5 and math.random() * 0.5 or PI - math.random() * 0.5)
			local start = root.Position + dir * 64
			u.part.Position = Vector3.new(start.X, T.groundY(root, u.part), start.Z)
			ctx().graceAll(8.4)
			fx("entrada", u.part)
			T.sfx("bell", 0.6, 0.9)
			local kneeling = true
			task.spawn(function()
				while kneeling and u.part.Parent do
					local _, r = T.target(u.enemy)
					if r and not ctx().isPaused() then kneel(u, r) end
					task.wait(0.07)
				end
				for part, e in ctx().enemies do
					if e.ajoelha then
						e.ajoelha, e.haste = nil, nil
						part:SetAttribute("Ajoelha", nil)
					end
				end
			end)
			if wait(u, gen, 1.4) then
				task.spawn(function() for i = 1, 6 do T.pauseWait(0.45); if u.part.Parent and u.intro then T.sfx("down", 1.5, 0.25); shake(0.2) end end end)
				local _, r = T.target(u.enemy) -- vem andando ate perto
				local goal = r and Vector3.new(r.Position.X, 0, r.Position.Z) + dir * 26 or start
				if move(u, gen, goal, 2.9, 0) then
					fx("nome", u.part)
					T.tell(u, "racha", 1.7, AZUL)
					T.sfx("riser", 1, 0.8)
					if wait(u, gen, 1.7) then
						T.sfx("slash", 0.35, 1); T.sfx("down", 0.5, 0.9)
						fx("racha")
						shake(1)
						wait(u, gen, 1.5)
					end
				end
			end
			kneeling = false
			fx("fim")
		end
		u.intro = false
		u.enemy.invul, u.enemy.noTouch, u.enemy.hidden = false, false, false
		if u.part.Parent then setPhase(u, 1) end
		u.ready, u.busy = os.clock() + 0.6, false
	end

	return {
		init = function(u)
			u.enemy.ai = true
			u.gen, u.phase, u.count, u.busy, u.intro = 0, 1, 0, true, true
			u.enemy.invul, u.enemy.noTouch, u.enemy.hidden = true, true, true
			task.defer(entrance, u)
		end,
		tick = function(u, dt, now)
			local e = u.enemy
			e.frozenUntil, e.slowUntil = 0, 0 -- a parede: nao congela nem fica lento
			if u.intro then return end
			if e.floorHp and e.health <= e.floorHp + 0.5 and not e.invul then
				change(u, u.phase + 1)
				return
			end
			if u.busy then return end
			local player, root = T.target(e)
			if not player then return end
			local fase = FASES[u.phase]
			local gap = T.flatDist(root.Position, u.part.Position)
			T.follow(u, root, dt, u.phase == 2 and 16 or 8, fase.passo * (gap > 60 and 2 or 1))
			if now < u.ready then return end
			u.busy = true
			local gen = u.gen
			local move
			if u.phase == 3 and not u.saved and e.health <= e.maxHealth * 0.15 then
				u.saved = true
				move = save
			else
				u.count += 1
				local list = GOLPES[u.phase][u.count % fase.fortes == 0 and "forte" or "comum"]
				local key = u.count % fase.fortes == 0 and "lastF" or "lastC"
				u[key] = (u[key] or math.random(#list)) % #list + 1 -- alterna os golpes
				move = list[u[key]]
			end
			task.spawn(function()
				local good, err = pcall(move, u, gen)
				if not good then warn("[SlimeHeroi] " .. tostring(err)) end
				if u.gen == gen then
					u.part:SetAttribute("Raio", nil)
					u.ready, u.busy = os.clock() + fase.espera, false
				end
			end)
		end,
	}
end
