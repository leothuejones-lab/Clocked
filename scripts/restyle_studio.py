"""Give Clocked Studio (the private graphics tool) the new look: stopwatch logo, new fonts, no background stripes.
Usage: python restyle_studio.py path/to/studio.html  (edits in place)"""
import re, sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
def R(a, b, count=1):
    global s
    n = s.count(a); assert n == count, f'expected {count}x, found {n}x: {a[:90]}'
    s = s.replace(a, b)
def RX(pat, rep, count=1):
    global s
    s, n = re.subn(pat, rep, s); assert n == count, f'regex {pat[:70]}: {n}x'

DISP, BODY = 'Sofia Sans Extra Condensed', 'Schibsted Grotesk'
R('family=Teko:wght@500;600;700&family=Archivo:wght@500;600;700;800',
  'family=Sofia+Sans+Extra+Condensed:wght@600;700;800&family=Schibsted+Grotesk:wght@500;600;700;800')
R('--display:"Teko","Arial Narrow",sans-serif;', f'--display:"{DISP}","Arial Narrow",sans-serif;')
R('--body:"Archivo","Helvetica Neue",Arial,sans-serif;', f'--body:"{BODY}","Helvetica Neue",Arial,sans-serif;')
s = s.replace('Teko, Arial Narrow, sans-serif', f'"{DISP}", Arial Narrow, sans-serif')
s = s.replace('Archivo, Arial, sans-serif', f'"{BODY}", Arial, sans-serif')
s = re.sub(r'px Teko\b', f'px "{DISP}"', s)
s = re.sub(r'px Archivo\b', f'px "{BODY}"', s)
assert 'Teko' not in s and 'Archivo' not in s, 'old font left'

# logo: the game's stopwatch wordmark instead of CLOCK + yellow ED slab (two graphics draw it)
MARK = ("{const INK=c.fillStyle,ACC='#FFD23F',k=96/118,cw=c.measureText('CL').width,ox=60+cw+8*k,oy=128-78.5*k;"
        "c.fillText('CL',60,128);c.save();c.translate(ox,oy);c.scale(k,k);c.fillStyle=INK;c.fillRect(25,-6,18,9);c.save();c.translate(54,8);c.rotate(40*Math.PI/180);c.fillRect(-4.5,-4,9,8);c.restore();"
        "c.beginPath();c.arc(34,44,32,0,Math.PI*2);c.lineWidth=11;c.strokeStyle=INK;c.stroke();c.beginPath();c.moveTo(34,44);c.lineTo(52,24);c.lineWidth=9;c.lineCap='round';c.strokeStyle=ACC;c.stroke();"
        "c.beginPath();c.arc(34,44,6,0,Math.PI*2);c.fillStyle=ACC;c.fill();c.restore();c.fillStyle=INK;c.fillText('CKED',ox+78*k,128)}")
RX(r"c\.fillText\('CLOCK',60,128\);\n(\s*)const cw=c\.measureText\('CLOCK'\)\.width;slab\(60\+cw\+6,52,112,86,'#FFD23F'\);c\.fillStyle='#101C15';c\.fillText\('ED',60\+cw\+22,128\);",
   lambda m: MARK + ';\n' + m.group(1), count=2)
R('<h1>Clock<span>ed</span> Studio</h1>', '<h1>Clocked Studio</h1>')

# no background stripes
R("c.fillStyle='rgba(255,255,255,.03)';for(let x=0;x<WD;x+=128)c.fillRect(x,0,64,HT);", '', count=2)
# form labels: sentence case, no spaced-out caps
R('label{display:flex;flex-direction:column;gap:5px;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;',
  'label{display:flex;flex-direction:column;gap:5px;font-size:12.5px;font-weight:700;')
p.write_text(s); print('restyled', p, len(s))
