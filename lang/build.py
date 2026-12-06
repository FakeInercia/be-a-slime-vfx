import glob, html
rows = {}
for f in sorted(glob.glob('t*.tsv'), key=lambda p: int(p[1:-4])):
    for line in open(f, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip(): continue
        parts = line.split('\t')
        if len(parts) != 3: print('BAD', f, line[:60]); continue
        rows[parts[0]] = parts
out = ['-- gerado de lang/*.tsv: pt -> {en, es}', 'return {']
for k in sorted(rows):
    pt, en, es = rows[k]
    out.append('{[==[%s]==],[==[%s]==],[==[%s]==]},' % (pt, en, es))
out.append('}')
open('SlimeLangData.lua', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
src = '\n'.join(out) + '\n'
x = '<roblox version="4"><Item class="ModuleScript" referent="RBX1"><Properties><string name="Name">SlimeLangData</string><ProtectedString name="Source"><![CDATA[' + src.replace(']]>', ']]]]><![CDATA[>') + ']]></ProtectedString></Properties></Item></roblox>'
open('/mnt/user-data/outputs/SlimeLangData.rbxmx', 'w', encoding='utf-8').write(x)
print(len(rows))
