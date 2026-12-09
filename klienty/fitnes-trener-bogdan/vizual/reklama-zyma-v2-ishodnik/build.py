# Таргет Богдана, зима v2 (08.12.2026), композиция по референсу «Школа харчування»
import json, os, random
D = os.path.dirname(os.path.abspath(__file__))

def snow(n, H, seed):
    random.seed(seed); out = []
    for _ in range(n):
        x, y = random.uniform(0, 1080), random.uniform(0, H)
        r = random.choice([2, 2, 3, 3, 4, 5, 8])
        o = random.uniform(.3, .85) if r < 6 else random.uniform(.12, .3)
        out.append(f'<i style="left:{x:.0f}px;top:{y:.0f}px;width:{r}px;height:{r}px;opacity:{o:.2f};filter:blur({0 if r<5 else 2}px)"></i>')
    return '<div class="snow">' + ''.join(out) + '</div>'

CSS = '''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Montserrat:wght@500;600;700;800&family=Marck+Script&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#333}
.s{position:relative;width:1080px;overflow:hidden;background:#0A0A0A;color:#fff;font-family:Montserrat;margin-bottom:20px}
.ph{position:absolute;inset:0;background:url(fon.jpg) 62% 40%/cover;filter:saturate(1.15) brightness(1)}
.shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,10,.9) 0%,rgba(10,10,10,.78) 40%,rgba(10,10,10,.4) 66%,rgba(10,10,10,0) 88%,rgba(10,10,10,0) 100%),linear-gradient(180deg,rgba(10,10,10,.45) 0%,rgba(10,10,10,0) 28%,rgba(10,10,10,0) 55%,rgba(10,10,10,.75) 78%,#0A0A0A 96%)}
.glow{position:absolute;inset:0;background:radial-gradient(900px 760px at 100% 0%,rgba(225,20,27,.55),rgba(92,10,13,.45) 40%,rgba(10,10,10,0) 72%),radial-gradient(700px 600px at 0% 100%,rgba(92,10,13,.35),rgba(10,10,10,0) 70%)}
.snow i{position:absolute;border-radius:50%;background:#fff}
.circ{position:absolute;border-radius:50%;background:url(stezhka.jpg) center/cover;box-shadow:0 0 0 10px rgba(225,20,27,.9),0 0 0 22px rgba(225,20,27,.18),0 30px 80px rgba(0,0,0,.6)}
.lab{position:absolute;left:72px;font:700 24px Montserrat;letter-spacing:.16em;text-transform:uppercase;color:#fff;display:flex;align-items:center;gap:14px}
.lab:before{content:'';border-left:18px solid #E1141B;border-top:11px solid transparent;border-bottom:11px solid transparent}
.h{position:absolute;left:68px;font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:.96;text-shadow:0 6px 30px rgba(0,0,0,.5)}
.h .r{color:#E1141B;text-shadow:0 0 28px rgba(0,0,0,.95),0 3px 10px rgba(0,0,0,.9)}
.scr{position:absolute;font-family:'Marck Script';color:#fff;transform:rotate(-6deg);white-space:nowrap;text-shadow:0 4px 20px rgba(0,0,0,.7)}
.sub{position:absolute;left:72px;font:600 30px Montserrat;color:rgba(255,255,255,.88);text-shadow:0 2px 12px rgba(0,0,0,.9)}
.pts{position:absolute;left:72px;display:flex;flex-direction:column;gap:20px}
.pts div{font:700 var(--ps)/1.1 Montserrat;display:flex;align-items:center;gap:22px;text-shadow:0 3px 14px rgba(0,0,0,.8)}
.pts div:before{content:'';border-left:22px solid #E1141B;border-top:14px solid transparent;border-bottom:14px solid transparent;flex:none}
.bog{position:absolute;-webkit-mask-image:linear-gradient(180deg,#000 62%,transparent 94%);mask-image:linear-gradient(180deg,#000 62%,transparent 94%);filter:drop-shadow(-14px 0 30px rgba(0,0,0,.75))}
.rib{position:absolute;background:linear-gradient(90deg,#E1141B,#A50E14);font:700 38px Oswald;text-transform:uppercase;letter-spacing:.03em;padding:16px 34px;transform:rotate(-3deg);box-shadow:0 14px 34px rgba(0,0,0,.55);white-space:nowrap}
.cta{position:absolute;left:56px;right:56px;height:124px;border-radius:20px;background:linear-gradient(90deg,#E1141B,#A50E14);display:flex;align-items:center;justify-content:center;font:700 50px Oswald;text-transform:uppercase;letter-spacing:.02em;box-shadow:0 18px 40px rgba(225,20,27,.35)}
.foot{position:absolute;left:0;right:0;text-align:center;font:600 26px Montserrat;color:#B3B3B3}
.foot b{color:#fff}
</style></head><body>'''

T = json.load(open(D + '/text.json', encoding='utf-8'))
S = []
def frame(i, H, t, L):
    pts = ''.join(f'<div>{p}</div>' for p in t['pts'])
    html = (f'<div class="s" id="{i}" style="height:{H}px"><div class="ph"></div><div class="shade"></div><div class="glow" style="opacity:.55"></div>'
        f'<div class="circ" style="width:{L["cd"]}px;height:{L["cd"]}px;right:{L["cr"]}px;top:{L["ct"]}px"></div>'
        + snow(L['sn'], H, len(i)) +
        f'<img class="bog" src="bogdan-hudi.png" style="height:{L["bh"]}px;right:{L["br"]}px;bottom:{L["bb"]}px">'
        f'<div class="lab" style="top:{L["lt"]}px">{t["lab"]}</div>'
        f'<div class="h" style="top:{L["ht"]}px;font-size:{L["hs"]}px">{t["h"]}</div>'
        f'<div class="scr" style="left:{L["sl"]}px;top:{L["st"]}px;font-size:{L["ss"]}px">{t["scr"]}</div>'
        f'<div class="sub" style="top:{L["subt"]}px;font-size:{L["subs"]}px">{t["sub"]}</div>'
        f'<div class="pts" style="top:{L["pt"]}px;--ps:{L["ps"]}px">{pts}</div>'
        f'<div class="rib" style="left:{L["rl"]}px;top:{L["rt"]}px;font-size:{L["rs"]}px">{t["rib"]}</div>'
        f'<div class="cta" style="bottom:{L["cb"]}px">{t["cta"]} →</div>'
        f'<div class="foot" style="bottom:{L["fb"]}px">Тренер, кінезіотерапевт · <b>@konoplyanik2.0</b></div></div>')
    S.append((i, html))

P45 = dict(cd=440, cr=-140, ct=-150, sn=120, bh=730, br=-80, bb=150, lt=78, ht=140, hs=118,
           sl=96, st=498, ss=70, subt=650, subs=30, pt=702, ps=40, rl=30, rt=930, rs=34, cb=86, fb=36)
P916 = dict(cd=560, cr=-190, ct=-230, sn=170, bh=840, br=-130, bb=380, lt=262, ht=330, hs=116,
            sl=96, st=665, ss=74, subt=790, subs=36, pt=850, ps=46, rl=30, rt=1200, rs=40, cb=400, fb=346)
for k in T:
    frame(k.lower() + '45', 1350, T[k], P45)
    frame(k.lower() + '916', 1920, T[k], P916)
open(D + '/k.html', 'w', encoding='utf-8').write(CSS + ''.join(h for _, h in S) + '</body></html>')
json.dump([i for i, _ in S], open(D + '/ids.json', 'w'))
print(len(S))
