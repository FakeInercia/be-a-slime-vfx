--[[
	EFEITOS DA LEVA 5 (cliente): CARTEIRO (pacote, caixa de correio, avioes), CAMALEAO (lingua, formas) e MARIONETISTA (marionetes, palco)
	Servidor: SlimeLeva5. Folha: slimes/l5_out.py | Tipo: LocalScript | Onde: StarterPlayerScripts
]]
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local K = require(ReplicatedStorage:WaitForChild("SlimeFxKit"))("SlimeLeva5Tela", "rbxassetid://111652242130648", {
	pacote = { 0, 0, 26, 24 }, bomba = { 27, 0, 26, 24 }, caixa = { 54, 0, 30, 44, 31 }, aviao = { 118, 0, 30, 18 }, carimbo = { 150, 0, 34, 34 },
	lingua = { 186, 0, 16, 14 }, escudo = { 0, 46, 28, 32 }, martelo = { 30, 46, 36, 42 }, corte = { 68, 46, 44, 52 }, granada = { 113, 46, 18, 20 },
	cruz = { 132, 46, 48, 22 }, agulha = { 181, 46, 12, 30 }, cortina = { 200, 46, 32, 96 }, mascara = { 0, 92, 26, 28, 27 }, duble = { 56, 102, 32, 32 }, confete = { 92, 102, 10, 10, 11 },
})
local Sheets = require(ReplicatedStorage:WaitForChild("SlimeSheets"))
local player = K.player
local WHITE = Color3.new(1, 1, 1)
local MAIL, GOLD, RED = Color3.fromRGB(110, 170, 255), Color3.fromRGB(255, 214, 80), Color3.fromRGB(255, 70, 90)
local CAMA, STAGE = Color3.fromRGB(90, 240, 180), Color3.fromRGB(255, 90, 110)
local POP, WHOOSH, SLAM, BOOM = "rbxassetid://9126073001", "rbxassetid://129823359634605", K.SLAM, K.BOOM
local folder = workspace:WaitForChild("SlimeLeva5Fx")

local function line(parent, z, color)
	local f = Instance.new("Frame")
	f.AnchorPoint, f.BorderSizePixel, f.BackgroundColor3, f.ZIndex = Vector2.new(0.5, 0), 0, color or Color3.fromRGB(240, 236, 255), z or 2
	f.Parent = parent
	return f
