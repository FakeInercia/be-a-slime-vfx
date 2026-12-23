--[[
	EFEITOS DO ATLAS (cliente): o mundo nas costas / rolando / em orbita, impacto e a ult (o ceu cai)
	Servidor: SlimeAtlas. Folha: slimes/l6_out.py | Tipo: LocalScript | Onde: StarterPlayerScripts
]]
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local K = require(ReplicatedStorage:WaitForChild("SlimeFxKit"))("SlimeAtlasTela", "rbxassetid://96979123475964", {
	lua = { 0, 0, 48, 48 }, terra = { 49, 0, 48, 48 }, gigante = { 98, 0, 48, 48 }, brasa = { 147, 0, 48, 48 }, luz = { 196, 0, 48, 48 },
	aneltras = { 0, 50, 84, 30 }, anelfrente = { 85, 50, 84, 30 }, pedra = { 172, 50, 20, 20 }, racha = { 0, 82, 96, 60 },
})
local player = K.player
local GOLD, SKY, FIRE, WHITE = Color3.fromRGB(255, 214, 90), Color3.fromRGB(120, 190, 255), Color3.fromRGB(255, 130, 50), Color3.new(1, 1, 1)
local folder = workspace:WaitForChild("SlimeAtlasFx")
local ORDER = { "lua", "terra", "gigante", "brasa" }

local function kindOf(mass)
	return mass >= 1 and "brasa" or mass >= 0.66 and "gigante" or mass >= 0.33 and "terra" or "lua"
end
-- um mundo: anel de tras, planeta girando, luz parada por cima, anel da frente
local function globe(parent, kind, z)
	local G = { kind = kind }
	local function pic(key, props)
		props.ZIndex = z + props.ZIndex
		return K.pic(parent, key, props)
	end
	G.back = pic("aneltras", { Size = UDim2.fromScale(1.55, 0.55), ZIndex = 0, Visible = kind == "gigante" })
	G.ball = pic(kind, { Size = UDim2.fromScale(0.94, 0.94), ZIndex = 1 })
	G.light = pic("luz", { Size = UDim2.fromScale(0.94, 0.94), ZIndex = 2 })
	G.front = pic("anelfrente", { Size = UDim2.fromScale(1.55, 0.55), ZIndex = 3, Visible = kind == "gigante" })
	function G.set(k)
		if k ~= G.kind then
			G.kind = k
			K.cell(G.ball, k)
			G.back.Visible, G.front.Visible = k == "gigante", k == "gigante"
		end
	end
	function G.fade(t)
		for _, l in { G.back, G.ball, G.light, G.front } do
			l.ImageTransparency = t
		end
	end
	return G
end
local function shake(power, seconds)
	local hum = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
	if not hum then return end
	K.run(seconds, {}, function(t)
		local k = (1 - t / seconds) * power
		hum.CameraOffset = Vector3.new(math.random() - 0.5, 0, math.random() - 0.5) * k
	end)
	task.delay(seconds + 0.05, function() hum.CameraOffset = Vector3.zero end)
end
local function crack(at, size, life)
	local p, g = K.floorGui(Vector3.new(at.X, K.floorY(at.Y), at.Z), size, size * 0.72, 1)
	local l = K.pic(g, "racha")
	K.run(life, { p }, function(t)
		local s = math.min(1, 0.3 + t * 8)
		l.Size, l.ImageTransparency = UDim2.fromScale(s, s), math.clamp((t / life - 0.6) / 0.4, 0, 1)
	end)
end
local function rocks(at, n, reach)
	for i = 1, n do
		local a = i / n * 6.28 + math.random() * 0.5
		local far = reach * (0.6 + math.random() * 0.5)
		local size, dur = 1.1 + math.random() * 1.3, 0.45 + math.random() * 0.25
		local p = K.anchor(at)
		local g = K.board(p, size, size)
		local l = K.pic(g, "pedra")
		K.run(dur, { g, p }, function(t)
			local k = t / dur
			p.Position = at + Vector3.new(math.cos(a) * far * k, math.sin(k * math.pi) * 6, math.sin(a) * far * k)
			l.Rotation = t * 700
		end)
	end
