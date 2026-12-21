-- copia parcial: a versao final esta no Studio (StarterPlayerScripts.Slimeheroi)
--[[
	O HEROI LENDARIO (lado do cliente): cena de entrada, troca de fase e o desenho das habilidades.
	O servidor (SlimeHeroi) manda SlimeFx "heroi", nome, ...
	Folha de efeitos: espada celestial, garra do abismo, projeteis, fenda e raio.
	Tipo: LocalScript | Onde: StarterPlayerScripts
]]
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Lighting = game:GetService("Lighting")
local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local fxEvent = ReplicatedStorage:WaitForChild("SlimeFx")

local FX = "rbxassetid://75602392439645"
local RECT = {
	espada1 = { 0, 0, 204, 204 }, espada2 = { 204, 0, 204, 204 },
	garra1 = { 408, 0, 204, 204 }, garra2 = { 612, 0, 204, 204 }, garra3 = { 816, 0, 204, 204 }, garra4 = { 0, 204, 204, 204 },
	hespada = { 220, 210, 64, 128 }, hpena = { 290, 210, 64, 128 }, hpodre = { 360, 210, 128, 128 },
	fenda0 = { 0, 420, 816, 100 }, fenda1 = { 0, 530, 816, 100 }, raio0 = { 0, 640, 816, 100 }, raio1 = { 0, 750, 816, 100 },
}
local AZUL, OURO, PODRE = Color3.fromRGB(110, 210, 255), Color3.fromRGB(255, 226, 120), Color3.fromRGB(255, 56, 200)
local FONT = Enum.Font.Arcade
task.spawn(function()
	pcall(function()
		game:GetService("ContentProvider"):PreloadAsync({ FX })
	end)
end)

local function rect(image, key)
	local r = RECT[key]
	image.ImageRectOffset, image.ImageRectSize = Vector2.new(r[1], r[2]), Vector2.new(r[3], r[4])
end
local function picture(parent, key)
	local image = Instance.new("ImageLabel")
	image.BackgroundTransparency = 1
	image.Size = UDim2.fromScale(1, 1)
	image.Image = FX
	image.ResampleMode = Enum.ResamplerMode.Pixelated
	rect(image, key)
	image.Parent = parent
	return image
end
local function tween(object, time, props, style)
	local t = TweenService:Create(object, TweenInfo.new(time, style or Enum.EasingStyle.Quad), props)
	t:Play()
	return t
end
-- peca invisivel com o desenho deitado no chao. O topo do desenho aponta pra frente da peca (LookVector)
local function flat(part, key)
	part.LocalTransparencyModifier = 1
	local gui = Instance.new("SurfaceGui")
	gui.Name = "Desenho"
	gui.Face = Enum.NormalId.Top
	gui.LightInfluence = 0
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 14
	gui.ZOffset = 3
	gui.Adornee = part
	local image = picture(gui, key)
	gui.Parent = part
	return image
end
local function ghost(size, cf)
	local part = Instance.new("Part")
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch = true, false, false, false
	part.Transparency = 1
	part.Size = size
	part.CFrame = cf
	part.Parent = workspace
	return part
end
-- faixa deitada: comeco em "from", vai na direcao dir (o desenho e horizontal: X da peca = comprimento)
local function lineCF(from, dir, length)
	local mid = from + dir * length / 2 + Vector3.new(0, 0.35, 0)
	return CFrame.lookAt(mid, mid + dir)
end
-- desenho em pe, com os pes no ponto
local function stand(position, key, studs)
	local anchor = ghost(Vector3.new(1, 1, 1), CFrame.new(position))
	local gui = Instance.new("BillboardGui")
	gui.Size = UDim2.fromScale(studs, studs)
	gui.LightInfluence = 0
	gui.ClipsDescendants = false
	gui.Adornee = anchor
	gui.StudsOffset = Vector3.new(0, studs / 2, 0)
	local image = picture(gui, key)
	gui.Parent = anchor
	return anchor, gui, image