end
local function sparks(at, n, reach, colors, life)
	for i = 1, n do
		local a = i / n * math.pi * 2 + math.random() * 0.4
		local d = Vector3.new(math.cos(a), 0, math.sin(a))
		K.beam(at + d * reach * 0.25 + Vector3.new(0, 0.6, 0), at + d * reach * (0.7 + math.random() * 0.4) + Vector3.new(0, 0.6, 0), 0.7, colors[i % #colors + 1], life or 0.35)
	end
end
-- papeizinhos/serpentina voando
local paper = 0
local function confetti(at, n, reach)
	for _ = 1, n do
		if paper > 50 then return end
		paper += 1
		local a = K.anchor(at)
		local g = K.board(a, 1.1, 1.1)
		local l = K.pic(g, "confete")
		K.cell(l, "confete", math.random(0, 3))
		local ang, far, up, spin = math.random() * 6.28, reach * (0.4 + math.random() * 0.6), 5 + math.random() * 5, math.random(-500, 500)
		K.run(0.9, { g, a }, function(t)
			local k = t / 0.9
			a.Position = at + Vector3.new(math.cos(ang) * far * k, math.sin(k * math.pi) * up, math.sin(ang) * far * k)
			l.Rotation, l.ImageTransparency = spin * t, math.max(0, k - 0.7) / 0.3
		end)
		task.delay(0.9, function() paper -= 1 end)
	end
end
-- objeto voando em arco de a ate b
local function toss(from, to, dur, w, h, build, high)
	local a = K.anchor(from)
	local g = K.board(a, w, h)
	local step = build(g)
	K.run(dur, { g, a }, function(t)
		local k = t / dur
		a.Position = from:Lerp(to, k) + Vector3.new(0, math.sin(k * math.pi) * (high or 7), 0)
		if step then step(t, k) end
	end)
end
local function enemyPic(parent, art, tint)
	local info = Sheets.get(art or "normal_1") or Sheets.get("normal_1")
	local l = Instance.new("ImageLabel")
	l.BackgroundTransparency, l.Size, l.Image, l.ResampleMode = 1, UDim2.fromScale(1, 1), info.image, Enum.ResamplerMode.Pixelated
	l.ImageColor3 = tint or WHITE
	Sheets.frame(l, info, 0, false)
	l.Parent = parent
	return l, info
end

----------------------------------------------------------------
-- PECAS DO SERVIDOR
----------------------------------------------------------------
local goals = {} -- [parte] = icone: a setinha da tela aponta pra elas
local THING = {}
local function goalOf(p, icon)
	if p:GetAttribute("Dono") == player.UserId then
		goals[p] = icon
	end
end
function THING.pacote(p)
	local g = K.board(p, 4.2, 3.9, Vector3.new(0, 0.5, 0))
	local l = K.pic(g, "pacote")
	goalOf(p, "pacote")
	return g, function(t)
		local pop = math.min(1, t / 0.25)
		g.StudsOffset = Vector3.new(0, 0.6 + math.abs(math.sin(t * 4)) * 1.1 + (1 - pop) * 14, 0)
		l.Rotation = math.sin(t * 8) * 4
	end
end
function THING.caixa(p)
	local g = K.board(p, 5, 7.3, Vector3.new(0, 2.6, 0))
	local l = K.pic(g, "caixa")
	if p:GetAttribute("Destino") then
		goalOf(p, "caixa")
	end
	local nextRing = 0
	return g, function(t)
		local open = p:GetAttribute("Aberta")
		K.cell(l, "caixa", open and 1 or 0)
		local pop = math.min(1, t / 0.25)
		l.Size, l.Position = UDim2.fromScale(1, pop), UDim2.fromScale(0.5, 1 - pop / 2)
		l.ImageColor3 = open and Color3.fromRGB(190, 255, 200) or WHITE
		l.Rotation = open and 0 or math.sin(t * 9) * 3
		if t > nextRing and not open then
			nextRing = t + 0.9
			K.ring(p.Position, 5, MAIL, 0.8, 8)
		end
	end
end
function THING.alvo(p)
	local g = K.board(p, 7, 7, Vector3.new(0, 0.5, 0))
	local l = K.pic(g, "carimbo")
	goalOf(p, "caixa")
	return g, function(t)
		local s = 1 + math.max(0, 0.3 - t) * 3 + math.sin(t * 8) * 0.06
		l.Size, l.Rotation = UDim2.fromScale(s, s), t * 40
	end
end
function THING.agulha(p)
	local g = K.board(p, 1.8, 4.5, Vector3.new(0, 3, 0))
	K.pic(g, "agulha")
	local thread = K.anchor(p.Position)
	thread.Material, thread.Color, thread.Transparency = Enum.Material.Neon, Color3.fromRGB(255, 120, 140), 0.1
	p.Destroying:Once(function() thread:Destroy() end)
	return g, function(t)
		g.StudsOffset = Vector3.new(0, 3 + math.max(0, 0.15 - t) * 40, 0)
		local owner = Players:GetPlayerByUserId(p:GetAttribute("Dono") or 0)
		local root = K.rootOf(owner)
		if root and thread.Parent then
			local a, b = root.Position + Vector3.new(0, 1.5, 0), p.Position + Vector3.new(0, 1.5, 0)
			local d = (b - a).Magnitude
			local w = 0.22 + math.max(0, math.sin(t * 18)) * 0.12
			thread.Size = Vector3.new(w, w, d)
			if d > 0.1 then thread.CFrame = CFrame.lookAt((a + b) / 2, b) end
		end
	end
end
-- MARIONETE: o inimigo pendurado pela cruz de madeira, balancando conforme anda
function THING.marionete(p)
	local size, art = p:GetAttribute("Tam") or 3, p:GetAttribute("Art")
	local boss = p:GetAttribute("Chefe")
	local info = Sheets.get(art or "normal_1") or Sheets.get("normal_1")
	local k = size * (boss and 1.6 or 2) / info.body -- studs por pixel (o corpo manda, igual ao inimigo)
	local w, h = info.w * k, info.h * k
	local tall = h * 1.55
	local g = K.board(p, w, tall, Vector3.new(0, tall / 2 - (info.h - info.foot) * k - 1.4, 0))
	local holder = Instance.new("Frame")
	holder.BackgroundTransparency, holder.AnchorPoint, holder.Position, holder.Size = 1, Vector2.new(0.5, 0), UDim2.fromScale(0.5, 0), UDim2.fromScale(1, 1)
	holder.Parent = g
	local topBody = 1 - (info.foot + (info.h - info.foot)) / info.h / 1.55 + (info.foot - info.body) / info.h / 1.55
	local crossW = math.min(0.8, 7 / w)
	local crossH = crossW * w * 22 / 48 / tall
	local cross = K.pic(holder, "cruz", { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.fromScale(0.5, topBody - 0.16 - crossH), Size = UDim2.fromScale(crossW, crossH), ZIndex = 4 })
	local strings = {}
	for i = 1, 4 do
		strings[i] = line(holder, 3)
		strings[i].Size = UDim2.new(0, 2, 0.16 + (i % 3 == 1 and 0.16 or 0.03), 0)
		strings[i].Position = UDim2.fromScale(0.5 + ({ -0.4, -0.17, 0.17, 0.4 })[i] * crossW, topBody - 0.17)
	end
	local body = Instance.new("Frame")
	body.BackgroundTransparency, body.AnchorPoint, body.Position, body.Size = 1, Vector2.new(0.5, 1), UDim2.fromScale(0.5, 1), UDim2.fromScale(1, 1 / 1.55)
	body.Parent = holder
	local pic = enemyPic(body, art, Color3.fromRGB(255, 200, 210))
	local doll
	local last, vel, flip = p.Position, 0, false
	return g, function(t, dt)
		local dx = p.Position.X - last.X
		local speed = (p.Position - last).Magnitude / math.max(dt, 0.001)
		last = p.Position
		vel += (math.clamp(dx / math.max(dt, 0.001), -60, 60) - vel) * math.min(1, dt * 7)
		if math.abs(dx) > 0.03 then flip = dx > 0 end
		body.Rotation = -vel * 0.45 + math.sin(t * 5) * 4 -- pendurada: fica pra tras quando corre
		cross.Rotation = vel * 0.25 + math.sin(t * 7) * 5
		local hit = workspace:GetServerTimeNow() - (p:GetAttribute("Golpe") or 0)
		local punch = hit < 0.16 and math.sin(hit / 0.16 * math.pi) or 0
		body.Position = UDim2.fromScale(0.5 + (flip and 0.12 or -0.12) * punch, 1 - punch * 0.05 - math.abs(math.sin(t * 9)) * 0.02)
		if p:GetAttribute("Duble") and not doll then -- DUBLE: boneco de pano do proprio slime
			pic.Visible = false
			doll = K.pic(body, "duble", { AnchorPoint = Vector2.new(0.5, 1), Position = UDim2.fromScale(0.5, 0.97), Size = UDim2.fromScale(0.72, 0.72 * w / h) })
		end
		if not doll then
			Sheets.frame(pic, info, speed > 1 and math.floor(t * 9) % 4 or 0, flip)
		end
	end
end
K.watch(folder, THING)

----------------------------------------------------------------
-- SETA DA ENTREGA (na borda da tela, quando o destino esta longe)
----------------------------------------------------------------
local hint = Instance.new("Frame")
hint.BackgroundTransparency, hint.AnchorPoint, hint.Size, hint.Visible = 1, Vector2.new(0.5, 0.5), UDim2.fromOffset(74, 74), false
hint.Parent = K.screen
local tip = Instance.new("Frame") -- ponta em pixel
tip.BackgroundTransparency, tip.AnchorPoint, tip.Position, tip.Size = 1, Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.5), UDim2.fromScale(1, 1)
tip.Parent = hint
for i = 0, 4 do
	local f = Instance.new("Frame")
	f.BorderSizePixel, f.BackgroundColor3 = 0, GOLD
	f.AnchorPoint, f.Position, f.Size = Vector2.new(0.5, 0.5), UDim2.new(1, 2 + i * 5, 0.5, 0), UDim2.fromOffset(5, 30 - i * 6)
	f.Parent = tip
end
local hintPic = K.pic(hint, "pacote", { Size = UDim2.fromOffset(46, 42) })
RunService.RenderStepped:Connect(function()
	local cam, root = workspace.CurrentCamera, K.rootOf(player)
	local goal, icon
	for p, kind in goals do
		if not p.Parent then
			goals[p] = nil
		else
			goal, icon = p, kind
		end
	end
	if not goal or not root or player:GetAttribute("Estado") ~= "jogando" then
		hint.Visible = false
		return
	end
	local view = cam.ViewportSize
	local at = cam:WorldToViewportPoint(goal.Position)
	local me = cam:WorldToViewportPoint(root.Position)
	local off = Vector2.new(at.X - me.X, at.Y - me.Y)
	local inside = at.X > 60 and at.X < view.X - 60 and at.Y > 90 and at.Y < view.Y - 60 and at.Z > 0
	hint.Visible = not inside and off.Magnitude > 1
	if hint.Visible then
		local dir = off.Unit
		local rx, ry = view.X / 2 - 80, view.Y / 2 - 120
		local k = math.min(rx / math.max(math.abs(dir.X), 0.001), ry / math.max(math.abs(dir.Y), 0.001))
		hint.Position = UDim2.fromOffset(view.X / 2 + dir.X * k, view.Y / 2 + dir.Y * k)
		tip.Rotation = math.deg(math.atan2(dir.Y, dir.X))
		K.cell(hintPic, icon)
		hintPic.Size = icon == "caixa" and UDim2.fromOffset(32, 47) or UDim2.fromOffset(46, 42)
		local s = 1 + math.sin(os.clock() * 8) * 0.08
		hint.Size = UDim2.fromOffset(74 * s, 74 * s)
	end
end)

----------------------------------------------------------------
-- NO CORPO DO SLIME: encomenda na cabeca, forma do Camaleao, camuflagem
----------------------------------------------------------------
local wear = {} -- [jogador] = { gui, kind, ... }
RunService.RenderStepped:Connect(function()
	local t = os.clock()
	for _, who in Players:GetPlayers() do
		local root = K.rootOf(who)
		local on = root and who:GetAttribute("Estado") == "jogando"
		local pack = on and who:GetAttribute("Encomenda") or nil
		local form = on and who:GetAttribute("SlimeAtual") == "camaleao" and who:GetAttribute("Forma") or nil
		local key = pack or form
		local w = wear[who]
		if w and (w.key ~= key or w.root ~= root) then
			w.gui:Destroy()
			if w.art and w.art.Parent then w.art.Visible = true end
			wear[who], w = nil, nil
		end
		if key and not w then
			w = { key = key, root = root, last = root.Position, born = t }
			if pack then
				w.gui = K.board(root, 3.4, 3.1, Vector3.new(0, 3.6, 0))
				w.pic = K.pic(w.gui, pack)
			else
				local info = Sheets.get(form) or Sheets.get("normal_1")
				local s = 5.4 / info.body
				w.info = info
				w.gui = K.board(root, info.w * s, info.h * s, Vector3.new(0, info.h * s / 2 - (info.h - info.foot) * s - 1.8, 0))
				w.pic = enemyPic(w.gui, form)
				local sprite = root:FindFirstChild("SlimeSprite")
				w.art = sprite and sprite:FindFirstChild("ElementArt", true)
			end
			wear[who] = w
		end
		if w and pack then
			local force = pack == "bomba" and who:GetAttribute("EncomendaForca") or 0
			local s = 1 + force * 0.7
			w.gui.StudsOffset = Vector3.new(0, 3.6 + force * 0.8 + math.abs(math.sin(t * 9)) * 0.35, 0)
			w.pic.Size = UDim2.fromScale(s, s)
			w.pic.Rotation = math.sin(t * (9 + force * 20)) * (3 + force * 7)
			w.pic.ImageColor3 = force > 0.7 and math.floor(t * 5) % 2 == 0 and Color3.fromRGB(255, 150, 130) or WHITE
		elseif w then -- FORMA: o inimigo engolido, com as cores do Camaleao passando pelo corpo
			local d = root.Position - w.last
			w.last = root.Position
			if math.abs(d.X) > 0.02 then w.flip = d.X > 0 end
			w.move = d.Magnitude > 0.01 and t or w.move
			Sheets.frame(w.pic, w.info, t - (w.move or 0) < 0.12 and math.floor(t * 9) % 4 or 0, w.flip == true)
			w.pic.ImageColor3 = Color3.fromHSV((t * 0.12) % 1, 0.42, 1)
			local pop = 1 + math.max(0, 0.25 - (t - w.born)) * 2
			w.pic.Size, w.pic.AnchorPoint, w.pic.Position = UDim2.fromScale(pop, pop), Vector2.new(0.5, 1), UDim2.fromScale(0.5, 1)
			if w.art then w.art.Visible = false end
		end
		-- camuflado: quase some
		local sprite = root and root:FindFirstChild("SlimeSprite")
		local art = sprite and sprite:FindFirstChild("ElementArt", true)
		local hidden = on and who:GetAttribute("Camuflado")
		if hidden and art then
			art.ImageTransparency = 0.72 + math.sin(t * 3) * 0.08
			if w and w.pic and form then w.pic.ImageTransparency = art.ImageTransparency end
			sprite:SetAttribute("Sumido", true)
		elseif sprite and sprite:GetAttribute("Sumido") then
			sprite:SetAttribute("Sumido", nil)
			if art then art.ImageTransparency = 0 end
			if w and w.pic then w.pic.ImageTransparency = 0 end
		end
	end
	for who, w in wear do
		if not who.Parent then
			w.gui:Destroy()
			wear[who] = nil
		end
	end
end)

----------------------------------------------------------------
-- AVISOS
----------------------------------------------------------------
local ON = {}
-- CARTEIRO
function ON.chegou(who)
	if who == player then
		K.sound("rbxassetid://87058958593472", 1.7, 0.35)
		K.shout("CHEGOU ENCOMENDA!", GOLD, 28, 0.24)
	end
end
function ON.pegou(who)
	if who == player then
		K.sound(POP, 1.2, 0.4)
		K.shout("CORRE PRO ENDEREÇO!", MAIL, 32, 0.24)
	end
end
function ON.entregue(who, at, seq)
	K.ring(at, 13, MAIL, 0.5, 14)
	sparks(at, 14, 13, { MAIL, WHITE, GOLD })
	confetti(at, 14, 9)
	local a = K.anchor(at + Vector3.new(0, 5, 0))
	local g = K.board(a, 9, 9)
	local l = K.pic(g, "carimbo", { ImageColor3 = Color3.fromRGB(150, 255, 170) })
	K.run(0.8, { g, a }, function(t, left)
		local s = 1 + math.max(0, 0.15 - t) * 10
		l.Size, l.Rotation, l.ImageTransparency = UDim2.fromScale(s, s), -14, 1 - math.min(1, left / 0.25)
	end)
	K.sound(SLAM, 1.3, 0.5)
	if who == player then
		K.sound("rbxassetid://87058958593472", 1 + seq * 0.07, 0.5)
		K.shout(seq >= 10 and "CARTEIRO LENDÁRIO!" or "ENTREGUE! x" .. seq, seq >= 5 and GOLD or MAIL, 34 + math.min(seq, 10), 0.24)
	end
end
function ON.atrasou(who)
	if who == player then
		K.sound(SLAM, 0.6, 0.4)
		K.shout("ATRASOU!", RED, 32, 0.24)
	end
end
function ON.joga(from, to, dur, k)
	K.sound(WHOOSH, 0.9, 0.4)
	toss(from, to, dur, 3.4 + k * 2.4, 3.1 + k * 2.2, function(g)
		local l = K.pic(g, "bomba")
		return function(t) l.Rotation = t * 900 end
	end, 9)
end
function ON.estouro(at, radius)
	K.ring(at, radius, Color3.fromRGB(255, 150, 60), 0.4, 18)
	sparks(at, 16, radius, { Color3.fromRGB(255, 130, 50), GOLD, WHITE })
	confetti(at, 8, radius * 0.7)
	K.sound(BOOM, 1.15, math.min(0.8, 0.3 + radius * 0.03), 0.08)
end
function ON.rota(a, b)
	local up = Vector3.new(0, 1, 0)
	local d = b - a
	local prev = a + up
	for i = 1, 7 do -- raio quebrado em degraus
		local goal = a + d * (i / 7) + up + (i < 7 and Vector3.new(math.random(-15, 15) / 10, 0, math.random(-15, 15) / 10) or Vector3.zero)
		K.beam(prev, goal, 1.1, i % 2 == 0 and WHITE or GOLD, 0.6)
		prev = goal
	end
	K.sound("rbxassetid://115842676995967", 1.3, 0.35)
end
function ON.pula(a, b)
	toss(a, b, 0.3, 3, 2.8, function(g)
		K.pic(g, "pacote")
	end, 6)
end
function ON.aviao(from, to, dur, radius)
	local side = Vector3.new(math.random(-14, 14), 0, 0)
	local start = from + Vector3.new(0, 16, 14) + side
	local a = K.anchor(start)
	local g = K.board(a, 5.4, 3.2)
	local l = K.pic(g, "aviao")
	local flip = to.X < start.X
	K.cell(l, "aviao", 0, flip)
	K.run(dur + 0.25, { g, a }, function(t)
		local k = math.min(1, t / dur)
		a.Position = start:Lerp(to, k * k) + Vector3.new(0, 0, math.sin(k * 6) * 1.5)
		local drop = math.deg(math.atan2(math.abs(to.Z - start.Z) + 10, math.max(6, math.abs(to.X - start.X))))
		l.Rotation = (flip and -1 or 1) * drop * k * 0.8
		l.ImageTransparency = t > dur and (t - dur) / 0.25 or 0
	end)
	task.delay(dur, function()
		K.ring(to, radius, MAIL, 0.35, 10)
		sparks(to, 7, radius, { MAIL, WHITE }, 0.28)
		confetti(to, 2, radius)
		K.sound(BOOM, 1.7, 0.22, 0.09)
	end)
end
-- CAMALEAO
local function tongue(who, to, art, back)
	local root = K.rootOf(who)
	if not root then return end
	local a = K.anchor(root.Position)
	local g = K.board(a, 2.2, 1.9)
	K.pic(g, "lingua")
	local body, shade = K.anchor(root.Position), K.anchor(root.Position)
	body.Material, body.Color, body.Transparency = Enum.Material.Neon, Color3.fromRGB(255, 70, 110), 0
	shade.Material, shade.Color, shade.Transparency = Enum.Material.SmoothPlastic, Color3.fromRGB(92, 8, 32), 0
	local food
	if art then
		food = K.anchor(to)
		local fg = K.board(food, 5.5, 5.4)
		enemyPic(fg, art)
		food.Destroying:Once(function() fg:Destroy() end)
	end
	local out, total = 0.09, back or 0.24
	K.run(total, { g, a, body, shade, food }, function(t)
		if not root.Parent then return false end
		local k = t < out and t / out or 1 - (t - out) / (total - out)
		local mouth = root.Position + Vector3.new(0, 0.4, 0)
		local tipAt = mouth:Lerp(Vector3.new(to.X, mouth.Y, to.Z), k)
		a.Position = tipAt + Vector3.new(0, 0.3, 0)
		local d = (tipAt - mouth).Magnitude
		if d > 0.2 then
			local cf = CFrame.lookAt((tipAt + mouth) / 2, tipAt)
			body.Size, body.CFrame = Vector3.new(0.75, 0.3, d), cf
			shade.Size, shade.CFrame = Vector3.new(1.15, 0.2, d), cf - Vector3.new(0, 0.2, 0)
		end
		if food then
			food.Position = t < out and to or tipAt
		end
	end)
end
function ON.lingua(who, to, art)
	tongue(who, to, art, art and 0.32 or 0.22)
	K.sound(POP, art and 0.8 or 1.6, art and 0.45 or 0.12, 0.08)
end
function ON.virou(who, name)
	local root = K.rootOf(who)
	if not root then return end
	for k = 1, 12 do
		local a = k * math.pi / 6
		K.beam(root.Position + Vector3.new(math.cos(a) * 2, 0, math.sin(a) * 2), root.Position + Vector3.new(math.cos(a) * 7, 0, math.sin(a) * 7), 0.7, Color3.fromHSV(k / 12, 0.7, 1), 0.35)
	end
	if who == player then
		K.sound("rbxassetid://87058958593472", 1.5, 0.3)
		K.shout("VIROU " .. name .. "!", CAMA, 30, 0.24)
	end
end
function ON.golpe(who, kind, at, dir, size)
	local ang = math.deg(math.atan2(dir.Z, dir.X))
	if kind == "martelo" then
		local a = K.anchor(at)
		local g = K.board(a, 6.4, 7.5, Vector3.new(0, 4, 0))
		local l = K.pic(g, "martelo")
		K.run(0.36, { g, a }, function(t)
			local k = math.min(1, t / 0.16)
			g.StudsOffset = Vector3.new(0, 10 - 8 * k * k, 0)
			l.Rotation = (dir.X < 0 and -1 or 1) * (-70 + 250 * k)
			l.ImageTransparency = math.max(0, t - 0.26) * 10
		end)
		task.delay(0.16, function()
			K.ring(at, size, CAMA, 0.3, 14)
			sparks(at, 8, size, { CAMA, WHITE }, 0.25)
			K.sound(SLAM, 1, 0.35, 0.08)
		end)
		return
	end
	local a = K.anchor(at + dir * size * 0.45)
	local g = K.board(a, kind == "corte" and size * 0.95 or 5, kind == "corte" and size * 1.1 or 5.7)
	local l = K.pic(g, kind, { Rotation = kind == "corte" and ang or 0 })
	K.run(0.2, { g, a }, function(t)
		local k = t / 0.2
		a.Position = at + dir * size * (0.35 + 0.35 * k)
		l.ImageTransparency = math.max(0, k - 0.5) * 2
	end)
	K.sound(kind == "corte" and K.SLASH or SLAM, kind == "corte" and 1.3 or 1.6, 0.14, 0.08)
end
function ON.granada(from, to, dur, radius)
	toss(from, to, dur, 2.7, 3, function(g)
		local l = K.pic(g, "granada")
		return function(t) l.Rotation = t * 700 end
	end, 7)
	task.delay(dur, function()
		K.ring(to, radius, Color3.fromRGB(255, 160, 70), 0.3, 12)
		sparks(to, 8, radius, { Color3.fromRGB(255, 130, 50), GOLD }, 0.25)
		K.sound(BOOM, 1.6, 0.25, 0.08)
	end)
end
function ON.bote(who, at, radius)
	K.ring(at, radius, CAMA, 0.4, 20)
	for k = 1, 20 do
		local a = k * math.pi / 10
		K.beam(at + Vector3.new(math.cos(a) * 3, 0.5, math.sin(a) * 3), at + Vector3.new(math.cos(a) * radius, 0.5, math.sin(a) * radius), 0.9, Color3.fromHSV(k / 20, 0.65, 1), 0.4)
	end
	K.sound(BOOM, 1.2, 0.5)
	if who == player then K.shout("EMBOSCADA!", CAMA, 34, 0.24) end
end
function ON.cospe(who, to, art, dur, radius)
	local root = K.rootOf(who)
	if not root then return end
	K.sound(POP, 0.7, 0.35, 0.03)
	toss(root.Position, to, dur, 5.5, 5.4, function(g)
		local l = enemyPic(g, art, Color3.fromRGB(190, 255, 215))
		return function(t) l.Rotation = t * 1100 end
	end, 6)
	task.delay(dur, function()
		K.ring(to, radius, CAMA, 0.3, 12)
		sparks(to, 8, radius, { CAMA, Color3.fromRGB(255, 120, 200) }, 0.28)
		K.sound(BOOM, 1.4, 0.3, 0.05)
	end)
end
-- MARIONETISTA
function ON.prende(who, at)
	for k = -1, 1 do
		K.beam(at + Vector3.new(k * 1.4, 26, 0), at + Vector3.new(k * 0.9, 1, 0), 0.25, Color3.fromRGB(245, 240, 255), 0.5)
	end
	K.ring(at, 5, STAGE, 0.4, 8)
	if who == player then K.sound("rbxassetid://87058958593472", 0.8, 0.3) end
end
function ON.quebra(at, radius)
	K.ring(at, radius, STAGE, 0.4, 14)
	sparks(at, 10, radius, { STAGE, GOLD, WHITE })
	confetti(at, 8, radius)
	K.sound(SLAM, 0.8, 0.45, 0.08)
end
function ON.elenco(who)
	if who == player then
		K.sound("rbxassetid://87058958593472", 1.2, 0.5)
		K.shout("MAIS UMA MARIONETE NO ELENCO!", GOLD, 30, 0.24)
	end
end
function ON.puxao(who, at)
	K.ring(at, 12, STAGE, 0.35, 16)
	K.sound(WHOOSH, 0.7, 0.5)
	task.delay(0.12, function()
		sparks(at, 14, 9, { STAGE, WHITE })
		K.sound(BOOM, 1.1, 0.5)
	end)
end
function ON.troca(who, a, b)
	K.beam(a + Vector3.new(0, 1, 0), b + Vector3.new(0, 1, 0), 1.2, STAGE, 0.4)
	K.ring(a, 10, STAGE, 0.4, 16)
	sparks(a, 12, 10, { STAGE, GOLD })
	confetti(a, 6, 8)
	K.sound(WHOOSH, 1.3, 0.4)
end
function ON.duble(who, at)
	K.ring(at, 4, STAGE, 0.25, 8)
	K.sound(SLAM, 1.7, 0.2, 0.1)
end
-- GRANDE ESPETACULO: cortinas dos lados, mascaras e holofote; no fim, tudo cai
local function curtains(seconds)
	local gui = Instance.new("ScreenGui")
	gui.Name, gui.IgnoreGuiInset, gui.ResetOnSpawn, gui.DisplayOrder = "SlimePalco", true, false, -3
	gui.Parent = player.PlayerGui
	local view = workspace.CurrentCamera.ViewportSize
	local H = view.Y * 1.02
	local W = H / 3
	local cols = {}
	local perSide = math.ceil(view.X / 2 / (W * 0.92)) + 1
	for side = -1, 1, 2 do
		for i = 0, perSide - 1 do
			local l = K.pic(gui, "cortina", { AnchorPoint = Vector2.new(0.5, 0), Size = UDim2.fromOffset(W + 2, H), ZIndex = 5 })
			table.insert(cols, { l = l, side = side, i = i })
		end
	end
	local valance = {}
	for i = 0, math.ceil(view.X / (view.Y * 0.16)) do
		valance[i + 1] = K.pic(gui, "cortina", { AnchorPoint = Vector2.new(0, 0), Position = UDim2.fromOffset(i * view.Y * 0.16, -view.Y * 0.34), Size = UDim2.fromOffset(view.Y * 0.16 + 2, view.Y * 0.48), ZIndex = 6 })
	end
	local masks = {}
	for k = 0, 1 do
		masks[k + 1] = K.pic(gui, "mascara", { Size = UDim2.fromOffset(view.Y * 0.11, view.Y * 0.118), Position = UDim2.new(0.5, (k * 2 - 1) * view.Y * 0.07, 0, view.Y * 0.1), ZIndex = 7 })
		K.cell(masks[k + 1], "mascara", k)
	end
	local total = seconds + 0.9
	K.run(total, { gui }, function(t, left)
		-- abre: 0 = fechada no meio, 1 = so nas beiradas
		local open = math.clamp((t - 0.35) / 0.5, 0, 1)
		open = 1 - (1 - open) ^ 3
		if left < 0.75 then -- fecha e sobe
			open = math.max(0, (left - 0.45) / 0.3)
		end
		local lift = left < 0.3 and (1 - left / 0.3) or math.max(0, 1 - t / 0.2)
		local squeeze = 1 - open * 0.72
		for _, c in cols do
			local x = view.X / 2 + c.side * (view.X / 2 - (c.i + 0.5) * W * 0.92 * squeeze + W * 0.2 * open)
			c.l.Position = UDim2.fromOffset(x + math.sin(t * 2 + c.i) * 4, -lift * H * 1.1)
		end
		for i, v in valance do
			v.Position = UDim2.fromOffset((i - 1) * view.Y * 0.16, -view.Y * 0.34 - lift * view.Y * 0.3 + math.sin(t * 2.4 + i) * 3)
		end
		for k, m in masks do
			m.Rotation = math.sin(t * 3 + k * 2) * 12
			m.Position = UDim2.new(0.5, (k * 2 - 3) * view.Y * 0.07, 0, view.Y * 0.1 - lift * view.Y * 0.3)
		end
	end)
end
local function stageStrings(who, seconds) -- fios caindo do ceu em quem esta na luta
	local mobs = workspace:FindFirstChild("Mobs")
	local n = 0
	K.run(seconds, {}, function(t)
		if t < n * 0.09 or not mobs then return end
		n += 1
		local root = K.rootOf(who)
		if not root then return false end
		local list = {}
		for _, p in mobs:GetChildren() do
			if p:IsA("BasePart") and p:GetAttribute("Art") and (p.Position - root.Position).Magnitude < 46 then
				table.insert(list, p)
			end
		end
		for _ = 1, math.min(3, #list) do
			local at = list[math.random(#list)].Position
			K.beam(at + Vector3.new(0, 24, 0), at + Vector3.new(0, 1, 0), 0.2, Color3.fromRGB(245, 240, 255), 0.4)
		end
	end)
end
function ON.palco(who, seconds)
	if not K.light(who.UserId) then
		stageStrings(who, seconds)
	end
	if who == player then
		curtains(seconds)
		K.sound("rbxassetid://87058958593472", 0.7, 0.6)
		task.delay(0.5, function() K.shout("QUE COMECE O ESPETÁCULO!", GOLD, 36, 0.34, 1.1) end)
	end
end
function ON.fim(who, at, radius)
	K.ring(at, radius, GOLD, 0.7, 26)
	for k = 1, 22 do
		local a, r = math.random() * 6.28, math.random() * radius * 0.8
		local p = at + Vector3.new(math.cos(a) * r, 0, math.sin(a) * r)
		K.beam(p + Vector3.new(0, 14, 0), p, 0.5, k % 2 == 0 and WHITE or STAGE, 0.35)
	end
	confetti(at, 26, 26)
	K.sound(BOOM, 0.8, 0.8)
	if who == player then K.shout("FIM!", STAGE, 64, 0.4, 0.9) end
end
K.listen("leva5", ON)
