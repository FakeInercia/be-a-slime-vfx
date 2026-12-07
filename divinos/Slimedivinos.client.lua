--[[
	SLIME SURVIVORS - EFEITOS DOS SLIMES DIVINOS NOVOS (Rei Demonio, Dragao Celestial, Kraken Abissal)
	Tipo: LocalScript | Onde: StarterPlayer > StarterPlayerScripts
	- ults (o servidor manda "ultfx" pelo SlimeFx; aqui entram no _G.SlimeUlts do Slimeults)
	- Despertar (demonio gigante), voo do Dragao, tinta do Kraken nos inimigos, FURIA na tela
	- animacoes de SUMMON proprias (_G.SlimeDivineReveal, o Slimeroll chama)
]]
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local SoundService = game:GetService("SoundService")
local Debris = game:GetService("Debris")

local player = Players.LocalPlayer
local playerGui = player:WaitForChild("PlayerGui")
local Art = require(ReplicatedStorage:WaitForChild("SlimeArt"))

local SFX = {
	roar = 104003579725868, roar2 = 122225901664901, demon = 9113980319, monster = 9113987603,
	bubbles = 9125558584, splash = 132575463084009, fire = 7106659874, slam = 99957106744883, boom = 86043814502994,
}
local function sfx(id, pitch, volume, name)
	local s = Instance.new("Sound")
	s.Name = name or "SfxUlt" -- (grupo que pode ser mutado nas Configs)
	s.SoundId = "rbxassetid://" .. id
	s.PlaybackSpeed = pitch or 1
	s.Volume = volume or 0.6
	s.Parent = SoundService
	s:Play()
	Debris:AddItem(s, 15)
	return s
end

local function animate(duration, step, done)
	local t0 = os.clock()
	local conn
	conn = RunService.RenderStepped:Connect(function()
		local t = os.clock() - t0
		local finished = t >= duration
		local ok, err = pcall(step, math.min(t, duration), math.min(t / duration, 1))
		if finished or not ok then
			conn:Disconnect()
			if not ok then
				warn("[Slimedivinos] " .. tostring(err))
			end
			if done then
				done()
			end
		end
	end)
end

local function frame(parent, props)
	local f = Instance.new("Frame")
	f.BorderSizePixel = 0
	for k, v in props do
		f[k] = v
	end
	f.Parent = parent
	return f
end
local function round(f)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(1, 0)
	c.Parent = f
	return f
end

local screen = Instance.new("ScreenGui")
screen.Name = "SlimeDivinosFx"
screen.IgnoreGuiInset = true
screen.ResetOnSpawn = false
screen.DisplayOrder = 7
screen.Parent = playerGui

-- tremor de tela (respeita a config "TREMOR DA TELA")
local shakeUntil, shakeStrength = 0, 0
local function shake(strength, seconds)
	if player:GetAttribute("CfgSemTremor") then
		return
	end
	shakeUntil = math.max(shakeUntil, os.clock() + seconds)
	shakeStrength = math.max(shakeStrength, strength)
end
RunService:BindToRenderStep("SlimeDivinosShake", Enum.RenderPriority.Last.Value, function()
	local now = os.clock()
	if now < shakeUntil then
		local k = shakeStrength * math.min(1, (shakeUntil - now) * 2)
		local cam = workspace.CurrentCamera
		cam.CFrame = cam.CFrame * CFrame.new((math.random() - 0.5) * k, (math.random() - 0.5) * k, 0)
	else
		shakeStrength = 0
	end
end)

-- clarao na tela inteira
local function flash(color, seconds, start)
	local f = frame(screen, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = color, BackgroundTransparency = start or 0.3, ZIndex = 50 })
	TweenService:Create(f, TweenInfo.new(seconds), { BackgroundTransparency = 1 }):Play()
	Debris:AddItem(f, seconds + 0.1)
end

-- texto grande no meio da tela
local function bigText(text, color, seconds)
	local t = Instance.new("TextLabel")
	t.AnchorPoint = Vector2.new(0.5, 0.5)
	t.Position = UDim2.fromScale(0.5, 0.28)
	t.Size = UDim2.fromScale(0.8, 0.1)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.Text = text
	t.TextColor3 = color
	t.ZIndex = 60
	local st = Instance.new("UIStroke")
	st.Thickness = 4
	st.Color = Color3.fromRGB(15, 8, 25)
	st.Parent = t
	local sc = Instance.new("UIScale")
	sc.Scale = 0.3
	sc.Parent = t
	t.Parent = screen
	TweenService:Create(sc, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
	task.delay(seconds, function()
		TweenService:Create(t, TweenInfo.new(0.3), { TextTransparency = 1 }):Play()
		TweenService:Create(st, TweenInfo.new(0.3), { Transparency = 1 }):Play()
		Debris:AddItem(t, 0.35)
	end)
end

-- peca so do cliente (desenhos 3D dos efeitos)
local function ball(size, color, material)
	local p = Instance.new("Part")
	p.Shape = Enum.PartType.Ball
	p.Anchored, p.CanCollide, p.CanQuery, p.CanTouch, p.CastShadow = true, false, false, false, false
	p.Size = Vector3.one * size
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	p.Parent = workspace.CurrentCamera
	return p
end

-- anel que cresce no chao (SurfaceGui com contorno)
local function groundRing(center, fromR, toR, seconds, color, thickness)
	local part = Instance.new("Part")
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch = true, false, false, false
	part.Transparency = 1
	part.Size = Vector3.new(toR * 2, 0.1, toR * 2)
	part.Position = center + Vector3.new(0, 0.15, 0)
	part.Parent = workspace.CurrentCamera
	local gui = Instance.new("SurfaceGui")
	gui.Face = Enum.NormalId.Top
	gui.LightInfluence = 0
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 8
	gui.Parent = part
	local ring = round(frame(gui, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), BackgroundTransparency = 1 }))
	local st = Instance.new("UIStroke")
	st.Color = color
	st.Thickness = (thickness or 1.2) * 8
	st.Parent = ring
	animate(seconds, function(_, k)
		local r = fromR + (toR - fromR) * (1 - (1 - k) ^ 2)
		ring.Size = UDim2.fromScale(r / toR, r / toR)
		st.Transparency = k ^ 1.5
	end, function()
		part:Destroy()
	end)
end

-- poca/disco no chao
local function groundDisc(center, radius, seconds, color, transparency)
	local part = Instance.new("Part")
	part.Shape = Enum.PartType.Cylinder
	part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch = true, false, false, false
	part.Material = Enum.Material.Neon
	part.Color = color
	part.Transparency = 1
	part.Size = Vector3.new(0.1, 0.1, 0.1)
	part.CFrame = CFrame.new(center + Vector3.new(0, 0.12, 0)) * CFrame.Angles(0, 0, math.pi / 2)
	part.Parent = workspace.CurrentCamera
	animate(seconds, function(_, k)
		local grow = math.min(1, k * 4)
		part.Size = Vector3.new(0.1, radius * 2 * grow, radius * 2 * grow)
		part.Transparency = (transparency or 0.45) + (1 - (transparency or 0.45)) * math.max(0, (k - 0.75) / 0.25)
	end, function()
		part:Destroy()
	end)
	return part
end