end
-- sombra redonda no chao
local function shadow(at, z)
	local p, g = K.floorGui(at, 40, 40, z or 0)
	local f = Instance.new("Frame")
	f.AnchorPoint, f.Position, f.BorderSizePixel, f.BackgroundColor3, f.BackgroundTransparency = Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.5), 0, Color3.fromRGB(8, 8, 26), 0.55
	Instance.new("UICorner", f).CornerRadius = UDim.new(1, 0)
	f.Parent = g
	return p, f
end

----------------------------------------------------------------
-- O MUNDO
----------------------------------------------------------------
local hop = {} -- [UserId] = { comeco, duracao }: pulo da evolucao Em Cima do Mundo
local THING = {}
function THING.mundo(p)
	local id = p:GetAttribute("Dono")
	local own = K.anchor(p.Position)
	local g = K.board(own, 6, 6)
	local G = globe(g, kindOf(p:GetAttribute("Massa") or 0), 1)
	local dark, spot = shadow(p.Position)
	local rings, moons = {}, {}
	p.Destroying:Once(function()
		own:Destroy()
		dark:Destroy()
		for _, m in moons do m.a:Destroy() m.g:Destroy() end
	end)
	local pos, spin, size, lift = p.Position, 0, 4, 4
	local lastPhase, back = nil, 0
	return g, function(t, dt)
		local who = Players:GetPlayerByUserId(id)
		local root = K.rootOf(who)
		if not root or not own.Parent then
			return
		end
		local phase, mass = p:GetAttribute("Fase") or "carrega", p:GetAttribute("Massa") or 0
		local kind = kindOf(mass)
		G.set(kind)
		local goalSize = p:GetAttribute("Tam") or 5
		local feet = K.floorY(root.Position.Y)
		local sprite = root:FindFirstChild("SlimeSprite")
		-- SISTEMA SOLAR: varios mundos em orbita, o grande some
		if phase == "orbita" then
			g.Enabled, spot.Visible = false, false
			local count = p:GetAttribute("Mundos") or 3
			local now = workspace:GetServerTimeNow()
			local left = 1.6 - (now - (p:GetAttribute("Abre") or 0))
			local open = left > 0 and left <= 1.6 and 1 + 0.9 * math.sin(left / 1.6 * math.pi) or 1
			for i = 1, count do
				local m = moons[i]
				if not m then
					local a = K.anchor(root.Position)
					local mg = K.board(a, 3, 3)
					m = { a = a, g = mg, G = globe(mg, ORDER[(i - 1) % 4 + 1], 1), born = t }
					moons[i] = m
				end
				local ring = (i - 1) % 4
				local radius = (7 + ring * 3.1) * open
				local ang = now * (3.4 - ring * 0.55) + i * 2.4
				local d = (2.4 + (i % 4) * 0.7) * (1 + mass * 0.5) * 1.25 * math.min(1, (t - m.born) * 3)
				m.a.Position = root.Position + Vector3.new(math.cos(ang) * radius, 0.4, math.sin(ang) * radius)
				m.g.Size = UDim2.fromScale(d, d)
				m.G.ball.Rotation = t * 90
			end
			for i = 1, math.min(4, count) do -- trilhos
				if t > (rings[i] or 0) then
					rings[i] = t + 1.4
					K.ring(root.Position, (7 + (i - 1) * 3.1) * open * 1.02, SKY, 1.3, 3)
				end
			end
			return
		end
		g.Enabled, spot.Visible = true, true
		for i, m in moons do
			m.a:Destroy()
			m.g:Destroy()
			moons[i] = nil
		end
		size += (goalSize - size) * math.min(1, dt * 6)
		local goal, high = p.Position, size / 2
		if phase == "carrega" then
			goal, high = root.Position, 2.3 + size / 2
		elseif phase == "monta" then
			goal = root.Position
		end
		if phase ~= lastPhase then
			lastPhase = phase
			back = 0
		end
		back += dt
		local h = hop[id]
		local jump = 0
		if h and os.clock() - h[1] < h[2] then
			jump = math.sin((os.clock() - h[1]) / h[2] * math.pi) * 9
		end
		local before = pos
		local rate = (phase == "carrega" or phase == "monta") and (back < 0.25 and 14 or 60) or 22
		pos = pos:Lerp(Vector3.new(goal.X, root.Position.Y, goal.Z), math.min(1, dt * rate))
		lift += (high - lift) * math.min(1, dt * 12)
		local dx = pos.X - before.X
		local step = (pos - before).Magnitude
		if phase == "carrega" then
			spin += dt * 14
		else -- rola de verdade: gira conforme anda
			spin += (dx < 0 and -1 or 1) * step / math.max(size, 1) * 115
		end
		local wob = phase == "carrega" and math.sin(t * 6) * 0.18 or 0
		local pulse = phase == "poco" and 1 + math.sin(t * 9) * 0.06 or 1
		own.Position = Vector3.new(pos.X, feet + lift + wob + jump, pos.Z)
		g.Size = UDim2.fromScale(size * pulse, size * pulse)
		G.ball.Rotation = spin
		dark.Position = Vector3.new(pos.X, feet + 0.1, pos.Z)
		spot.Size = UDim2.fromScale(size / 40 * (1 - jump * 0.04), size / 40 * 0.62 * (1 - jump * 0.04))
		-- em cima do mundo: o slime sobe junto
		if sprite and sprite:IsA("BillboardGui") then
			if phase == "monta" then
				if not sprite:GetAttribute("AltoBase") then
					sprite:SetAttribute("AltoBase", sprite.StudsOffsetWorldSpace.Y)
				end
				sprite.StudsOffsetWorldSpace = Vector3.new(0, sprite:GetAttribute("AltoBase") + size * 0.82 + jump + math.abs(math.sin(spin / 57)) * 0.3, 0)
			elseif sprite:GetAttribute("AltoBase") then
				sprite.StudsOffsetWorldSpace = Vector3.new(0, sprite:GetAttribute("AltoBase"), 0)
				sprite:SetAttribute("AltoBase", nil)
			end
		end
		if t > (rings[9] or 0) then
			if phase == "poco" then
				rings[9] = t + 0.35
				K.ring(pos, 24, SKY, 0.8, 6)
			elseif phase == "parado" then
				rings[9] = t + 0.8
				K.ring(pos, 14, GOLD, 0.8, 5)
			elseif (phase == "rola" or phase == "volta") and step > 0.1 then -- poeira do rastro
				rings[9] = t + 0.09
				K.ring(pos - (pos - before).Unit * size * 0.4, 2.6, Color3.fromRGB(214, 190, 140), 0.35, 8)
			end
		end
	end