end

----------------------------------------------------------------
-- PROJETEIS (atributo Fx)
----------------------------------------------------------------
local mobs = workspace:WaitForChild("Mobs")
local heroes = {} -- [parte do boss] = { angulo mostrado, raios }
local function watch(part)
	if not part:IsA("BasePart") then
		return
	end
	local key = part:GetAttribute("Fx")
	if key == "hespada" or key == "hpena" or key == "hpodre" then
		if not part:FindFirstChild("Desenho") then
			flat(part, key)
		end
	elseif string.sub(part:GetAttribute("Art") or "", 1, 10) == "boss_heroi" then
		heroes[part] = heroes[part] or {}
	end
end
mobs.ChildAdded:Connect(function(part) task.defer(watch, part) end)
for _, part in mobs:GetChildren() do task.spawn(watch, part) end

-- JULGAMENTO: raios girando (atributos Raio = angulo, RaioN = quantos)
local function dropBeams(state)
	for _, b in state.beams or {} do
		b.part:Destroy()
	end
	state.beams, state.angle = nil, nil
end
RunService.RenderStepped:Connect(function(dt)
	for part, state in heroes do
		if not part.Parent then
			dropBeams(state)
			heroes[part] = nil
			continue
		end
		local goal = part:GetAttribute("Raio")
		if not goal then
			if state.beams then dropBeams(state) end
			continue
		end
		local n, L = part:GetAttribute("RaioN") or 3, 100
		if not state.beams then
			state.beams, state.angle, state.born = {}, goal, os.clock()
			for i = 1, n do
				local p = ghost(Vector3.new(12, 0.2, L), CFrame.new(part.Position))
				state.beams[i] = { part = p, image = flat(p, "raio0") }
			end
		end
		state.angle += (goal - state.angle) * math.min(1, dt * 18)
		local floor = Vector3.new(part.Position.X, part.Position.Y - part.Size.Y / 2 + 1, part.Position.Z)
		local width = 12 * math.min(1, (os.clock() - state.born) / 0.15) * (1 + math.sin(os.clock() * 30) * 0.08)
		for i, b in state.beams do
			local a = state.angle + i * math.pi * 2 / n
			b.part.Size = Vector3.new(width, 0.2, L)
			b.part.CFrame = lineCF(floor, Vector3.new(math.cos(a), 0, math.sin(a)), L)
			rect(b.image, math.floor(os.clock() * 16) % 2 == 0 and "raio0" or "raio1")
		end
	end
end)

----------------------------------------------------------------
-- CENA: camera, barras de cinema, textos
----------------------------------------------------------------
local cam = { weight = 0, goal = 0, part = nil }
RunService:BindToRenderStep("HeroiCam", Enum.RenderPriority.Camera.Value + 2, function(dt)
	cam.weight += (cam.goal - cam.weight) * math.min(1, dt * 3.2)
	if cam.part and cam.part.Parent then
		cam.pos = cam.part.Position
	elseif cam.goal > 0 then
		cam.goal = 0
	end
	if cam.weight < 0.004 or not cam.pos then
		return
	end
	local camera = workspace.CurrentCamera
	local shake = player:GetAttribute("ShakeVec") or Vector3.zero
	local focus = cam.pos + Vector3.new(0, 3, 0)
	camera.CFrame = camera.CFrame:Lerp(CFrame.lookAt(focus + Vector3.new(0, 30, 34) * (cam.zoom or 1) + shake, focus), cam.weight)
end)

local gui = Instance.new("ScreenGui")
gui.Name = "SlimeHeroiCena"
gui.IgnoreGuiInset = true
gui.ResetOnSpawn = false
gui.DisplayOrder = 40
gui.Parent = playerGui
local function box(props)
	local f = Instance.new("Frame")
	f.BorderSizePixel = 0
	for k, v in props do f[k] = v end
	f.Parent = props.Parent or gui
	return f
