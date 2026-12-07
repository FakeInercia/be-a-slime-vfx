s=open('Slimedivinos.client.lua').read()
assert ']]>' not in s
open('/mnt/user-data/outputs/Slimedivinos.rbxmx','w').write('<roblox version="4"><Item class="LocalScript" referent="RBX0"><Properties><string name="Name">Slimedivinos</string><ProtectedString name="Source"><![CDATA['+s+']]></ProtectedString></Properties></Item></roblox>')