----------------------------------------------------------------
-- TENTACULOS (passiva e ult do Kraken)
----------------------------------------------------------------
-- desenhos em pixel art dos efeitos (tentaculo do Kraken e asas do Dragao), gerados por divinos/fx.py
local FX_ART = {
	fx_asa1 = { s = 80, p = "f5de9b,0a1440,16307a,3a5ad8,1e4ab8,2a6ae0,7af0ff,ffffff", r = ".80/.80/.80/.80/.10A.58A.10/.11A.56A.11/.11B2.54B2.11/.10BC2B.52BC2B.10/.9BC4B.50BC4B.9/.8BC5B.50BC5B.8/.7BCDC5B.48BC5DCB.7/.7BC2EC4B.48BC4EC2B.7/.6BCDCEC5B.46BC5ECDCB.6/.5BCDCE2C2EC3B.44BC3EC2E2CDCB.5/.4BCD2CECE2CEC2B.44BC2ECE2CECD2CB.4/.3BCD3CECE2CEC3B.42BC3ECE2CECD3CB.3/.2BCD3CE2CE2CE2C3B.40BC3E2CE2CE2CD3CB.2/.2BCD3CE2CE2CE2FC2B.40BC2FE2CE2CE2CD3CB.2/.BCD2BCE3CE3CE2C3B.38BC3E2CE3CE3CBD2CB./BCB4CE2GCE3CE2FC2B.38BC2FE2CE3CGE2CB4CB/.B.2BCE4CE3CEHEC3B.36BC3EHECE3CE4CB.2B./.4BCE4CE3CE3FC3B.34BC3FE3CE3CE4CB.4/.4BCE4CE4CE3FC2B.34BC2FE3CE4CE4CB.4/.3BCE5CE4CE3FC3B.32BC3FE3CE4CE5CB.3/.3BCE3BECE4CE4FC3B.30BC3FE4CE4CEBE3CB.3/.2BCE3B2ECE4CE4F2C2B.30BC2F2E4CE4CEB2E3CB.2/.2BCEB2.BECE5CE3F2C3B.28BC3F2E3CE5CEB.B2ECB.2/.BCEB.3BECHE4CE4F2C2B.28BC2F2E4CE4HCEB.3BECB./.BCB.4BCE6CE4F2C3B.26BC3F2E4CE6CB.4BCB./.2B.5BCE6CE5F2C3B.24BC3F2E5CE6CB.5B.2/.8BCE4BECE5F3C2B.24BC2F3E5CEBE4CB.8/.8BCE3B2E2CE5F2C3B.22BC3F2E5CE2B2E3CB.8/.8BCE2B.2BECE5F3C3B.20BC3F3E5CEB.2BE2CB.8/.8BCB2.3BECEGE4F3C2B.20BC2F3E4GECEB.3B2CB.8/.8BCB.5BCE6F3C3B.18BC3F3E6CB.5BCB.8/.9B.6BECE5F4C2B.18BC2F4E5CEB.6B.9/.16BECE6F3C3B.16BC3F3E6CEB.16/.17BCE6F4CB.18BCF4E6CB.17/.17BCE7F3B.20BF3E7CB.17/.18BCE6F3B.20BF3E6CB.18/.18BCE7F2B.20BF2E7CB.18/.18BCE7F2B.20BF2E7CB.18/.18BCE8B.22BE8CB.18/.19BCE7B.22BE7CB.19/.19BCE3B4.24B4E3CB.19/.19BCB3.32B3CB.19/.20B.38B.20/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80" },
	fx_asa2 = { s = 80, p = "f5de9b,0a1440,16307a,3a5ad8,1e4ab8,2a6ae0,7af0ff,ffffff", r = ".80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.10A.58A.10/.11A.56A.11/.11B2.54B2.11/.10BC2B.52BC2B.10/.9BC4B.50BC4B.9/.8BC6B.48BC6B.8/.7BCDC6B.46BC6DCB.7/.5B2CDCEC2EC3B.44BC3EC2ECDCB2.5/.4BC2D2CECECEC3B.42BC3ECECECD2C2B.4/.3BCD3CE2CECE2C3B.40BC3E2CECE2CD3CB.3/.2BCD4CECE2CE2FC3B.38BC3FE2CE2CECD4CB.2/.BCD4CE2CE3CE2FC3B.36BC3FE2CE3CE2CD4CB./BCD5CE2CE3CE3FC3B.34BC3FE3CE3CE2CD5CB/.B5CE3CE3CE3F2C3B.32BC3F2E3CE3CE3CB5./.5BCE3CE4CE3F2C3B.30BC3F2E3CE4CE3CB.5/.4BCE3GCE4CE4F2C3B.28BC3F2E4CE4CGE3CB.4/.4BCE4CE4CHE3F3C3B.26BC3F3E3HCE4CE4CB.4/.3BCHE4CE5CE4F3C3B.24BC3F3E4CE5CE4HCB.3/.3BCE5CE5CE5F3C3B.22BC3F3E5CE5CE5CB.3/.2BCE4BECE5CE5F4C3B.20BC3F4E5CE5CEBE4CB.2/.2BCE2B3ECE5CE6F4C3B.18BC3F4E6CE5CEB3E2CB.2/.BCEB2.2BECE6CEGE4F4C3B.16BC3F4E4GECE6CEB.2B2ECB./.BCB.4BECE3BE2CE6F5CB.18BCF5E6CE2BE3CEB.4BCB./.2B.5BECHEB.BECE7F4B.20BF4E7CEB.BEHCEB.5B.2/.8BCE3B.BE2CE6F4B.20BF4E6CE2B.BE3CB.8/.8BCE2B.3BECE7F3B.20BF3E7CEB.3BE2CB.8/.8BCE2B.4BCE8F2B.20BF2E8CB.4BE2CB.8/.8BCEB.5BECE7FB.22BFE7CEB.5BECB.8/.8BCB.7BCE8B.22BE8CB.7BCB.8/.8BCB.7BCE6B2.24B2E6CB.7BCB.8/.8BCB.8BCE2B3.28B3E2CB.8BCB.8/.9B.9BCB2.34B2CB.9B.9/.20B.38B.20/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80" },
	fx_asa3 = { s = 80, p = "f5de9b,0a1440,6ac8ff,16307a,3a5ad8,1e4ab8,2a6ae0,7af0ff,ffffff", r = ".80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.10A.58A.10/.11AB.54BA.11/.11BCB2.50B2CB.11/.9B2DBC2B3.44B3C2BDB2.9/.7B2D6C3B3.38B3C3D6B2.7/.6BD2ED3FD3BC3B2.34B2C3BD3FD3ED2B.6/.4B2DE2DFDFDFGD4BC2B3.28B3C2BD4GFDFDFDE2DB2.4/.2B2D2E3DFDFDF3G2D3BC3B2.24B2C3BD3G2F3DFDFDE3D2B2.2/.BD2E4DF2DF2DF3G3D4BC2B.22BC2BD4G3F3DF2DF2DE4D2B./BDE6DF2DF2DF4G5D3BCB.20BCBD3G5F4DF2DF2DE6DB/.B3E3DF2DF4DF4G6D4B.18BD4G6F4DF4DF2DE3B3./.4B2EDF2DF4DF5G8DB.18BDG8F5DF4DF2DEB2.4/.5BDF3DF5DF5G7B.20BG7F5DF5DF3DB.5/.4BEDF3DF5DF2HF3G6B.20BG6F3HF2DF5DF3DEB.4/.4BDF4DF6DF7G4B.20BG4F7DF6DF4DB.4/.4BDF3HDF6DF8G3B.20BG3F8DF6DHF3DB.4/.3BDF5DF5IFDF8GB.22BGF8DFIF5DF5DB.3/.3BDIF4DF7DF9B.22BF9DF7DF4IDB.3/.2BDF4BFDF8DF6B2.24B2F6DF8DFBF4DB.2/.2BDFB4FDF3BF4DF4B2.28B2F4DF4BF3DFB4FDB.2/.BDB2.3BFDF3B4F2DF2B.32BF2DF2B4F3DFB.3B2DB./.2B.5BFDF2B.4B2DB2.34B2DB2.4BF2DFB.5B.2/.8BFDF2B.6B.38B.6BF2DFB.8/.8BFDIB.54BIDFB.8/.8BDF2B.54BF2DB.8/.8BDFB.56BFDB.8/.8BDFB.56BFDB.8/.8BDB.58BDB.8/.8BDB.58BDB.8/.8BDB.58BDB.8/.8BDB.58BDB.8/.9B.60B.9/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80/.80" },
	fx_tent1 = { s = 32, p = "120630,6a3ad0,c8a8ff,ff7ad0,46229a,8a5ae0,e6dcff,2a145a,0c0620", r = ".32/.32/.20A4.8/.17A3B4A.7/.16AB8A.6/.15AB3C6BA.5/.14AB2C2DB4DCBA.4/.13AB2C2B4E2BC2A.4/.12AB2C2DB2E5DCA.4/.12ABC2B3E3ABEBCA.4/.11AB2CDB2EB2EBE2DCA.4/.10AB2CB3EAB2E3BCA.5/.10ABC2B2E2A2B4CA.6/.9AB2CDB2EA.2ABC2A.7/.9AB2CFB2EA.3A3.8/.9ABCBGBE2A.14/.9ABCDB2EA.15/.9ABCB3EA.15/.9ABCB3EBA.14/.9ABCDB2EBA.14/.9ABCB3E2A.14/.9ABCB4EBA.13/.9ABC2DB2EBA.13/.9AB2CB3EBA.13/.9AB2CB4EA.13/.10ABCBDB2EBA.12/.10ABCB4EBAH.11/.8H2AB2CB3E2AIH3.8/.6H2I2AB2CB4EAI4H2.6/.6H2I2AB2CBDB3AI4H2.6/.8H3AB7AIH3.8/.11HAB5AH2.11" },
	fx_tent2 = { s = 32, p = "120630,6a3ad0,c8a8ff,ff7ad0,46229a,8a5ae0,e6dcff,2a145a,0c0620", r = ".32/.32/.32/.18A8.6/.17AB8A.5/.16AB3C6BA.4/.15AB2C2DB2DBDCA.4/.15ABC2B7C2A.3/.14AB2CDB2E4BDCA.3/.13AB2CB3E2BAE2BCA.3/.13ABC2DBE2BEB2EDCA.3/.13ABCB3EB2E3BC2A.3/.12AB2CB3EAB2E2BCA.4/.12AB2CDBEBA2BC3A.5/.12ABCBFBEA.2A4.6/.12ABCBGBEA.12/.12ABCDB2EA.12/.12ABCB3EA.12/.12ABCB3EA.12/.12ABCDB2EA.12/.11AB2CB3EBA.11/.11AB2CB3EBA.11/.11AB2CDB2EBA.11/.11AB2CB3EBA.11/.11AB2CB3EBA.11/.11AB2CDB2EBA.11/.11ABC2B3EBA.11/.8H3ABCB4EBAH3.8/.6H2I3ABCBDB2EAI4H2.6/.6H2I3AB6EAI4H2.6/.8H3AB7AIH3.8/.11HAB5AH2.11" },
	fx_tent3 = { s = 32, p = "120630,6a3ad0,c8a8ff,ff7ad0,46229a,8a5ae0,e6dcff,2a145a,0c0620", r = ".32/.32/.32/.19A7.6/.18AB7A.5/.17AB3C5BA.4/.17ABC2DB2DC2BA.3/.16AB2CB6DCBA.2/.16ABCBDBE4BC2A.2/.15AB2CB2E2B2E2DCA.2/.15ABC2DBEBEABEBCA.2/.15ABCB3EBEBE2DCA.2/.15ABCB3EBE3BCA.3/.15ABCDB2EB4CA.4/.15ABCBFBEABC2A.5/.15ABCBGBEA4.6/.15ABCDB2EA.9/.14AB2CB3EA.9/.14AB2CB3EA.9/.14AB2CDB2EA.9/.14AB2CB3EA.9/.13AB2CB4EA.9/.13AB2CBDB2EA.9/.13AB2CB3EBA.9/.12AB2CB4EBA.9/.12AB2CDB3EA.10/.11AB2CB4E2A.10/.8H3AB2CB4EBAH2.8/.6H2I3ABCBDB2E2AI3H2.6/.6H2I3AB6EBAI3H2.6/.8H3AB6EBAH3.8/.11HAB6AH.11" },
}
for key, value in FX_ART do
	Art.DATA[key] = value