end
local top = box({ Size = UDim2.fromScale(1, 0.13), Position = UDim2.fromScale(0, -0.14), BackgroundColor3 = Color3.new(0, 0, 0) })
local bottom = box({ Size = UDim2.fromScale(1, 0.13), Position = UDim2.fromScale(0, 1.01), BackgroundColor3 = Color3.new(0, 0, 0) })
local flash = box({ Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(1, 1, 1), BackgroundTransparency = 1, ZIndex = 9 })
local grade = Instance.new("ColorCorrectionEffect")
grade.Name = "HeroiCor"
grade.Parent = Lighting
local function bars(on)
	tween(top, 0.5, { Position = UDim2.fromScale(0, on and 0 or -0.14) })
	tween(bottom, 0.5, { Position = UDim2.fromScale(0, on and 0.87 or 1.01) })
	local hud = playerGui:FindFirstChild("SlimeHUD") -- some com a HUD durante a cena
	if hud then
		local state = player:GetAttribute("Estado")
		hud.Enabled = not on and (state == "jogando" or state == "fim")
	end
end
local function blink(color, power, time)
	flash.BackgroundColor3 = color
	flash.BackgroundTransparency = 1 - power
	tween(flash, time, { BackgroundTransparency = 1 })
end
local function mood(sat, bright, tint, time)
	tween(grade, time, { Saturation = sat, Brightness = bright, TintColor = tint })
end
local function title(text, sub, color, hold)
	local holder = box({ Size = UDim2.fromScale(0.9, 0.24), AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.74), BackgroundTransparency = 1, ZIndex = 6 })
	local parts = {}
	for i, info in { { text, 0.62, 0 }, { sub, 0.26, 0.68 } } do
		local l = Instance.new("TextLabel")
		l.BackgroundTransparency = 1
		l.Size = UDim2.fromScale(1, info[2])
		l.Position = UDim2.fromScale(i == 1 and -0.06 or 0.06, info[3])
		l.Font = FONT
		l.TextScaled = true
		l.Text = info[1]
		l.TextColor3 = i == 1 and color or Color3.new(1, 1, 1)
		l.TextTransparency = 1
		l.ZIndex = 6
		local s = Instance.new("UIStroke")
		s.Thickness = i == 1 and 5 or 3
		s.Color = Color3.fromRGB(14, 10, 26)
		s.Transparency = 1
		s.Parent = l
		l.Parent = holder
		tween(l, 0.35, { TextTransparency = 0, Position = UDim2.fromScale(0, info[3]) })
		tween(s, 0.35, { Transparency = 0 })
		table.insert(parts, { l, s })
	end
	task.delay(hold, function()
		for _, p in parts do
			tween(p[1], 0.4, { TextTransparency = 1 })
			tween(p[2], 0.4, { Transparency = 1 })
		end
		Debris:AddItem(holder, 0.5)
	end)
