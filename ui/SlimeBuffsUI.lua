--[[
	SLIME SURVIVORS - BONUS ATIVOS (pilulas coloridas)
	Tipo: ModuleScript (nome: SlimeBuffsUI) | Onde: ReplicatedStorage
	Buffs.row(parent, position, alignRight) cria uma fileira que se atualiza sozinha:
	  SORTE 5X (evento global, com o tempo que falta), VIP e PREMIUM.
	A sorte vem de ReplicatedStorage: "SorteGlobal" (multiplicador) e "SorteAte" (os.time do fim, 0 = sem fim).
]]
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local player = Players.LocalPlayer

local Buffs = {}
local FONT = Enum.Font.FredokaOne
local INK = Color3.fromRGB(27, 20, 40)

local function new(class, props, parent)
	local o = Instance.new(class)
	for k, v in props do
		o[k] = v
	end
	o.Parent = parent
	return o
end

-- icones em pixel art (cada letra = uma cor)
local ICONS = {
	sorte = { rows = {
		"...oo.oo...", "..oGGoGGo..", "..oGgGgGo..", "oo.oGgGo.oo", "oGGooGooGGo", "oGgGGwGGgGo",
		"oGGooGooGGo", "oo.oGgGo.oo", "..oGgGgGo..", "..oGGodGo..", "...oo.d.o..", ".....d.....",
	}, pal = { o = Color3.fromRGB(20, 70, 30), G = Color3.fromRGB(90, 220, 100), g = Color3.fromRGB(50, 160, 70), w = Color3.fromRGB(255, 240, 140), d = Color3.fromRGB(60, 120, 50) } },
	vip = { rows = {
		"o....o....o", "oy..oyo..yo", "oyy.oyo.yyo", "oyyyoyoyyyo", "oyyyyyyyyyo", "oyryybyygyo",
		"oyyyyyyyyyo", "oYYYYYYYYYo", "ooooooooooo",
	}, pal = { o = Color3.fromRGB(90, 60, 10), y = Color3.fromRGB(255, 215, 80), Y = Color3.fromRGB(220, 150, 30), r = Color3.fromRGB(230, 60, 80), b = Color3.fromRGB(80, 160, 255), g = Color3.fromRGB(120, 230, 120) } },
	premium = { rows = {
		".....o.....", "....owo....", "....owo....", "oooowwwoooo", "owwwwwwwwwo", ".owwwbwwwo.",
		"..owwwwwo..", "..owwowwo..", ".owwo.owwo.", ".ooo...ooo.",
	}, pal = { o = Color3.fromRGB(40, 50, 90), w = Color3.fromRGB(225, 235, 255), b = Color3.fromRGB(120, 170, 255) } },
}
local function icon(kind, px, parent)
	local data = ICONS[kind]
	local holder = new("Frame", { BackgroundTransparency = 1, Size = UDim2.fromOffset(#data.rows[1] * px, #data.rows * px) }, parent)
	for y, row in data.rows do
		for x = 1, #row do
			local c = data.pal[row:sub(x, x)]
			if c then
				new("Frame", { BorderSizePixel = 0, BackgroundColor3 = c, Size = UDim2.fromOffset(px, px), Position = UDim2.fromOffset((x - 1) * px, (y - 1) * px) }, holder)
			end
		end
	end
	return holder
end

local function label(parent, str, size, color, order)
	local t = new("TextLabel", {
		BackgroundTransparency = 1, Font = FONT, Text = str, TextSize = size, TextColor3 = color,
		AutomaticSize = Enum.AutomaticSize.X, Size = UDim2.new(0, 0, 1, 0), LayoutOrder = order,
	}, parent)
	new("UIStroke", { Color = INK, Thickness = math.max(1, math.floor(size / 11)), Transparency = 0.15 }, t)
	return t
end

local function fmtLeft(seconds)
	seconds = math.max(0, math.floor(seconds))
	local h, m, s = math.floor(seconds / 3600), math.floor(seconds % 3600 / 60), seconds % 60
	return h > 0 and string.format("%d:%02d:%02d", h, m, s) or string.format("%02d:%02d", m, s)
end
local function multText(m)
	return (m % 1 == 0) and tostring(math.floor(m)) or string.format("%.1f", m)
end

-- uma pilula: [icone] TITULO  descricao  [tempo]
local function pill(parent, kind, bg, edge, titleColor, height, order)
	local p = new("Frame", {
		BackgroundColor3 = bg, BackgroundTransparency = 0.08, BorderSizePixel = 0, AutomaticSize = Enum.AutomaticSize.X,
		Size = UDim2.fromOffset(0, height), LayoutOrder = order, Visible = false,
	}, parent)
	new("UICorner", { CornerRadius = UDim.new(0, height // 2) }, p)
	local st = new("UIStroke", { Color = edge, Thickness = 3, ApplyStrokeMode = Enum.ApplyStrokeMode.Border }, p)
	new("UIPadding", { PaddingLeft = UDim.new(0, 8), PaddingRight = UDim.new(0, 14) }, p)
	new("UIListLayout", { FillDirection = Enum.FillDirection.Horizontal, VerticalAlignment = Enum.VerticalAlignment.Center, Padding = UDim.new(0, 8), SortOrder = Enum.SortOrder.LayoutOrder }, p)
	local px = math.max(2, math.floor((height - 8) / 12))
	local ic = icon(kind, px, p)
	ic.LayoutOrder = 1
	local size = math.floor(height * 0.5)
	local title = label(p, "", size + 2, titleColor, 2)
	local desc = label(p, "", size - 2, Color3.fromRGB(240, 240, 250), 3)
	local timer = label(p, "", size, Color3.fromRGB(255, 240, 150), 4)
	return { frame = p, stroke = st, title = title, desc = desc, timer = timer, icon = ic }
end

-- fileira de bonus ativos. big = versao grande (tela do Summon); vertical = uma embaixo da outra (menu)
-- opts.only = { sorte = true, vip = true, premium = true } (quais mostrar); opts.short = descricao curta (so o Summon)
-- opts.height = altura das pilulas
function Buffs.row(parent, position, anchor, big, vertical, opts)
	opts = opts or {}
	local height = opts.height or (big and 46 or (vertical and 28 or 34))
	local row = new("Frame", {
		BackgroundTransparency = 1, Position = position, AnchorPoint = anchor or Vector2.zero,
		Size = UDim2.fromOffset(0, height), AutomaticSize = vertical and Enum.AutomaticSize.XY or Enum.AutomaticSize.X,
	}, parent)
	new("UIListLayout", {
		FillDirection = vertical and Enum.FillDirection.Vertical or Enum.FillDirection.Horizontal, VerticalAlignment = Enum.VerticalAlignment.Center,
		Padding = UDim.new(0, vertical and 4 or 10), SortOrder = Enum.SortOrder.LayoutOrder,
	}, row)
	local luck = pill(row, "sorte", Color3.fromRGB(20, 60, 30), Color3.fromRGB(120, 255, 130), Color3.fromRGB(150, 255, 150), height, 1)
	luck.desc.Text = "Summon, baús e cartas mais raros"
	local vip = pill(row, "vip", Color3.fromRGB(60, 44, 10), Color3.fromRGB(255, 205, 60), Color3.fromRGB(255, 220, 90), height, 2)
	vip.title.Text = "VIP"
	vip.desc.Text = opts.short and "-10% Summon" or "+25% moedas · +10% diamantes · -10% Summon"
	local premium = pill(row, "premium", Color3.fromRGB(30, 38, 70), Color3.fromRGB(170, 200, 255), Color3.fromRGB(200, 220, 255), height, 3)
	premium.title.Text = "PREMIUM"
	premium.desc.Text = "-10% Summon"

	local lastSecond = -1
	local conn
	conn = RunService.Heartbeat:Connect(function()
		if not row.Parent then
			conn:Disconnect()
			return
		end
		local mult = ReplicatedStorage:GetAttribute("SorteGlobal") or 1
		local only = opts.only
		luck.frame.Visible = mult > 1 and (not only or only.sorte == true)
		vip.frame.Visible = player:GetAttribute("VIP") == true and (not only or only.vip == true)
		premium.frame.Visible = player.MembershipType == Enum.MembershipType.Premium and (not only or only.premium == true)
		if mult > 1 then
			local t = os.clock()
			local color = Color3.fromHSV((t * 0.25) % 1, 0.5, 1) -- borda arco-iris na sorte
			luck.stroke.Color = color
			luck.icon.Rotation = math.sin(t * 3) * 10
			local now = os.time()
			if now ~= lastSecond then
				lastSecond = now
				luck.title.Text = "SORTE " .. multText(mult) .. "X" .. (opts.short and " ATIVA!" or "")
				local untilT = ReplicatedStorage:GetAttribute("SorteAte") or 0
				luck.timer.Text = untilT > 0 and ("⏱ " .. fmtLeft(untilT - now)) or ""
			end
		end
	end)
	return row
end

return Buffs