end
K.watch(folder, THING)
-- quem deixa de ser o Atlas (ou sai da partida) volta pra altura normal
folder.ChildRemoved:Connect(function(p)
	local root = K.rootOf(Players:GetPlayerByUserId(p:GetAttribute("Dono") or 0))
	local sprite = root and root:FindFirstChild("SlimeSprite")
	if sprite and sprite:GetAttribute("AltoBase") then
		sprite.StudsOffsetWorldSpace = Vector3.new(0, sprite:GetAttribute("AltoBase"), 0)
		sprite:SetAttribute("AltoBase", nil)
	end
end)

----------------------------------------------------------------
-- AVISOS
----------------------------------------------------------------
local ON = {}
function ON.cheio(who)
	if who == player then
		K.sound("rbxassetid://87058958593472", 0.75, 0.45)
		K.shout("MUNDO CHEIO!", FIRE, 36, 0.24)
	end
end
function ON.novo(who)
	if who == player then
		K.sound("rbxassetid://87058958593472", 1.5, 0.35)
		K.shout("NASCEU UM MUNDO NOVO!", SKY, 30, 0.24)
	end
end
function ON.passo(who, radius)
	local root = K.rootOf(who)
	if not root then return end
	K.ring(root.Position, radius, GOLD, 0.35, 8)
	if who == player then K.sound(K.SLAM, 0.6, 0.12, 0.3) end
end
function ON.joga(who, mass)
	K.sound("rbxassetid://129823359634605", 0.7, 0.35)
	if who == player then shake(0.5, 0.15) end
end
function ON.pegou(who, at)
	K.ring(at, 9, GOLD, 0.35, 14)
	K.sound(K.SLAM, 0.9, 0.35)
	if who == player then shake(0.6, 0.15) end
