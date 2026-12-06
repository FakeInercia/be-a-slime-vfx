----------------------------------------------------------------
-- TRADUCAO (PT -> EN / ES)
-- Todo texto do jogo e escrito em portugues. Este script vigia os textos da tela
-- (PlayerGui e BillboardGui/SurfaceGui do mapa) e troca pelo idioma escolhido
-- (atributo CfgIdioma: "pt", "en" ou "es"). O dicionario fica em ReplicatedStorage.SlimeLangData
-- (gerado das planilhas lang/*.tsv).
----------------------------------------------------------------
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local player = Players.LocalPlayer
local DATA = require(ReplicatedStorage:WaitForChild("SlimeLangData"))

-- desfaz os escapes do jeito que estavam no codigo (\n, \", \\)
local function decode(s)
	return (s:gsub("\\(.)", function(c)
		if c == "n" then
			return "\n"
		elseif c == "t" then
			return "\t"
		end
		return c
	end))
end

-- numeros viram {n} (ex: "+15% de dano" -> "+{n}% de dano"), guardando os valores
local function normalize(s)
	local nums = {}
	s = s:gsub("{[vn]}", "\1")
	local out = s:gsub("%d[%d%.,:]*", function(run)
		local tail = run:match("[%.,:]+$") or ""
		table.insert(nums, run:sub(1, #run - #tail))
		return "{n}" .. tail
	end)
	out = out:gsub("\1", function()
		table.insert(nums, "{n}")
		return "{n}"
	end)
	return out, nums
end

local exact = { en = {}, es = {} }
local templ = { en = {}, es = {} }
local frags = {} -- pedacos para traduzir dentro de frases montadas por codigo
for _, row in DATA do
	local pt, en, es = decode(row[1]), decode(row[2]), decode(row[3])
	if not (pt:find("{[vn]}")) then
		exact.en[pt] = en
		exact.es[pt] = es
		local trimmed = pt:match("^%s*(.-)%s*$")
		if #trimmed >= 4 and not pt:find("\n") then
			table.insert(frags, pt)
		end
	end
	local key, nums = normalize(pt)
	if #nums > 0 then
		local nen, nums2 = normalize(en)
		local nes, nums3 = normalize(es)
		if #nums2 == #nums then
			templ.en[key] = nen
		end
		if #nums3 == #nums then
			templ.es[key] = nes
		end
	end
end
table.sort(frags, function(a, b)
	return #a > #b
end)

local function isLetter(byte)
	return byte and (byte >= 128 or (byte >= 65 and byte <= 90) or (byte >= 97 and byte <= 122))
end

local function fill(template, nums)
	local i = 0
	return (template:gsub("{n}", function()
		i += 1
		return nums[i] or ""
	end))
end

local translateLine
local function lookup(lang, s)
	local hit = exact[lang][s]
	if hit then
		return hit
	end
	local key, nums = normalize(s)
	if #nums > 0 then
		local t = templ[lang][key]
		if t then
			return fill(t, nums)
		end
	end
	return nil
end

local function fragments(lang, s)
	local marks, changed = {}, false
	for _, pt in frags do
		local start = 1
		while true do
			local i, j = s:find(pt, start, true)
			if not i then
				break
			end
			local okLeft = not (isLetter(s:byte(i - 1)) and isLetter(pt:byte(1)))
			local okRight = not (isLetter(s:byte(j + 1)) and isLetter(pt:byte(#pt)))
			if okLeft and okRight then
				table.insert(marks, exact[lang][pt])
				local tag = "\2" .. #marks .. "\3"
				s = s:sub(1, i - 1) .. tag .. s:sub(j + 1)
				start = i + #tag
				changed = true
			else
				start = i + 1
			end
		end
	end
	if not changed then
		return nil
	end
	return (s:gsub("\2(%d+)\3", function(n)
		return marks[tonumber(n)]
	end))
end

function translateLine(lang, s)
	if not s:find("[%a\128-\255]") then
		return s -- so numeros/simbolos
	end
	local hit = lookup(lang, s)
	if hit then
		return hit
	end
	-- espacos em volta
	local lead, core, trail = s:match("^(%s*)(.-)(%s*)$")
	if core ~= s and core ~= "" then
		hit = lookup(lang, core)
		if hit then
			return lead .. hit .. trail
		end
	end
	-- novidades: "• [PATCH] texto"
	local bullet, rest = core:match("^(•%s*)(.+)$")
	bullet = bullet or ""
	rest = rest or core
	local tag, body = rest:match("^(%[%u+%]%s*)(.+)$")
	if tag or bullet ~= "" then
		local inner = lookup(lang, body or rest)
		if inner then
			return lead .. bullet .. (tag or "") .. inner .. trail
		end
	end
	return fragments(lang, s) or s
end

local cache = { en = {}, es = {} }
local cacheSize = 0
local function translate(lang, text)
	if lang == "pt" or text == "" then
		return text
	end
	local c = cache[lang][text]
	if c then
		return c
	end
	local result = lookup(lang, text)
	if not result then
		if text:find("<[^>]+>") then -- RichText: traduz so o texto entre as tags
			local parts, pos = {}, 1
			while pos <= #text do
				local i, j = text:find("<[^>]*>", pos)
				local piece = text:sub(pos, (i or #text + 1) - 1)
				if piece ~= "" then
					table.insert(parts, translateLine(lang, piece))
				end
				if not i then
					break
				end
				table.insert(parts, text:sub(i, j)) -- a tag fica igual
				pos = j + 1
			end
			result = table.concat(parts)
		elseif text:find("\n") then
			local lines = {}
			for line in (text .. "\n"):gmatch("(.-)\n") do
				table.insert(lines, translateLine(lang, line))
			end
			result = table.concat(lines, "\n")
		else
			result = translateLine(lang, text)
		end
	end
	if cacheSize > 6000 then
		cache = { en = {}, es = {} }
		cacheSize = 0
	end
	cache[lang][text] = result
	cacheSize += 1
	return result
end

----------------------------------------------------------------
-- IDIOMA ATUAL: o salvo (CfgIdioma) ou, na primeira vez, o idioma do Roblox do jogador
----------------------------------------------------------------
local function currentLang()
	local saved = player:GetAttribute("CfgIdioma")
	if saved == "pt" or saved == "en" or saved == "es" then
		return saved
	end
	local locale = string.lower(player.LocaleId or "")
	if locale:sub(1, 2) == "pt" then
		return "pt"
	elseif locale:sub(1, 2) == "es" then
		return "es"
	end
	return "en"
end
local lang = currentLang()
_G.SlimeLang = { translate = function(text)
	return translate(lang, text)
end, lang = function()
	return lang
end }

----------------------------------------------------------------
-- VIGIA DOS TEXTOS
----------------------------------------------------------------
local original = setmetatable({}, { __mode = "k" }) -- texto em portugues de cada label
local written = setmetatable({}, { __mode = "k" }) -- o que este script escreveu por ultimo

local function apply(obj)
	local pt = original[obj]
	if pt == nil then
		return
	end
	local out = translate(lang, pt)
	if obj.Text ~= out then
		written[obj] = out
		obj.Text = out
	end
end

local function track(obj)
	if original[obj] ~= nil then
		return
	end
	if not (obj:IsA("TextLabel") or obj:IsA("TextButton")) then
		return
	end
	original[obj] = obj.Text
	apply(obj)
	obj:GetPropertyChangedSignal("Text"):Connect(function()
		local now = obj.Text
		if now == written[obj] then
			return -- fui eu que escrevi
		end
		original[obj] = now
		apply(obj)
	end)
end

local function watch(root)
	for _, d in root:GetDescendants() do
		track(d)
	end
	root.DescendantAdded:Connect(track)
end

watch(player:WaitForChild("PlayerGui"))
watch(workspace)

player:GetAttributeChangedSignal("CfgIdioma"):Connect(function()
	local nextLang = currentLang()
	if nextLang == lang then
		return
	end
	lang = nextLang
	for obj in original do
		if obj.Parent then
			apply(obj)
		end
	end
end)