end

local TENT_DARK, TENT_LIGHT, SUCKER = Color3.fromRGB(58, 26, 128), Color3.fromRGB(150, 100, 235), Color3.fromRGB(255, 122, 208)
local TENT_FRAMES = {}
local function tentFrames()
	if #TENT_FRAMES == 0 then
		for i = 1, 3 do
			TENT_FRAMES[i] = Art.image("fx_tent" .. i)
		end
	end
	return TENT_FRAMES
end
-- tentaculo em pixel art: sai do buraco no chao embaixo do inimigo, balanca e volta pra baixo da terra
local function tentacle(position, size, seconds, scale)
	scale = scale or 1
	local frames = tentFrames()
	if not frames[1] then
		return
	end
	local anchor = Instance.new("Part")
	anchor.Anchored, anchor.CanCollide, anchor.CanQuery, anchor.CanTouch = true, false, false, false
	anchor.Transparency = 1
	anchor.Size = Vector3.one * 0.1
	anchor.Position = position + Vector3.new((math.random() - 0.5) * 0.8, 0, 0)
	anchor.Parent = workspace.CurrentCamera
	local studs = (2.4 + (size or 2) * 0.5) * scale
	local bb = Instance.new("BillboardGui")
	bb.Adornee = anchor
	bb.Size = UDim2.fromScale(studs, studs)
	bb.SizeOffset = Vector2.new(0, 0.42) -- o buraco fica no pe do inimigo e o tentaculo sobe por cima dele
	bb.AlwaysOnTop = true
	bb.LightInfluence = 0
	bb.Parent = anchor
	local clip = frame(bb, { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.fromScale(1, 0), BackgroundTransparency = 1, ClipsDescendants = true })
	local img = Instance.new("ImageLabel")
	img.BackgroundTransparency = 1
	img.ResampleMode = Enum.ResamplerMode.Pixelated
	img.AnchorPoint = Vector2.new(0, 1)
	img.Position = UDim2.fromScale(0, 1)
	img.ImageContent = frames[1]
	img.Parent = clip
	local phase = math.random(0, 2)
	animate(seconds + 0.3, function(t)
		-- sobe em 0,18s, fica balancando (3 quadros) e afunda em 0,3s no fim
		local h = math.min(1, t / 0.18)
		if t > seconds then
			h = math.max(0.02, 1 - (t - seconds) / 0.3)
		end
		h = math.max(h, 0.02)
		clip.Size = UDim2.fromScale(1, h)
		img.Size = UDim2.fromScale(1, 1 / h)
		local f = (math.floor(t / 0.11) + phase) % 4
		img.ImageContent = frames[f == 3 and 2 or f + 1]
	end, function()
		anchor:Destroy()
	end)
