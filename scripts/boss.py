import sys
p, g = sys.argv[1], sys.argv[2]
h = open(p, encoding='utf-8').read()
def rep(old, new):
    global h
    assert h.count(old) == 1, old[:60]
    h = h.replace(old, new)
# 1) Final Boss Friday = deep cuts (0-1 Pro Bowls/All-Stars, no All-Pro, real career), starting Jan 8 so today's game isn't changed
rep("const ids=pool==='week'?WKSORT.slice(0,DIFF.special.wk):POOLS[pool].filter(id=>DIFF.special[pool](A[id]));",
    "const boss=sp.theme==='Final Boss Friday'&&etDate()>'2027-01-01';"
    "const ids=pool==='week'?WKSORT.slice(0,DIFF.special.wk):POOLS[pool].filter(id=>boss?(A[id].pb<=1&&!A[id].ap&&A[id].games>=" + g + "):DIFF.special[pool](A[id]));")
rep("let best=null,bh=-1;for(const id of ids){", "let best=null,bh=-1;if(boss)best=bossPick(ids,sp.day);else for(const id of ids){")
rep("function etDate(){",
    "/* boss pick: same player all day, and no repeats until the whole pool has been used */"
    "function mix32(h){h^=h>>>16;h=Math.imul(h,0x85ebca6b);h^=h>>>13;h=Math.imul(h,0xc2b2ae35);h^=h>>>16;return h>>>0}"
    "function bossPick(ids,day){const used=new Set();let pick=null;for(let d=day%7;d<=day;d+=7){if(used.size>=ids.length)used.clear();let b=null,bh=-1;for(const id of ids){if(used.has(id))continue;const x=mix32(fnv(id)^Math.imul(d+1,0x9E3779B1));if(x>bh){bh=x;b=id}}used.add(b);pick=b}return pick}\n"
    "function etDate(){")
# 2) photo: no real silhouette at the start (hair/shape gave it away). Generic outline until 3 misses, then heavier blur
rep(".pcard.s0 .bust img{filter:brightness(0) opacity(.94)}", ".pcard.s0 .bust img{display:none}.pcard .bust svg.gen{display:none}.pcard.s0 .bust svg.gen{display:block}")
rep(".pcard.s1 .bust img{filter:blur(14px) brightness(.55)}", ".pcard.s1 .bust img{filter:blur(26px) brightness(.5)}")
rep(".pcard.s2 .bust img{filter:blur(6px) brightness(.8)}", ".pcard.s2 .bust img{filter:blur(12px) brightness(.75)}")
rep("if(ok){b.innerHTML='';b.appendChild(ok);", "if(ok){b.innerHTML=SIL.replace('<svg ','<svg class=\"gen\" ');b.appendChild(ok);")
# 3) Diehard practice: no stars either (it was serving Banchero-level All-Stars)
rep("die:{label:'Diehard',act:p=>true,ret:p=>true,", "die:{label:'Diehard',act:p=>p.pb<=1&&!p.ap&&p.games>=" + g + ",ret:p=>!p.hof&&p.pb<=2,")
open(p, 'w', encoding='utf-8').write(h)
print('patched', p)
