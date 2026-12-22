--[[
	EVENTOS ALEATORIOS (cliente): altar, mercador, alvo da cacada, seta na borda da tela, contador e a descida da Deusa Slime.
	O servidor e o SlimeEventos. Folha: eventos/folha.py
	Tipo: LocalScript | Onde: StarterPlayerScripts
]]
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Debris = game:GetService("Debris")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Folha = require(ReplicatedStorage:WaitForChild("SlimeFolhaEventos"))
local player = Players.LocalPlayer
local folder = workspace:WaitForChild("SlimeEventosFx")
local FONT = Enum.Font.Arcade

local screen = Instance.new("ScreenGui")
screen.Name, screen.IgnoreGuiInset, screen.ResetOnSpawn, screen.DisplayOrder = "SlimeEventosHud", true, false, 2
screen.Parent = player:WaitForChild("PlayerGui")

local function sfx(id, pitch, volume)
	if player:GetAttribute("CfgSemUlt") then return end
	local s = Instance.new("Sound")
	s.SoundId, s.PlaybackSpeed, s.Volume = "rbxassetid://" .. id, pitch, volume
	s.Parent = game:GetService("SoundService")
	s:Play()
	Debris:AddItem(s, 5)
end
local function board(adornee, w, h, offset)
	local g = Instance.new("BillboardGui")
	g.Size, g.LightInfluence, g.StudsOffset, g.Adornee = UDim2.fromScale(w, h), 0, offset or Vector3.zero, adornee
	g.Parent = screen
	return g
end

----------------------------------------------------------------
-- CONTADOR (embaixo do PERIGO) E SETA
----------------------------------------------------------------
local INFO = {
	altar = { "ALTAR", Color3.fromRGB(205, 120, 255) },
	cacada = { "CAÇADA", Color3.fromRGB(255, 90, 100) },
	mercador = { "MERCADOR", Color3.fromRGB(110, 230, 170) },
}
local box = Instance.new("Frame")
box.AnchorPoint, box.Position, box.Size = Vector2.new(0.5, 0), UDim2.new(0.5, 0, 0, 78), UDim2.fromOffset(190, 34)
box.BackgroundTransparency, box.Visible = 1, false
box.Parent = screen
local label = Instance.new("TextLabel")
label.Size, label.BackgroundTransparency, label.Font, label.TextSize = UDim2.new(1, 0, 0, 20), 1, FONT, 18
label.TextStrokeTransparency = 0
label.Parent = box
local bar = Instance.new("Frame")
bar.Position, bar.Size, bar.BackgroundColor3, bar.BorderSizePixel = UDim2.fromOffset(20, 22), UDim2.fromOffset(150, 9), Color3.fromRGB(18, 14, 28), 0
bar.Parent = box
local fill = Instance.new("Frame")
fill.Position, fill.BorderSizePixel = UDim2.fromOffset(2, 2), 0
fill.Parent = bar
local arrow = Folha.label(screen, "seta")
arrow.AnchorPoint, arrow.Size, arrow.Visible = Vector2.new(0.5, 0.5), UDim2.fromOffset(44, 44), false

local target -- peca do evento atual
local function follow(part)
	target = part
	part.Destroying:Connect(function()
		if target == part then target = nil end
	end)
end

RunService.RenderStepped:Connect(function()
	local info = INFO[folder:GetAttribute("Nome") or ""]
	local on = info ~= nil and player:GetAttribute("Estado") == "jogando"
	box.Visible = on
	if on then
		label.Text = info[1] .. "  " .. (folder:GetAttribute("Resta") or 0) .. "s"
		label.TextColor3 = info[2]
		local k = folder:GetAttribute("Progresso")
		bar.Visible = k ~= nil
		fill.Size, fill.BackgroundColor3 = UDim2.new(k or 0, -4 * (k or 0), 1, -4), info[2]
	end
	arrow.Visible = false
	if on and target and target.Parent then
		local cam = workspace.CurrentCamera
		local view = cam.ViewportSize
		local p = cam:WorldToViewportPoint(target.Position)
		if p.X < 0 or p.Y < 0 or p.X > view.X or p.Y > view.Y then
			local dir = Vector2.new(p.X - view.X / 2, p.Y - view.Y / 2)
			local s = math.min((view.X / 2 - 70) / math.max(1, math.abs(dir.X)), (view.Y / 2 - 110) / math.max(1, math.abs(dir.Y)))
			arrow.Visible = true
			arrow.Position = UDim2.fromOffset(view.X / 2 + dir.X * s, view.Y / 2 + dir.Y * s)
			arrow.Rotation = math.deg(math.atan2(dir.Y, dir.X))
			arrow.ImageColor3 = info[2]
		end
	end
end)