end


local lastBubble = 0
local function tentaculo(position, radius, seconds)
	tentacle(position, radius or 2, seconds or 2, 1.3)
	if os.clock() - lastBubble > 0.25 then
		lastBubble = os.clock()
		sfx(SFX.bubbles, 0.9 + math.random() * 0.2, 0.35)
	end
end
local function tentaculao(position, radius, seconds)
	tentacle(position, radius or 2, seconds or 3, 2.2)
end

-- ABRACO DAS PROFUNDEZAS: o mundo vira fundo do mar e tentaculos gigantes saem do chao
local function abismo(feet, radius, seconds)
	sfx(SFX.splash, 0.7, 0.9)
	sfx(SFX.monster, 0.65, 0.8)
	task.delay(0.3, sfx, SFX.bubbles, 0.7, 0.6)
	shake(0.6, 0.8)
	bigText("ABRAÇO DAS PROFUNDEZAS!", Color3.fromRGB(200, 140, 255), 1.4)
	groundDisc(feet, 28, seconds + 0.6, Color3.fromRGB(30, 10, 70), 0.35)
	groundRing(feet, 2, 40, 0.9, Color3.fromRGB(150, 100, 235), 1.6)
	-- agua escura na tela + bolhas subindo
	local water = frame(screen, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.fromRGB(20, 8, 60), BackgroundTransparency = 1, ZIndex = 3 })
	local grad = Instance.new("UIGradient")
	grad.Rotation = 90
	grad.Transparency = NumberSequence.new({ NumberSequenceKeypoint.new(0, 0.6), NumberSequenceKeypoint.new(1, 0.15) })
	grad.Parent = water
	local bubbles = {}
	for i = 1, 26 do
		local b = round(frame(screen, { Size = UDim2.fromOffset(6 + i % 4 * 4, 6 + i % 4 * 4), BackgroundColor3 = Color3.fromRGB(200, 180, 255), BackgroundTransparency = 1, ZIndex = 4 }))
		bubbles[i] = { f = b, x = math.random(), speed = 0.25 + math.random() * 0.35, phase = math.random() * 6 }
	end
	animate(seconds + 0.6, function(t)
		local fade = t < 0.3 and t / 0.3 or (t > seconds and math.max(0, 1 - (t - seconds) / 0.6) or 1)
		water.BackgroundTransparency = 1 - fade * 0.55
		for _, b in bubbles do
			local y = 1.05 - ((t * b.speed + b.phase) % 1.2)
			b.f.Position = UDim2.fromScale(b.x + math.sin(t * 3 + b.phase) * 0.01, y)
			b.f.BackgroundTransparency = 1 - fade * 0.6
		end
	end, function()
		water:Destroy()
		for _, b in bubbles do
			b.f:Destroy()
		end
	end)
end

----------------------------------------------------------------
-- RUGIDO CELESTIAL (Dragao Celestial)
----------------------------------------------------------------
local CYAN, CYAN_L = Color3.fromRGB(58, 232, 255), Color3.fromRGB(186, 246, 255)
local function rugido(feet, radius, seconds)
	sfx(SFX.roar, 1, 2.2)
	sfx(SFX.roar2, 0.85, 1.2)
	task.delay(0.3, sfx, SFX.boom, 0.8, 0.9)
	shake(1.2, 1)
	flash(CYAN_L, 0.6, 0.35)
	bigText("RUGIDO CELESTIAL!", CYAN_L, 1.4)
	for i = 0, 2 do
		task.delay(i * 0.18, groundRing, feet, 2, radius or 75, 1.1, i == 1 and Color3.new(1, 1, 1) or CYAN, 2.2 - i * 0.5)
	end
	-- estrelinhas caindo na tela
	for i = 1, 30 do
		local star = frame(screen, { Size = UDim2.fromOffset(4, 4), BackgroundColor3 = i % 3 == 0 and Color3.new(1, 1, 1) or CYAN_L, ZIndex = 5 })
		local x0, speed = math.random(), 0.4 + math.random() * 0.5
		animate(seconds, function(t)
			star.Position = UDim2.fromScale(x0 - t * 0.05, (t * speed + i * 0.037) % 1.1 - 0.05)
			star.BackgroundTransparency = t > seconds - 0.5 and (t - (seconds - 0.5)) / 0.5 or 0
		end, function()
			star:Destroy()
		end)
	end
end

local lastMeteor = 0
local function fogoazul(spot, radius, delay)
	delay = delay or 0.45
	local meteor = ball(1.6, CYAN, Enum.Material.Neon)
	local fire = Instance.new("Fire")
	fire.Color, fire.SecondaryColor, fire.Size, fire.Heat = CYAN, Color3.fromRGB(30, 90, 255), 6, 15
	fire.Parent = meteor
	local from = spot + Vector3.new(10, 40, 4)
	animate(delay, function(_, k)
		meteor.CFrame = CFrame.new(from:Lerp(spot + Vector3.new(0, 0.8, 0), k * k))
	end, function()
		meteor:Destroy()
		groundRing(spot, 0.5, radius or 5, 0.45, CYAN, 1.2)
		groundDisc(spot, (radius or 5) * 0.8, 1.2, Color3.fromRGB(30, 90, 255), 0.5)
		if os.clock() - lastMeteor > 0.2 then
			lastMeteor = os.clock()
			sfx(SFX.fire, 1.3, 0.35)
		end
	end)
end

----------------------------------------------------------------
-- DESPERTAR (Rei Demonio): vira demonio gigante
----------------------------------------------------------------
local RED, ORANGE = Color3.fromRGB(255, 60, 40), Color3.fromRGB(255, 154, 42)
local function spriteOf(who)
	local root = who and who.Character and who.Character:FindFirstChild("HumanoidRootPart")
	return root and root:FindFirstChild("SlimeSprite"), root