end
-- A TELA RACHA: linhas quebradas saindo do golpe
local function crackScreen(color)
	local size = workspace.CurrentCamera.ViewportSize
	local origin = size * Vector2.new(0.5, 0.52)
	local holder = box({ Size = UDim2.fromScale(1, 1), BackgroundTransparency = 1, ZIndex = 7 })
	local rng = Random.new()
	local function branch(from, angle, steps, thick, delay)
		for i = 1, steps do
			angle += rng:NextNumber(-0.42, 0.42)
			local len = rng:NextNumber(0.07, 0.15) * size.Y
			local to = from + Vector2.new(math.cos(angle), math.sin(angle)) * len
			local mid, w = (from + to) / 2, math.max(2, thick * (1 - i / (steps + 2)))
			local at = delay + i * 0.022
			for layer = 1, 2 do
				local f = box({ Parent = holder, AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(mid.X, mid.Y), Size = UDim2.fromOffset(len + 3, layer == 1 and w + 6 or w),
					Rotation = math.deg(angle), BackgroundColor3 = layer == 1 and Color3.fromRGB(14, 12, 34) or (w > 6 and Color3.new(1, 1, 1) or color), ZIndex = 6 + layer, Visible = false })
				task.delay(at, function() f.Visible = true end)
				task.delay(0.95 + rng:NextNumber() * 0.3, function() tween(f, 0.35, { BackgroundTransparency = 1, Position = UDim2.fromOffset(mid.X, mid.Y + 60) }) end)
			end
			if rng:NextNumber() < 0.3 and steps > 4 then
				branch(to, angle + rng:NextNumber(0.5, 1) * (rng:NextNumber() < 0.5 and -1 or 1), 3, thick * 0.5, at)
			end
			from = to
		end
	end
	for i = 1, 9 do
		branch(origin, i / 9 * math.pi * 2 + rng:NextNumber(-0.2, 0.2), 9, 13, 0)
	end
	Debris:AddItem(holder, 2)
