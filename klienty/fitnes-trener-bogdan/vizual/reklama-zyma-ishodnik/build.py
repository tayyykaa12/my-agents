# Таргет Богдана, зима (08.12.2026): рекламный пост 1080x1350, варианты A/B
import json, os, random
D = os.path.dirname(os.path.abspath(__file__))
random.seed(7)

def snow(n=170):
    out = []
    for _ in range(n):
        x, y = random.uniform(0, 1080), random.uniform(0, 1350)
        r = random.choice([2, 2, 3, 3, 4, 5, 7])
        o = random.uniform(.35, .9) if r < 6 else random.uniform(.15, .35)
        b = 0 if r < 5 else 2
        out.append(f'<i style="left:{x:.0f}px;top:{y:.0f}px;width:{r}px;height:{r}px;opacity:{o:.2f};filter:blur({b}px)"></i>')
    return '<div class="snow">' + ''.join(out) + '</div>'

CSS = '''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700&family=Marck+Script&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#333}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;background:#0A0A0A;color:#fff;font-family:Montserrat;margin-bottom:20px}
.ph{position:absolute;inset:0;background-size:cover}
.shade{position:absolute;inset:0}
.snow i{position:absolute;border-radius:50%;background:#fff}
.h{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:.98;letter-spacing:.005em}
.r{color:#E1141B}
.lab{font:700 22px Montserrat;letter-spacing:.18em;text-transform:uppercase;color:#B3B3B3}
.sub{font:600 34px/1.3 Montserrat;color:#B3B3B3}
.pts{margin-top:20px;display:flex;flex-direction:column;gap:12px}
.pts div{font-family:Oswald;font-weight:600;font-size:46px;text-transform:uppercase;line-height:1;display:flex;align-items:center;gap:20px}
.pts div:before{content:'';width:0;height:0;border-left:20px solid #E1141B;border-top:13px solid transparent;border-bottom:13px solid transparent;flex:none}
.cta{display:inline-flex;align-items:center;background:linear-gradient(90deg,#E1141B,#A50E14);padding:20px 34px;font-family:Oswald;font-weight:700;font-size:46px;text-transform:uppercase;transform:rotate(-2deg);box-shadow:0 10px 30px rgba(0,0,0,.45)}
.nick{font:500 26px Montserrat;color:#B3B3B3;margin-top:22px}
.scr{font-family:'Marck Script';color:#fff;font-size:64px;transform:rotate(-6deg);display:inline-block}
</style></head><body>'''

T = json.load(open(D + '/text.json', encoding='utf-8'))
S = []
def add(i, html): S.append((i, f'<div class="s" id="{i}">{html}</div>'))

def block(t, top=None):
    return (f'<div style="position:absolute;left:72px;right:72px;bottom:66px">'
            f'<div class="h" style="font-size:{t["hsize"]}px">{t["h"]}</div>'
            f'<div class="sub" style="margin-top:26px">{t["sub"]}</div>'
            '<div class="pts">' + ''.join(f'<div>{p}</div>' for p in t['pts']) + '</div>'
            f'<div style="margin-top:44px;display:flex;align-items:center;gap:28px;flex-wrap:wrap"><div class="cta">{t["cta"]}</div><div class="nick" style="margin:0">@konoplyanik2.0</div></div></div>')

# A: Богдан зимой, лицо сверху, текст снизу
a = T['A']
add('a', '<img src="bogdan-zyma.jpg" style="position:absolute;left:-60px;top:-470px;width:1200px;filter:grayscale(.2) contrast(1.08) brightness(.85)">'
    '<div class="shade" style="background:linear-gradient(180deg,rgba(10,10,10,.1) 0%,rgba(10,10,10,0) 25%,rgba(92,10,13,.5) 44%,#0A0A0A 60%,#0A0A0A 100%)"></div>'
    + snow(230) + block(a, 650))
# B: ночь, снег под фонарём, без фото Богдана
b = T['B']
add('b', '<div class="ph" style="background-image:url(snig.jpg);background-size:1080px auto;background-position:center -330px;filter:saturate(1.1) brightness(.95)"></div>'
    '<div class="shade" style="background:linear-gradient(180deg,rgba(10,10,10,0) 0%,rgba(10,10,10,.25) 30%,rgba(10,10,10,.85) 55%,#0A0A0A 75%)"></div>'
    + snow(90) + block(b, 560))
open(D + '/k.html', 'w', encoding='utf-8').write(CSS + ''.join(h for _, h in S) + '</body></html>')
json.dump([i for i, _ in S], open(D + '/ids.json', 'w'))
print(len(S))