end
local function demonio(feet, radius, seconds, caster)
	sfx(SFX.demon, 0.8, 1.6)
	sfx(SFX.slam, 0.9, 1)
	shake(1, 0.9)
	flash(RED, 0.7, 0.3)
	if caster == player then
		bigText("DESPERTAR!", ORANGE, 1.3)
	end
	groundRing(feet, 2, (radius or 14) * 1.3, 0.6, ORANGE, 2.4)
	local gui, root = spriteOf(caster)
	if not root then
		return
	end
	local fire = Instance.new("Fire")
	fire.Color, fire.SecondaryColor, fire.Size, fire.Heat = ORANGE, RED, 6, 12
	fire.Parent = root
	local light = Instance.new("PointLight")
	light.Color, light.Range, light.Brightness = RED, 22, 3
	light.Parent = root
	-- circulo de fogo girando no chao
	local disc = Instance.new("Part")
	disc.Anchored, disc.CanCollide, disc.CanQuery, disc.CanTouch = true, false, false, false
	disc.Transparency = 1
	disc.Size = Vector3.new((radius or 14) * 2, 0.1, (radius or 14) * 2)
	disc.Parent = workspace.CurrentCamera
	local sg = Instance.new("SurfaceGui")
	sg.Face = Enum.NormalId.Top
	sg.LightInfluence = 0
	sg.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	sg.PixelsPerStud = 6
	sg.Parent = disc
	local ring = round(frame(sg, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(1, 1), BackgroundColor3 = RED, BackgroundTransparency = 0.82 }))
	local rs = Instance.new("UIStroke")
	rs.Color, rs.Thickness = ORANGE, 10
	rs.Parent = ring
	local star = {}
	for i = 1, 5 do -- estrela de 5 pontas (pentagrama) feita de 5 riscos
		star[i] = frame(sg, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.new(0.95, 0, 0, 8), BackgroundColor3 = ORANGE, BackgroundTransparency = 0.25 })
	end
	local baseSize = gui and gui.Size
	animate(seconds, function(t)
		local r = caster.Character and caster.Character:FindFirstChild("HumanoidRootPart")
		if r then
			disc.CFrame = CFrame.new(r.Position.X, feet.Y + 0.2, r.Position.Z) * CFrame.Angles(0, t * 1.5, 0)
		end
		for i, f in star do
			f.Rotation = i * 144 + t * 40
			f.Position = UDim2.fromScale(0.5 + math.cos(math.rad(i * 72)) * 0.12, 0.5 + math.sin(math.rad(i * 72)) * 0.12)
		end
		if gui and baseSize then
			local grow = math.min(1, t / 0.3) * (t > seconds - 0.3 and math.max(0, (seconds - t) / 0.3) or 1)
			local k = 1 + grow * (1 + math.sin(t * 6) * 0.05)
			gui.Size = UDim2.new(baseSize.X.Scale * k, baseSize.X.Offset * k, baseSize.Y.Scale * k, baseSize.Y.Offset * k)
		end
		fire.Size = 5 + math.sin(t * 9) * 1.5
		light.Brightness = 2.5 + math.sin(t * 12)
	end, function()
		fire:Destroy()
		light:Destroy()
		disc:Destroy()
		if gui and baseSize then
			gui.Size = baseSize
		end
	end)
end

-- registra as ults no Slimeults
task.spawn(function()
	for _ = 1, 100 do
		if _G.SlimeUlts then
			break
		end
		task.wait(0.1)
	end
	local ULTS = _G.SlimeUlts
	if ULTS then
		ULTS.demonio = demonio
		ULTS.rugido = rugido
		ULTS.fogoazul = fogoazul
		ULTS.abismo = abismo
		ULTS.tentaculo = tentaculo
		ULTS.tentaculao = tentaculao
	else
		warn("[Slimedivinos] _G.SlimeUlts nao apareceu")
	end
end)

----------------------------------------------------------------
-- VOO do Dragao Celestial (depois do dash): asas de dragao em pixel art abrem nas costas e batem rapidinho
local WING_FRAMES = {}
local function watchFly(who)
	who:GetAttributeChangedSignal("Voando"):Connect(function()
		local untilT = who:GetAttribute("Voando")
		local sprite, root = spriteOf(who)
		if not root or type(untilT) ~= "number" then
			return
		end
		if #WING_FRAMES == 0 then
			for i = 1, 3 do
				WING_FRAMES[i] = Art.image("fx_asa" .. i)
			end
		end
		if not WING_FRAMES[1] then
			return
		end
		local old = root:FindFirstChild("SlimeAsas")
		if old then
			old:Destroy()
		end
		local seconds = math.clamp(untilT - workspace:GetServerTimeNow(), 0.3, 1.5)
		-- mesmo tamanho de pixel do slime: o desenho das asas tem 80px e o slime 32px
		local base = sprite and sprite.Size or UDim2.fromScale(5, 5)
		local bb = Instance.new("BillboardGui")
		bb.Name = "SlimeAsas"
		bb.Size = UDim2.new(base.X.Scale * 2.5, base.X.Offset * 2.5, base.Y.Scale * 2.5, base.Y.Offset * 2.5)
		bb.StudsOffset = sprite and sprite.StudsOffset or Vector3.zero
		bb.LightInfluence = 0
		bb.AlwaysOnTop = false -- (o slime fica na frente: ele e AlwaysOnTop)
		bb.Adornee = root
		bb.Parent = root
		local img = Instance.new("ImageLabel")
		img.BackgroundTransparency = 1
		img.ResampleMode = Enum.ResamplerMode.Pixelated
		img.AnchorPoint = Vector2.new(0.5, 0.5)
		img.Position = UDim2.fromScale(0.5, 0.5)
		img.Size = UDim2.fromScale(0.2, 0.2)
		img.ImageContent = WING_FRAMES[2]
		img.Parent = bb
		TweenService:Create(img, TweenInfo.new(0.14, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Size = UDim2.fromScale(1, 1) }):Play()
		sfx(SFX.fire, 2.4, 0.18, "SfxTiro")
		animate(seconds, function(t)
			local f = math.floor(t / 0.07) % 4 -- cima, meio, baixo, meio...
			img.ImageContent = WING_FRAMES[f == 3 and 2 or f + 1]
			img.ImageTransparency = t > seconds - 0.2 and (t - (seconds - 0.2)) / 0.2 or 0
		end, function()
			bb:Destroy()
		end)
	end)
end

for _, other in Players:GetPlayers() do
	watchFly(other)
end
Players.PlayerAdded:Connect(watchFly)

----------------------------------------------------------------
-- TINTA do Kraken nos inimigos (mancha roxa + "?" girando: estao cegos)
----------------------------------------------------------------
local function watchInk(part)
	if not part:IsA("BasePart") then
		return
	end
	part:GetAttributeChangedSignal("Tinta"):Connect(function()
		local untilT = part:GetAttribute("Tinta")
		if type(untilT) ~= "number" or part:FindFirstChild("SlimeTinta") then
			return
		end
		local bb = Instance.new("BillboardGui")
		bb.Name = "SlimeTinta"
		bb.Size = UDim2.fromScale(math.max(2, part.Size.X * 1.3), math.max(2, part.Size.X * 1.3))
		bb.StudsOffsetWorldSpace = Vector3.new(0, part.Size.Y * 0.4, 0)
		bb.LightInfluence = 0
		bb.Adornee = part
		bb.Parent = part
		for i = 1, 5 do
			local s = 0.18 + (i % 3) * 0.08
			round(frame(bb, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.3 + (i * 0.37) % 0.5, 0.35 + (i * 0.23) % 0.35), Size = UDim2.fromScale(s, s), BackgroundColor3 = Color3.fromRGB(40, 16, 90), BackgroundTransparency = 0.15 }))
		end
		local q = Instance.new("TextLabel")
		q.BackgroundTransparency = 1
		q.Size = UDim2.fromScale(0.5, 0.5)
		q.AnchorPoint = Vector2.new(0.5, 1)
		q.Position = UDim2.fromScale(0.5, 0.2)
		q.Font = Enum.Font.FredokaOne
		q.TextScaled = true
		q.Text = "?"
		q.TextColor3 = Color3.fromRGB(255, 122, 208)
		q.Parent = bb
		local seconds = math.max(0.3, untilT - workspace:GetServerTimeNow())
		animate(seconds, function(t)
			q.Rotation = math.sin(t * 8) * 20
		end, function()
			bb:Destroy()
		end)
	end)
end
task.spawn(function()
	local mobs = workspace:WaitForChild("Mobs", 60)
	if not mobs then
		return
	end
	for _, part in mobs:GetChildren() do
		watchInk(part)
	end
	mobs.ChildAdded:Connect(watchInk)
end)

