"""Add the NFL | NBA switch so both games live on one site: NFL at /, NBA at /nba/.
Usage: python add_switch.py nfl|nba path/to/template.html  (edits in place)"""
import sys, pathlib
sport, path = sys.argv[1], pathlib.Path(sys.argv[2]); s = path.read_text()
assert sport in ('nfl', 'nba')
def R(a, b, count=1):
    global s
    n = s.count(a); assert n == count, f'expected {count}x, found {n}x: {a[:90]}'
    s = s.replace(a, b)
HOME = 'https://playclocked.pages.dev/'   # NFL lives at the site root; NBA at /nba/

R('.icons{', '.sport{display:flex;gap:8px;margin:0 0 14px}.sport a{font:700 13px var(--body);text-decoration:none;'
  'border:1.5px solid rgba(255,255,255,.28);color:var(--chalk);padding:5px 16px;transform:skewX(var(--skew))}'
  '.sport a.on{background:var(--chalk);color:var(--turf);border-color:var(--chalk);pointer-events:none}\n.icons{')
nfl_href, nba_href = ('./', 'nba/') if sport == 'nfl' else (HOME, './')
R('<div class="wrap">', f'<div class="wrap">\n  <nav class="sport" aria-label="Sport"><a href="{nfl_href}" data-s="nfl"{" class=\"on\"" if sport == "nfl" else ""}>NFL</a>'
  f'<a href="{nba_href}" data-s="nba"{" class=\"on\"" if sport == "nba" else ""}>NBA</a></nav>')
# remember the last sport picked: the site root sends NBA players straight to /nba/
js = ("<script>(function(){var S='" + sport + "';try{"
      + ("if(!location.search&&!location.hash&&localStorage.getItem('clk-sport')==='nba'){location.replace('nba/');return}" if sport == 'nfl' else '')
      + "localStorage.setItem('clk-sport',S)}catch(e){}"
      "document.addEventListener('DOMContentLoaded',function(){var a=document.querySelectorAll('.sport a');"
      + ("if(location.pathname.indexOf('/nba')===0)a[0].href='../';" if sport == 'nba' else '')
      + "a.forEach(function(x){x.addEventListener('click',function(){try{localStorage.setItem('clk-sport',x.dataset.s)}catch(e){}})})})})();</script>\n")
R('<title>', js + '<title>')
if sport == 'nba':   # same site as the NFL game now: keep NBA streaks and stats in their own saved keys
    R('localStorage.getItem(k)', "localStorage.getItem('nba:'+k)")
    R('localStorage.setItem(k,', "localStorage.setItem('nba:'+k,")
path.write_text(s); print('switch added', sport, path, len(s))