end
function ON.pulo(who, dur)
	hop[who.UserId] = { os.clock(), dur }
	K.sound("rbxassetid://129823359634605", 1.1, 0.25)
end
function ON.impacto(at, radius, big)
	K.ring(at, radius, big and FIRE or GOLD, big and 0.6 or 0.4, big and 26 or 14)
	crack(at, radius * (big and 1.7 or 1.4), big and 1.6 or 0.8)
	rocks(at, big and 16 or 6, radius * 0.8)
	K.sound(big and K.BOOM or K.SLAM, big and 0.7 or 0.8, big and 0.75 or 0.35)
	if K.rootOf(player) and (K.rootOf(player).Position - at).Magnitude < 60 then shake(big and 1.6 or 0.5, big and 0.4 or 0.18) end
end
function ON.fecha(at, radius)
	for i = 0, 2 do
		task.delay(i * 0.06, K.ring, at, radius * (1 - i * 0.25), i % 2 == 0 and SKY or GOLD, 0.5, 22)
	end
	crack(at, radius * 1.3, 1.4)
	rocks(at, 14, radius * 0.8)
	K.sound(K.BOOM, 0.75, 0.75)
	shake(1.4, 0.35)
end
-- ULT: a sombra cresce, um mundo gigante desce do ceu e cai; os pedacos saem rolando
function ON.ceu(who, at, radius, seconds)
	if K.light(who.UserId) then
		task.delay(seconds, function() K.ring(at, radius, FIRE, 0.6, 20) end)
		return
	end
	local y = K.floorY(at.Y)
	local dark, spot = shadow(Vector3.new(at.X, y, at.Z), 1)
	dark.Size = Vector3.new(radius * 2, 0.1, radius * 2)
	spot.BackgroundTransparency = 1
	local a = K.anchor(at)
	local D = radius * 1.75
	local g = K.board(a, D, D)
	local G = globe(g, "terra", 4)
	K.sound("rbxassetid://94077390731779", 1.1, 0.4)
	if who == player then K.shout("O CÉU CAIU!", SKY, 40, 0.2, seconds) end
	local nextRing = 0
	K.run(seconds + 0.55, { g, a, dark }, function(t)
		local k = math.min(1, t / seconds)
		local fall = k * k * k
		a.Position = Vector3.new(at.X, y + D * 0.3 + (1 - fall) * 70, at.Z - (1 - fall) * 26)
		G.ball.Rotation = t * 40
		G.set(k > 0.55 and "brasa" or "terra")
		spot.Size = UDim2.fromScale(0.2 + k * 0.8, 0.2 + k * 0.8)
		spot.BackgroundTransparency = 0.8 - k * 0.35
		if t > nextRing and k < 1 then
			nextRing = t + 0.25
			K.ring(at, radius, FIRE, 0.4, 8)
		end
		if t > seconds then
			local q = (t - seconds) / 0.55
			G.fade(q)
			spot.BackgroundTransparency = 0.45 + q * 0.55
			g.Size = UDim2.fromScale(D * (1 + q * 0.12), D * (1 - q * 0.25))
		end
	end)
	task.delay(seconds, function()
		K.ring(at, radius, WHITE, 0.45, 34)
		K.ring(at, radius * 1.5, FIRE, 0.7, 24)
		crack(at, radius * 2, 2.4)
		rocks(at, 18, radius)
		K.sound(K.BOOM, 0.55, 0.8)
		shake(2.6, 0.6)
		for k = 1, 8 do -- pedacos rolando
			local dir = Vector3.new(math.cos(k * math.pi / 4), 0, math.sin(k * math.pi / 4))
			local ra = K.anchor(at)
			local rg = K.board(ra, 5.4, 5.4)
			local rl = K.pic(rg, "pedra")
			K.run(0.7, { rg, ra }, function(t)
				ra.Position = at + dir * (6 + t * 55) + Vector3.new(0, 1 + math.abs(math.sin(t * 9)) * 2, 0)
				rl.Rotation = (dir.X < 0 and -1 or 1) * t * 800
				rl.ImageTransparency = math.max(0, t - 0.5) * 5
			end)
		end
	end)
end
K.listen("atlas", ON)