----------------------------------------------------------------
-- FURIA do Rei Demonio na tela (em cima do botao da ult)
----------------------------------------------------------------
do
	local label = Instance.new("TextLabel")
	label.Name = "Furia"
	label.AnchorPoint = Vector2.new(0, 1)
	label.Position = UDim2.new(0, 14, 1, -126)
	label.Size = UDim2.fromOffset(170, 30)
	label.BackgroundColor3 = Color3.fromRGB(60, 10, 20)
	label.BackgroundTransparency = 0.2
	label.Font = Enum.Font.FredokaOne
	label.TextScaled = true
	label.TextColor3 = ORANGE
	label.Visible = false
	label.ZIndex = 10
	round(label)
	local st = Instance.new("UIStroke")
	st.Color = RED
	st.Thickness = 2
	st.ApplyStrokeMode = Enum.ApplyStrokeMode.Border
	st.Parent = label
	label.Parent = screen
	local sc = Instance.new("UIScale")
	sc.Parent = label
	local last = 0
	local function update()
		local value = player:GetAttribute("Furia") or 0
		local playing = player:GetAttribute("Estado") == "jogando"
		label.Visible = playing and value > 0
		label.Text = "🔥 FÚRIA +" .. value .. "%"
		if value > last then
			sc.Scale = 1.15
			TweenService:Create(sc, TweenInfo.new(0.2), { Scale = 1 }):Play()
		end
		last = value
	end
	player:GetAttributeChangedSignal("Furia"):Connect(update)
	player:GetAttributeChangedSignal("Estado"):Connect(update)
	update()
end

----------------------------------------------------------------
-- ANIMACOES DE SUMMON (o Slimeroll chama _G.SlimeDivineReveal[id](id, depois))
----------------------------------------------------------------
local function revealGui()
	local gui = Instance.new("ScreenGui")
	gui.Name = "SlimeDivinoReveal"
	gui.IgnoreGuiInset = true
	gui.ResetOnSpawn = false
	gui.DisplayOrder = 300
	gui.Parent = playerGui
	local bg = frame(gui, { Size = UDim2.fromScale(1, 1), BackgroundColor3 = Color3.new(0, 0, 0), BackgroundTransparency = 1 })
	TweenService:Create(bg, TweenInfo.new(0.25), { BackgroundTransparency = 0 }):Play()
	return gui, bg
end
local function revealSlime(gui, id, name, color, glowColor)
	local glow = round(frame(gui, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(0, 0), BackgroundColor3 = glowColor, BackgroundTransparency = 0.35, ZIndex = 20 }))
	local ratio = Instance.new("UIAspectRatioConstraint")
	ratio.Parent = glow
	TweenService:Create(glow, TweenInfo.new(0.5, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Size = UDim2.fromScale(0.42, 0.42) }):Play()
	local img = Art.label(gui, "s_" .. id, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.5), Size = UDim2.fromScale(0, 0), ZIndex = 21 })
	local r2 = Instance.new("UIAspectRatioConstraint")
	r2.Parent = img
	TweenService:Create(img, TweenInfo.new(0.55, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Size = UDim2.fromScale(0.36, 0.36) }):Play()
	local t = Instance.new("TextLabel")
	t.AnchorPoint = Vector2.new(0.5, 0.5)
	t.Position = UDim2.fromScale(0.5, 0.82)
	t.Size = UDim2.fromScale(0.7, 0.09)
	t.BackgroundTransparency = 1
	t.Font = Enum.Font.FredokaOne
	t.TextScaled = true
	t.Text = name
	t.TextColor3 = color
	t.TextTransparency = 1
	t.ZIndex = 22
	local st = Instance.new("UIStroke")
	st.Thickness = 4
	st.Color = Color3.fromRGB(10, 5, 20)
	st.Transparency = 1
	st.Parent = t
	t.Parent = gui
	TweenService:Create(t, TweenInfo.new(0.4), { TextTransparency = 0 }):Play()
	TweenService:Create(st, TweenInfo.new(0.4), { Transparency = 0 }):Play()
	local spin = RunService.RenderStepped:Connect(function()
		glow.Rotation = os.clock() * 40
		glow.BackgroundTransparency = 0.35 + math.sin(os.clock() * 6) * 0.1
	end)
	return function()
		spin:Disconnect()
	end
end
local function finish(gui, stop, done, after)
	task.delay(after, function()
		if stop then
			stop()
		end
		for _, d in gui:GetDescendants() do
			if d:IsA("GuiObject") then
				TweenService:Create(d, TweenInfo.new(0.35), { BackgroundTransparency = 1 }):Play()
				if d:IsA("ImageLabel") then
					TweenService:Create(d, TweenInfo.new(0.35), { ImageTransparency = 1 }):Play()
				elseif d:IsA("TextLabel") then
					TweenService:Create(d, TweenInfo.new(0.35), { TextTransparency = 1 }):Play()
				end
			end
		end
		task.delay(0.4, function()
			gui:Destroy()
			if done then
				done()
			end
		end)
	end)
end

-- risco que cresce de A ate B (em pixels). Rotation gira pelo meio, entao o meio anda junto
local function segment(parent, ax, ay, bx, by, thick, color, z, seconds)
	local len = math.sqrt((bx - ax) ^ 2 + (by - ay) ^ 2)
	local line = frame(parent, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromOffset(ax, ay), Size = UDim2.fromOffset(0, thick), Rotation = math.deg(math.atan2(by - ay, bx - ax)), BackgroundColor3 = color, ZIndex = z })
	animate(seconds, function(_, k)
		local e = 1 - (1 - k) ^ 2
		line.Position = UDim2.fromOffset(ax + (bx - ax) * e / 2, ay + (by - ay) * e / 2)
		line.Size = UDim2.fromOffset(len * e, thick)
	end)
	return line
end

