"""Strip the AI-design tells from a Clocked template (NFL or NBA colors) and swap the fonts.
Usage: python restyle.py path/to/template.html  (edits in place)"""
import re, sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
def R(a, b, count=1):
    global s
    n = s.count(a); assert n == count, f'expected {count}x, found {n}x: {a[:90]}'
    s = s.replace(a, b)
def RX(pat, rep, count=1):
    global s
    s, n = re.subn(pat, rep, s); assert n == count, f'regex {pat[:70]}: {n}x'

# fonts: Teko/Archivo -> Sofia Sans Extra Condensed / Schibsted Grotesk
DISP, BODY = 'Sofia Sans Extra Condensed', 'Schibsted Grotesk'
R('family=Teko:wght@500;600;700&family=Archivo:wght@500;600;700;800',
  'family=Sofia+Sans+Extra+Condensed:wght@600;700;800&family=Schibsted+Grotesk:wght@500;600;700;800')
R('--display:"Teko","Oswald","Arial Narrow",sans-serif;', f'--display:"{DISP}","Arial Narrow",sans-serif;')
R('--body:"Archivo","Helvetica Neue",Arial,sans-serif;', f'--body:"{BODY}","Helvetica Neue",Arial,sans-serif;')
s = s.replace('Teko, Arial Narrow, sans-serif', f'"{DISP}", Arial Narrow, sans-serif')
s = s.replace('Archivo, Arial, sans-serif', f'"{BODY}", Arial, sans-serif')
R("['700 96px Teko','600 40px Teko','800 24px Archivo','600 24px Archivo']",
  f"['700 96px \"{DISP}\"','600 40px \"{DISP}\"','800 24px \"{BODY}\"','600 24px \"{BODY}\"']")
assert 'Teko' not in s and 'Archivo' not in s, 'old font left'

# logo: one color, no slab behind "ed"
WATCH = ('<svg class="watch" viewBox="-4 -7 76 89" aria-hidden="true"><rect x="25" y="-6" width="18" height="9" rx="2" fill="currentColor"/>'
         '<rect x="50" y="4" width="9" height="8" rx="2" fill="currentColor" transform="rotate(40 54 8)"/>'
         '<circle cx="34" cy="44" r="32" fill="none" stroke="currentColor" stroke-width="11"/>'
         '<path d="M34 44 L52 24" style="stroke:var(--chyron)" stroke-width="9" stroke-linecap="round"/><circle cx="34" cy="44" r="6" style="fill:var(--chyron)"/></svg>')
R('<h1>Clock<span class="s"><i>ed</i></span></h1>', f'<h1 aria-label="Clocked"><span class="wm">CL{WATCH}CKED</span></h1>')
R('h1 .s i{', '.wm{white-space:nowrap}.wm .watch{height:.754em;width:auto;margin:0 .05em 0 .034em;vertical-align:-.03em}\nh1 .s i{')
# share graphic: same mark, drawn on the canvas
R("c.fillText('CLOCK',60,128);", "{const INK=c.fillStyle,ACC=getComputedStyle(document.documentElement).getPropertyValue('--chyron').trim(),k=96/118,cw=c.measureText('CL').width,ox=60+cw+8*k,oy=128-78.5*k;"
  "c.fillText('CL',60,128);c.save();c.translate(ox,oy);c.scale(k,k);c.fillStyle=INK;c.fillRect(25,-6,18,9);c.save();c.translate(54,8);c.rotate(40*Math.PI/180);c.fillRect(-4.5,-4,9,8);c.restore();"
  "c.beginPath();c.arc(34,44,32,0,Math.PI*2);c.lineWidth=11;c.strokeStyle=INK;c.stroke();c.beginPath();c.moveTo(34,44);c.lineTo(52,24);c.lineWidth=9;c.lineCap='round';c.strokeStyle=ACC;c.stroke();"
  "c.beginPath();c.arc(34,44,6,0,Math.PI*2);c.fillStyle=ACC;c.fill();c.restore();c.fillStyle=INK;c.fillText('CKED',ox+78*k,128)}")
RX(r"const cw=c\.measureText\('CLOCK'\)\.width;slab\(c,60\+cw\+6,52,112,86,'#[0-9A-Fa-f]{6}'\);c\.fillStyle='#[0-9A-Fa-f]{6}';c\.fillText\('ED',60\+cw\+22,128\);", "")

# small spaced-out ALL CAPS labels -> sentence case
for sel in ['.meta{', '.pcard .tag{', '.clue .k{', '.locked{', '.stat span{', '.mc-note{', '.left{', '.view em{', '.sgrid span{', '.k2{']:
    i = next(m.start() for m in re.finditer(re.escape(sel), s) if 'uppercase' in s[m.start():s.index('}', m.start())]
             and (m.start() == 0 or s[m.start()-1] in '}\n '))
    j = s.index('}', i); rule = s[i:j]
    new = re.sub(r'letter-spacing:\.\d+em;?', '', rule).replace('text-transform:uppercase;', '').replace(';text-transform:uppercase', '')
    new = re.sub(r'font-size:1[01](\.5)?px', 'font-size:12.5px', new)
    new = re.sub(r'font:800 11px', 'font:700 12.5px', new)
    new = new.replace('font-weight:800', 'font-weight:700')
    s = s[:i] + new + s[j:]

# stripes: page background lines, team-color edge on the position badge, stripe on the share graphic's name bar
RX(r"background-image:repeating-linear-gradient\(90deg,rgba\(255,255,255,\.028\) 0 64px,transparent 64px 128px\);", "")
R(";box-shadow:-5px 0 0 var(--team2,#111)}", "}")
RX(r"c\.fillStyle='#[0-9A-Fa-f]{6}';c\.fillRect\(X,Y\+CH-100,9,72\);", "")
RX(r"c\.fillStyle='rgba\(255,255,255,\.03\)';for\(let x=0;x<W;x\+=128\)c\.fillRect\(x,0,64,H\);", "")
R("slab(c,X+CW-pw-30,Y+CH-92,10,70,tc.c2);", "")
R("padding:8px 10px;border-left:4px solid var(--miss);", "padding:8px 10px;")
R(".g.skip{border-left-color:rgba(255,255,255,.3)}", "")
R(";border-left:5px solid var(--chyron);", ";")
R("gap:10px;border-left:4px solid transparent}", "gap:10px}")
R(";border-left-color:var(--chyron)}", "}")
# the new display face is lighter than Teko at the same weight
R(".stat b{display:block;font-family:var(--display);font-weight:600;", ".stat b{display:block;font-family:var(--display);font-weight:800;")
p.write_text(s); print('restyled', p, len(s))