----------------------------------------------------------------
-- ALTAR E MERCADOR
----------------------------------------------------------------
local function ring(part, radius, color)
	local floor = Instance.new("Part")
	floor.Anchored, floor.CanCollide, floor.CanQuery, floor.CanTouch, floor.Transparency = true, false, false, false, 1
	floor.Size = Vector3.new(radius * 2, 0.1, radius * 2)
	floor.Position = part.Position + Vector3.new(0, 0.1, 0)
	floor.Parent = workspace.CurrentCamera
	local g = Instance.new("SurfaceGui")
	g.Face, g.LightInfluence, g.SizingMode, g.PixelsPerStud, g.ZOffset = Enum.NormalId.Top, 0, Enum.SurfaceGuiSizingMode.PixelsPerStud, 16, 1
	g.Adornee, g.Parent = floor, floor
	local l = Folha.label(g, "anel")
	l.ImageColor3 = color
	return floor, l
end
local function onPart(part)
	local kind = part:GetAttribute("Evento")
	if not kind then return end
	follow(part)
	local things, born = {}, os.clock()
	local update
	if kind == "altar" then
		local radius = part:GetAttribute("Raio") or 9
		local floor, l = ring(part, radius, Color3.fromRGB(190, 90, 255))
		local g = board(part, 6.4, 8.3, Vector3.new(0, 3.6, 0))
		local a = Folha.label(g, "altar")
		table.insert(things, floor)
		table.insert(things, g)
		update = function(t)
			local k = folder:GetAttribute("Progresso") or 0
			Folha.frame(a, "altar", math.floor(t * 8) % 4)
			l.Rotation = math.floor(t * (k > 0 and 40 or 12) / 6) * 6
			l.ImageColor3 = Color3.fromRGB(190, 90, 255):Lerp(Color3.fromRGB(255, 214, 90), k)
		end
		sfx(96795857757261, 0.6, 0.6)
	else
		local floor, l = ring(part, 7, Color3.fromRGB(110, 230, 170))
		local g = board(part, 9.2, 8.4, Vector3.new(0, 3.6, 0))
		local a = Folha.label(g, "mercador")
		a.AnchorPoint, a.Position = Vector2.new(0.5, 1), UDim2.fromScale(0.5, 1)
		table.insert(things, floor)
		table.insert(things, g)
		update = function(t)
			Folha.frame(a, "mercador", t % 3 < 0.16 and 1 or 0)
			a.Size = UDim2.fromScale(1, 1 + math.sin(t * 3) * 0.025) -- respira
			l.ImageTransparency = 0.25 + math.sin(t * 3) * 0.15
		end
		sfx(87058958593472, 1.3, 0.5)
	end
	local c
	c = RunService.RenderStepped:Connect(function()
		if not part.Parent then
			c:Disconnect()
			for _, thing in things do thing:Destroy() end
			return
		end
		update(os.clock() - born)
	end)
end
folder.ChildAdded:Connect(onPart)
for _, part in folder:GetChildren() do task.spawn(onPart, part) end

----------------------------------------------------------------
-- CACADA: caveira com mira em cima do alvo
----------------------------------------------------------------
workspace:WaitForChild("Mobs").ChildAdded:Connect(function(part)
	task.wait(0.15) -- (o atributo chega logo depois da peca)
	if not part.Parent or not part:GetAttribute("Caca") then return end
	follow(part)
	sfx(94077390731779, 1.4, 0.4)
	local g = board(part, 4, 4, Vector3.new(0, part.Size.Y / 2 + 4.2, 0))
	g.AlwaysOnTop = true
	local l = Folha.label(g, "mira")
	l.AnchorPoint, l.Position = Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.5)
	local c
	c = RunService.RenderStepped:Connect(function()
		if not part.Parent then
			c:Disconnect()
			g:Destroy()
			return
		end
		local s = 0.9 + math.sin(os.clock() * 6) * 0.1
		l.Size = UDim2.fromScale(s, s)
	end)