-- REI DEMONIO: o chao racha, fogo sobe, o trono aparece e o Rei surge
local function revealDemon(id, done)
	local gui, bg = revealGui()
	sfx(SFX.slam, 0.6, 1)
	-- rachaduras vermelhas saindo do centro (em zigue-zague, com galhos)
	local size = gui.AbsoluteSize
	local cx, cy = size.X * 0.5, size.Y * 0.62
	for i = 1, 10 do
		local a = math.rad(i * 36 + math.random(-12, 12))
		task.delay(0.1 + i * 0.04, function()
			local x, y = cx, cy
			for step = 1, 4 do
				local turn = a + math.rad(math.random(-25, 25))
				local l = 60 + math.random(0, 70)
				local nx, ny = x + math.cos(turn) * l, y + math.sin(turn) * l
				task.delay((step - 1) * 0.09, segment, gui, x, y, nx, ny, 7 - step, step % 2 == 0 and ORANGE or RED, 5, 0.09)
				if step == 2 then
					local b = turn + math.rad(math.random(0, 1) == 0 and 40 or -40)
					task.delay(0.2, segment, gui, nx, ny, nx + math.cos(b) * 70, ny + math.sin(b) * 70, 3, ORANGE, 5, 0.12)
				end
				x, y = nx, ny
			end
		end)
	end
	task.delay(0.5, function()
		sfx(SFX.fire, 0.7, 0.9)
		-- FOGO em pixel art subindo do chao (fogo classico de grade: cada celula puxa o calor de baixo)
		local W, H = 48, 15
		local cell = math.ceil(size.X / W)
		local FIRE = {
			Color3.fromRGB(60, 6, 12), Color3.fromRGB(110, 12, 18), Color3.fromRGB(160, 20, 24), Color3.fromRGB(210, 40, 28),
			Color3.fromRGB(240, 70, 30), Color3.fromRGB(255, 110, 36), Color3.fromRGB(255, 154, 42), Color3.fromRGB(255, 196, 70),
			Color3.fromRGB(255, 230, 106), Color3.fromRGB(255, 248, 200),
		}
		local heat, cells = {}, {}
		for y = 1, H do
			heat[y], cells[y] = {}, {}
			for x = 1, W do
				heat[y][x] = 0
				cells[y][x] = frame(gui, { Position = UDim2.fromOffset((x - 1) * cell, size.Y - y * cell), Size = UDim2.fromOffset(cell, cell), BackgroundTransparency = 1, ZIndex = 9 })
			end
		end
		local acc = 0
		animate(2.9, function(t, k)
			acc += 1
			if acc % 2 == 1 then
				return -- (30 quadros por segundo basta pro fogo)
			end
			local base = t < 2.3 and #FIRE or 0
			for x = 1, W do
				heat[1][x] = base
			end
			for y = 2, H do
				for x = 1, W do
					local from = heat[y - 1][math.clamp(x + math.random(-1, 1), 1, W)]
					heat[y][x] = math.max(0, from - (math.random() < 0.45 and 1 or 0) - (y > 4 and math.random(0, 1) or 0))
				end
			end
			for y = 1, H do
				for x = 1, W do
					local h = heat[y][x]
					local f = cells[y][x]
					if h <= 0 then
						f.BackgroundTransparency = 1
					else
						f.BackgroundTransparency = 0
						f.BackgroundColor3 = FIRE[h]
					end
				end
			end
		end)
		-- TRONO em pixel art sobe do meio do fogo
		local THRONE = {
			"..o.....ooo.....o..",
			".oro...ogggo...oro.",
			".orro..ogkgo..orro.",
			"..orro.ogggo.orro..",
			"...ordoodddoodro...",
			"...odddddddddddo...",
			"...odrrrrrrrrrdo...",
			"...odrdddkdddrdo...",
			"...odrddkkkddrdo...",
			"...odrdkkwkkdrdo...",
			"...odrddkkkddrdo...",
			"...odrdddkdddrdo...",
			".ooodrrrrrrrrrdooo.",
			"ogggggggggggggggggo",
			"odddddddddddddddddo",
			"orrrrrrrrrrrrrrrrro",
			"ooooooooooooooooooo",
			".odo...........odo.",
			".odo...........odo.",
			".ogo...........ogo.",
			".ooo...........ooo.",
		}
		local TC = { o = Color3.fromRGB(20, 4, 16), d = Color3.fromRGB(58, 12, 30), r = Color3.fromRGB(160, 24, 48), g = Color3.fromRGB(255, 176, 42), k = Color3.fromRGB(255, 58, 58), w = Color3.fromRGB(255, 220, 200) }
		local tp = math.floor(size.Y * 0.028)
		local throne = frame(gui, { AnchorPoint = Vector2.new(0.5, 0), Position = UDim2.new(0.5, 0, 1, 0), Size = UDim2.fromOffset(tp * 19, tp * #THRONE), BackgroundTransparency = 1, ZIndex = 8 })
		for y, line in THRONE do
			for x = 1, #line do
				local c = TC[line:sub(x, x)]
				if c then
					frame(throne, { Position = UDim2.fromOffset((x - 1) * tp, (y - 1) * tp), Size = UDim2.fromOffset(tp, tp), BackgroundColor3 = c, ZIndex = 8 })
				end
			end
		end
		TweenService:Create(throne, TweenInfo.new(0.8, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Position = UDim2.new(0.5, 0, 0.06, 0) }):Play()
	end)
	task.delay(1.6, function()
		bg.BackgroundColor3 = Color3.fromRGB(30, 4, 10)
		flash(ORANGE, 0.5, 0.1)
		sfx(SFX.demon, 0.85, 1.6)
		local stop = revealSlime(gui, id, "REI DEMÔNIO", ORANGE, RED)
		finish(gui, stop, done, 1.8)
	end)
end

-- DRAGAO CELESTIAL: ceu estrelado, uma constelacao de dragao se desenha e ruge
-- constelacao do dragao (pontos em escala de tela) e as ligacoes entre eles
local DRAGON_STARS = {
	{ 0.08, 0.78 }, { 0.16, 0.7 }, { 0.25, 0.74 }, { 0.34, 0.66 }, { 0.42, 0.55 }, -- cauda e corpo
	{ 0.52, 0.5 }, { 0.62, 0.53 }, { 0.7, 0.44 }, { 0.75, 0.32 }, -- pescoco
	{ 0.83, 0.28 }, { 0.9, 0.33 }, { 0.84, 0.36 }, -- cabeca e boca
	{ 0.77, 0.2 }, -- chifre
	{ 0.44, 0.3 }, { 0.36, 0.14 }, { 0.5, 0.2 }, { 0.58, 0.1 }, { 0.6, 0.3 }, -- asa
	{ 0.36, 0.78 }, { 0.6, 0.72 }, -- patas
}
local DRAGON_EDGES = {
	{ 1, 2 }, { 2, 3 }, { 3, 4 }, { 4, 5 }, { 5, 6 }, { 6, 7 }, { 7, 8 }, { 8, 9 }, { 9, 10 }, { 10, 11 }, { 11, 12 }, { 12, 9 },
	{ 9, 13 }, { 5, 14 }, { 14, 15 }, { 15, 16 }, { 16, 17 }, { 17, 18 }, { 18, 6 }, { 4, 19 }, { 7, 20 },
}
local function revealDragon(id, done)
	local gui, bg = revealGui()
	bg.BackgroundColor3 = Color3.fromRGB(6, 8, 30)
	local stars = {}
	for i = 1, 90 do
		stars[i] = frame(gui, { Position = UDim2.fromScale(math.random(), math.random()), Size = UDim2.fromOffset(2 + i % 3, 2 + i % 3), BackgroundColor3 = Color3.new(1, 1, 1), BackgroundTransparency = 1, ZIndex = 2 })
	end
	local twinkle = RunService.RenderStepped:Connect(function()
		for i, s in stars do
			s.BackgroundTransparency = 0.3 + 0.6 * math.abs(math.sin(os.clock() * 2 + i))
		end
	end)
	-- a constelacao se desenha estrela por estrela (e cada ligacao quando as 2 pontas existem)
	local size = gui.AbsoluteSize
	local lit = {}
	for i, a in DRAGON_STARS do
		task.delay(0.2 + i * 0.09, function()
			lit[i] = true
			local dot = round(frame(gui, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(a[1], a[2]), Size = UDim2.fromOffset(4, 4), BackgroundColor3 = Color3.new(1, 1, 1), ZIndex = 6 }))
			TweenService:Create(dot, TweenInfo.new(0.25, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Size = UDim2.fromOffset(i == 12 and 22 or 14, i == 12 and 22 or 14), BackgroundColor3 = i == 12 and Color3.fromRGB(255, 230, 106) or CYAN_L }):Play()
			sfx(SFX.fire, 1.8 + i * 0.04, 0.1)
			for _, e in DRAGON_EDGES do
				local other = e[1] == i and e[2] or (e[2] == i and e[1])
				if other and lit[other] then
					local b = DRAGON_STARS[other]
					segment(gui, b[1] * size.X, b[2] * size.Y, a[1] * size.X, a[2] * size.Y, 3, CYAN, 5, 0.14)
				end
			end
		end)
	end
	task.delay(0.4 + #DRAGON_STARS * 0.09 + 0.35, function()
		sfx(SFX.roar, 1, 2)
		shake(0.8, 0.8)
		flash(CYAN_L, 0.6, 0)
		local stop = revealSlime(gui, id, "DRAGÃO CELESTIAL", CYAN_L, Color3.fromRGB(40, 90, 230))
		finish(gui, function()
			twinkle:Disconnect()
			stop()
		end, done, 1.9)
	end)
end

-- KRAKEN ABISSAL: a tela afunda no mar, tentaculos aparecem e um olho gigante abre
local function revealKraken(id, done)
	local gui, bg = revealGui()
	bg.BackgroundColor3 = Color3.fromRGB(4, 6, 20)
	sfx(SFX.splash, 0.6, 1)
	local water = frame(gui, { AnchorPoint = Vector2.new(0, 1), Position = UDim2.fromScale(0, 1), Size = UDim2.fromScale(1, 0), BackgroundColor3 = Color3.fromRGB(26, 10, 70), ZIndex = 2 })
	local g = Instance.new("UIGradient")
	g.Rotation = 90
	g.Color = ColorSequence.new(Color3.fromRGB(80, 40, 180), Color3.fromRGB(10, 4, 30))
	g.Parent = water
	TweenService:Create(water, TweenInfo.new(0.7, Enum.EasingStyle.Quad), { Size = UDim2.fromScale(1, 1) }):Play()
	task.delay(0.4, sfx, SFX.bubbles, 0.7, 0.8)
	local bubbles = {}
	for i = 1, 30 do
		bubbles[i] = round(frame(gui, { Size = UDim2.fromOffset(6 + i % 5 * 3, 6 + i % 5 * 3), BackgroundColor3 = Color3.fromRGB(200, 180, 255), BackgroundTransparency = 0.4, ZIndex = 4 }))
	end
	-- tentaculos (correntes de bolinhas) entrando dos lados
	local arms = {}
	for side = -1, 1, 2 do
		for k = 1, 2 do
			local arm = {}
			for i = 1, 14 do
				arm[i] = round(frame(gui, { AnchorPoint = Vector2.new(0.5, 0.5), Size = UDim2.fromScale(0.07 - i * 0.0035, 0.07 - i * 0.0035), BackgroundColor3 = TENT_DARK:Lerp(TENT_LIGHT, i / 14), ZIndex = 6 }))
				local r = Instance.new("UIAspectRatioConstraint")
				r.Parent = arm[i]
				if i % 2 == 0 then
					round(frame(arm[i], { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.78), Size = UDim2.fromScale(0.34, 0.34), BackgroundColor3 = SUCKER, ZIndex = 7 }))
				end
			end
			table.insert(arms, { parts = arm, side = side, y = k == 1 and 0.75 or 0.4, phase = k })
		end
	end
	animate(3.4, function(t)
		for i, b in bubbles do
			b.Position = UDim2.fromScale((i * 0.137) % 1 + math.sin(t * 2 + i) * 0.01, 1.05 - ((t * (0.2 + (i % 4) * 0.08) + i * 0.05) % 1.2))
		end
		local reach = math.min(1, math.max(0, (t - 0.6) / 0.8))
		for _, arm in arms do
			for i, p in arm.parts do
				local s = i / #arm.parts
				local x = arm.side < 0 and (-0.05 + s * 0.4 * reach) or (1.05 - s * 0.4 * reach)
				local y = arm.y - math.sin(s * math.pi * 0.9) * 0.18 * reach + math.sin(t * 3 + i * 0.5 + arm.phase) * 0.02
				p.Position = UDim2.fromScale(x, y)
			end
		end
	end)
	-- o OLHO gigante abre no meio
	task.delay(1.5, function()
		sfx(SFX.monster, 0.6, 1.2)
		shake(0.6, 0.8)
		-- olho em pixel art (abre do meio pra fora, igual palpebra)
		local EYE = {
			".......ooooooo.......",
			"....oooyyyyyyyooo....",
			"..ooyyyyyrrrrryyyyoo.",
			".oyyyyyrrrpprrryyyyo.",
			"oyyyyyrrrrpprrrryyyyo",
			"oyyyyrrrrwpprrrrryyyo",
			"oyyyyyrrrrpprrrryyyyo",
			".oyyyyyrrrpprrryyyyo.",
			"..ooyyyyyrrrrryyyyoo.",
			"....oooyyyyyyyooo....",
			".......ooooooo.......",
		}
		local COLORS = { o = Color3.fromRGB(12, 6, 32), y = Color3.fromRGB(255, 230, 106), r = Color3.fromRGB(255, 120, 40), p = Color3.fromRGB(12, 6, 32), w = Color3.new(1, 1, 1) }
		local px = math.floor(gui.AbsoluteSize.Y * 0.032)
		local holder = frame(gui, { AnchorPoint = Vector2.new(0.5, 0.5), Position = UDim2.fromScale(0.5, 0.45), Size = UDim2.fromOffset(px * 21, px * 11), BackgroundTransparency = 1, ZIndex = 10 })
		local rows = {}
		for y, line in EYE do
			rows[y] = {}
			for x = 1, #line do
				local c = COLORS[line:sub(x, x)]
				if c then
					table.insert(rows[y], frame(holder, { Position = UDim2.fromOffset((x - 1) * px, (y - 1) * px), Size = UDim2.fromOffset(px, px), BackgroundColor3 = c, BackgroundTransparency = 1, ZIndex = 10 }))
				end
			end
		end
		local function lid(open)
			-- open 0..1: mostra as linhas a partir do meio (linha 6)
			for y, list in rows do
				local show = math.abs(y - 6) <= open * 5.5
				for _, f in list do
					f.BackgroundTransparency = show and 0 or 1
				end
			end
		end
		animate(0.35, function(_, k)
			lid(k)
		end)
		task.delay(1, function()
			animate(0.18, function(_, k)
				lid(1 - k)
			end)
		end)
	end)
	task.delay(2.8, function()
		flash(Color3.fromRGB(150, 100, 235), 0.5, 0.1)
		sfx(SFX.splash, 0.8, 0.9)
		local stop = revealSlime(gui, id, "KRAKEN ABISSAL", Color3.fromRGB(220, 180, 255), Color3.fromRGB(90, 40, 200))
		finish(gui, stop, done, 1.8)
	end)
end

_G.SlimeDivineReveal = { demonio = revealDemon, dragaoceleste = revealDragon, kraken = revealKraken }

-- so no Studio: atributo "TesteDivino" no jogador local roda um efeito (ex: "summon:kraken" ou "ult:rugido")
if RunService:IsStudio() then
	player:GetAttributeChangedSignal("TesteDivino"):Connect(function()
		local what, id = tostring(player:GetAttribute("TesteDivino")):match("(%a+):(%a+)")
		local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
		if what == "summon" and _G.SlimeDivineReveal[id] then
			_G.SlimeDivineReveal[id](id, function() end)
		elseif what == "ult" and root and _G.SlimeUlts and _G.SlimeUlts[id] then
			_G.SlimeUlts[id](root.Position - Vector3.new(0, 2.5, 0), id == "rugido" and 75 or 14, 4, player)
		end
	end)
end