end
-- blocos de "bug" subindo do boss (fase 3 e Carregar Save)
local function glitch(part, seconds, colors)
	local stop = os.clock() + seconds
	local board = Instance.new("BillboardGui")
	board.Size = UDim2.fromScale(30, 34)
	board.StudsOffset = Vector3.new(0, 8, 0)
	board.LightInfluence = 0
	board.AlwaysOnTop = true
	board.Adornee = part
	board.Parent = playerGui
	Debris:AddItem(board, seconds + 1)
	task.spawn(function()
		while os.clock() < stop and part.Parent do
			for _ = 1, 3 do
				local s = math.random(2, 7) / 100
				local f = box({ Parent = board, Size = UDim2.fromScale(s * (math.random() < 0.3 and 3 or 1), s), Position = UDim2.fromScale(math.random(), 0.3 + math.random() * 0.7), BackgroundColor3 = colors[math.random(#colors)] })
				tween(f, 0.5, { Position = f.Position - UDim2.fromScale(0, 0.35), BackgroundTransparency = 1 }, Enum.EasingStyle.Linear)
				Debris:AddItem(f, 0.55)
			end
			task.wait(0.04)
		end
	end)
end
-- coluna de luz em cima do boss
local function pillar(part, color, seconds)
	local p = ghost(Vector3.new(1, 90, 1), CFrame.new(part.Position + Vector3.new(0, 38, 0)))
	p.Transparency, p.Material, p.Color = 0.25, Enum.Material.Neon, color
	tween(p, 0.35, { Size = Vector3.new(16, 90, 16) }, Enum.EasingStyle.Back)
	task.delay(seconds, function()
		tween(p, 0.35, { Size = Vector3.new(0.3, 90, 0.3), Transparency = 1 })
		Debris:AddItem(p, 0.4)
	end)
end

local WHITE = Color3.new(1, 1, 1)
local GLITCH = { PODRE, Color3.fromRGB(120, 255, 180), WHITE, Color3.fromRGB(20, 10, 30) }
local ON = {}
function ON.entrada(part)
	cam.part, cam.goal, cam.zoom = part, 0.96, 1.15
	bars(true)
	mood(-0.55, -0.06, Color3.fromRGB(190, 205, 255), 0.8)
end
function ON.nome(part)
	cam.part, cam.zoom = part, 0.85
	title("O HERÓI LENDÁRIO", "O ÚLTIMO CHEFE DA HISTÓRIA É VOCÊ", AZUL, 2.6)
end
function ON.racha()
	blink(WHITE, 1, 0.45)
	crackScreen(AZUL)
	mood(0.15, 0.04, WHITE, 0.2)
end
function ON.fim()
	cam.goal = 0
	bars(false)
	mood(0, 0, WHITE, 0.6)
end
function ON.fase(part, n)
	cam.part, cam.goal, cam.zoom = part, 0.9, 0.95
	bars(true)
	if n == 2 then
		mood(0.1, 0.05, Color3.fromRGB(255, 244, 210), 0.5)
		task.delay(0.5, pillar, part, OURO, 1.3)
	else
		mood(-0.35, -0.08, Color3.fromRGB(230, 170, 255), 0.5)
		glitch(part, 2.6, GLITCH)
	end
	task.delay(1.45, function()
		blink(n == 2 and OURO or PODRE, 0.95, 0.5)
		if n == 3 then crackScreen(PODRE) end
		title(n == 2 and "O ESCOLHIDO" or "O CORROMPIDO", n == 2 and "OS DEUSES DERAM ASAS A ELE" or "MIL SLIMES MORTOS VIVEM DENTRO DELE", n == 2 and OURO or PODRE, 1.5)
	end)
	task.delay(3.1, ON.fim)
end
function ON.save(part, seconds)
	glitch(part, seconds, GLITCH)
end
function ON.corte(spot, r, style) -- anel de corte: 2 crescentes girando no chao
	for k = 0, 1 do
		local p = ghost(Vector3.new(r * 1.5, 0.2, r * 1.5), CFrame.new(spot + Vector3.new(0, 0.5 + k * 0.1, 0)) * CFrame.Angles(0, math.random() * 6 + k * math.pi, 0))
		local image = flat(p, "hpodre")
		if style <= 3 then
			image.ImageColor3 = Color3.fromRGB(120, 255, 255) -- (tinge de azul na fase 1)
		end
		tween(p, 0.28, { Size = Vector3.new(r * 2.2, 0.2, r * 2.2), CFrame = p.CFrame * CFrame.Angles(0, -2.2, 0) })
		tween(image, 0.34, { ImageTransparency = 1 })
		Debris:AddItem(p, 0.4)
	end
end
function ON.fenda(from, dir, length, width, seconds, kind)
	local p = ghost(Vector3.new(width, 0.2, 2), lineCF(from, dir, 2))
	local image = flat(p, kind == 1 and "fenda1" or "fenda0")
	tween(p, 0.12, { Size = Vector3.new(width, 0.2, length), CFrame = lineCF(from, dir, length) })
	blink(WHITE, 0.35, 0.25)
	task.delay(seconds, function()
		tween(image, 0.4, { ImageTransparency = 1 })
		Debris:AddItem(p, 0.45)
	end)
end
function ON.espada(spot) -- cai do ceu em 0,22s e finca
	local anchor, board, image = stand(spot, "espada1", 22)
	board.StudsOffset = Vector3.new(0, 50, 0)
	tween(board, 0.22, { StudsOffset = Vector3.new(0, 10, 0) }, Enum.EasingStyle.Linear)
	task.delay(0.22, rect, image, "espada2")
	task.delay(0.6, function() tween(image, 0.25, { ImageTransparency = 1 }) end)
	Debris:AddItem(anchor, 0.9)
end
function ON.garra(spot, r)
	local anchor, _, image = stand(spot, "garra1", r * 2.7)
	for i, at in { 0.05, 0.12, 0.42 } do
		task.delay(at, rect, image, "garra" .. (i + 1))
	end
	task.delay(0.52, function() tween(image, 0.18, { ImageTransparency = 1 }) end)
	Debris:AddItem(anchor, 0.75)
end
fxEvent.OnClientEvent:Connect(function(kind, name, ...)
	if kind == "heroi" and ON[name] then
		ON[name](...)
	end
end)
-- saiu da partida no meio da cena: volta tudo ao normal
player:GetAttributeChangedSignal("Estado"):Connect(function()
	if player:GetAttribute("Estado") ~= "jogando" and (cam.goal > 0 or cam.weight > 0.01) then
		cam.goal, cam.weight = 0, 0
		bars(false)
		mood(0, 0, WHITE, 0.1)
	end
end)