end)

----------------------------------------------------------------
-- DEUSA SLIME: a tela clareia em rosa, raios de luz e ela desce (as cartas abrem logo depois, com ela em cima)
----------------------------------------------------------------
local function deusa()
	local layer = Instance.new("Frame")
	layer.Size, layer.BackgroundColor3, layer.BackgroundTransparency, layer.BorderSizePixel = UDim2.fromScale(1, 1), Color3.fromRGB(120, 50, 170), 1, 0
	layer.Parent = screen
	TweenService:Create(layer, TweenInfo.new(0.8), { BackgroundTransparency = 0.55 }):Play()
	for k = -2, 2 do
		local ray = Instance.new("Frame")
		ray.AnchorPoint, ray.Position, ray.Size = Vector2.new(0.5, 0), UDim2.fromScale(0.5 + k * 0.09, -0.1), UDim2.new(0, 46, 0, 0)
		ray.Rotation, ray.BackgroundColor3, ray.BorderSizePixel, ray.BackgroundTransparency = -k * 7, Color3.fromRGB(255, 220, 255), 0, 0.72
		ray.Parent = layer
		TweenService:Create(ray, TweenInfo.new(0.7 + math.abs(k) * 0.1, Enum.EasingStyle.Quad), { Size = UDim2.new(0, 46, 1.3, 0) }):Play()
	end
	local art = Folha.label(layer, "deusa")
	local h = math.min(0.5 * layer.AbsoluteSize.Y, 0.8 * layer.AbsoluteSize.X * 196 / 296)
	art.AnchorPoint, art.Size, art.Position = Vector2.new(0.5, 0.5), UDim2.fromOffset(h * 296 / 196, h), UDim2.fromScale(0.5, -0.4)
	TweenService:Create(art, TweenInfo.new(1.5, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Position = UDim2.fromScale(0.5, 0.4) }):Play()
	local title = Instance.new("TextLabel")
	title.AnchorPoint, title.Position, title.Size, title.BackgroundTransparency = Vector2.new(0.5, 0.5), UDim2.fromScale(0.5, 0.73), UDim2.fromScale(0.9, 0.08), 1
	title.Font, title.TextSize, title.Text, title.TextColor3, title.TextStrokeTransparency, title.TextTransparency = FONT, 40, "A DEUSA SLIME OUVIU VOCÊ!", Color3.fromRGB(255, 190, 250), 0, 1
	title.Parent = layer
	TweenService:Create(title, TweenInfo.new(0.4, Enum.EasingStyle.Quad, Enum.EasingDirection.Out, 0, false, 0.8), { TextTransparency = 0 }):Play()
	sfx(94077390731779, 1, 0.45)
	task.delay(0.7, sfx, 87058958593472, 1.1, 0.6)
	local born, c = os.clock(), nil
	local spark = 0
	c = RunService.RenderStepped:Connect(function(dt)
		local t = os.clock() - born
		if t > 2.75 then
			c:Disconnect()
			layer:Destroy()
			return
		end
		spark += dt
		if spark > 0.07 then
			spark = 0
			local s = Instance.new("Frame")
			s.AnchorPoint, s.Rotation, s.BorderSizePixel = Vector2.new(0.5, 0.5), 45, 0
			s.BackgroundColor3 = math.random() < 0.5 and Color3.fromRGB(255, 240, 160) or Color3.fromRGB(255, 180, 250)
			local x, y, size = 0.25 + math.random() * 0.5, 0.1 + math.random() * 0.6, math.random(6, 12)
			s.Position, s.Size = UDim2.fromScale(x, y), UDim2.fromOffset(size, size)
			s.Parent = layer
			TweenService:Create(s, TweenInfo.new(0.9), { Position = UDim2.fromScale(x, y - 0.08), Size = UDim2.new() }):Play()
			Debris:AddItem(s, 1)
		end
	end)
end
ReplicatedStorage:WaitForChild("SlimeFx").OnClientEvent:Connect(function(kind, name)
	if kind == "evento" and name == "deusa" then
		deusa()
	end
end)
