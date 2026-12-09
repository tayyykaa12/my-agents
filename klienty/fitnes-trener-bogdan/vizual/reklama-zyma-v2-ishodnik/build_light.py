# Таргет Богдана, зима v3 «світла» (09.12.2026): засніжена ялинка + матова панель, за референсом директора
import json, os, random
D = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(D + '/text.json', encoding='utf-8'))
FLAKE = '<svg viewBox="0 0 40 40" width="{s}" height="{s}"><g stroke="#C9CCD1" stroke-width="2.4" stroke-linecap="round"><path d="M20 3v34M5.3 11.5l29.4 17M5.3 28.5l29.4-17"/><path d="M15 6l5 4 5-4M15 34l5-4 5 4"/></g></svg>'
CSS = '''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700&family=Marck+Script&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#333}
.s{position:relative;width:1080px;overflow:hidden;font-family:Montserrat;margin-bottom:20px;background:#e9e9e9}
.ph{position:absolute;inset:-20px;background:url(yalynka.jpg) center/cover;filter:blur(1.5px) brightness(1.03) saturate(1.1)}
.panel{position:absolute;border-radius:30px;background:rgba(255,255,255,.58);backdrop-filter:blur(16px) saturate(1.1);-webkit-backdrop-filter:blur(16px);border:2px solid rgba(255,255,255,.85);box-shadow:0 20px 60px rgba(60,50,30,.18)}
.lab{position:absolute;font:700 23px Montserrat;letter-spacing:.16em;text-transform:uppercase;color:#0A0A0A;display:flex;align-items:center;gap:14px}
.lab:before{content:'';border-left:18px solid #E1141B;border-top:11px solid transparent;border-bottom:11px solid transparent}
.h{position:absolute;font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:.96;color:#0A0A0A}
.h .r{color:#E1141B}
.scr{position:absolute;font-family:'Marck Script';color:#A50E14;transform:rotate(-6deg);white-space:nowrap}
.sub{position:absolute;font:600 30px Montserrat;color:#3A3A3A}
.pts{position:absolute;display:flex;flex-direction:column;gap:18px}
.pts div{font:700 var(--ps)/1.1 Montserrat;color:#0A0A0A;display:flex;align-items:center;gap:20px}
.pts div:before{content:'';border-left:22px solid #E1141B;border-top:14px solid transparent;border-bottom:14px solid transparent;flex:none}
.bog{position:absolute;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent 98%);mask-image:linear-gradient(180deg,#000 70%,transparent 98%);filter:drop-shadow(0 18px 40px rgba(40,30,20,.35))}
.rib{position:absolute;background:linear-gradient(90deg,#E1141B,#A50E14);color:#fff;font:700 36px Oswald;text-transform:uppercase;letter-spacing:.03em;padding:14px 30px;transform:rotate(-3deg);box-shadow:0 12px 28px rgba(165,14,20,.35);white-space:nowrap}
.cta{position:absolute;height:120px;border-radius:20px;background:linear-gradient(90deg,#E1141B,#A50E14);color:#fff;display:flex;align-items:center;justify-content:center;font:700 48px Oswald;text-transform:uppercase;letter-spacing:.02em;box-shadow:0 16px 36px rgba(165,14,20,.4)}
.foot{position:absolute;left:0;right:0;text-align:center;font:600 25px Montserrat;color:#3A3A3A}
.foot b{color:#0A0A0A}
.fl{position:absolute;filter:drop-shadow(0 1px 2px rgba(0,0,0,.15))}
.snow i{position:absolute;border-radius:50%;background:#fff}
</style></head><body>'''
def snow(n,H,seed):
    random.seed(seed); o=[]
    for _ in range(n):
        x,y=random.uniform(0,1080),random.uniform(0,H); r=random.choice([3,4,5,6,9,12])
        o.append(f'<i style="left:{x:.0f}px;top:{y:.0f}px;width:{r}px;height:{r}px;opacity:{random.uniform(.5,.95):.2f};filter:blur({0 if r<6 else 2}px)"></i>')
    return '<div class="snow">'+''.join(o)+'</div>'
S=[]
def frame(i,H,t,L):
    pts=''.join(f'<div>{p}</div>' for p in t['pts'])
    P=L['pad']; px,py,pw,ph=P
    bw=round(L['bh']*767/1079)
    h=(f'<div class="s" id="{i}" style="height:{H}px"><div class="ph"></div>'+snow(L['sn'],H,len(i))+
       f'<div class="panel" style="left:{px}px;top:{py}px;width:{pw}px;height:{ph}px"></div>'
       f'<div class="fl" style="left:{px+pw//2-24}px;top:{py-26}px">{FLAKE.format(s=52)}</div>'
       f'<img class="bog" src="bogdan-hudi.png" style="height:{L["bh"]}px;left:{1080-L["br"]-bw}px;top:{H-L["bb"]-L["bh"]}px">'
       f'<div class="lab" style="left:{px+48}px;top:{L["lt"]}px">{t["lab"]}</div>'
       f'<div class="h" style="left:{px+44}px;top:{L["ht"]}px;font-size:{L["hs"]}px">{t["h"]}</div>'
       f'<div class="scr" style="left:{px+70}px;top:{L["st"]}px;font-size:{L["ss"]}px">{t["scr"]}</div>'
       f'<div class="sub" style="left:{px+48}px;top:{L["subt"]}px;font-size:{L["subs"]}px">{t["sub"]}</div>'
       f'<div class="pts" style="left:{px+48}px;top:{L["pt"]}px;--ps:{L["ps"]}px">{pts}</div>'
       f'<div class="rib" style="left:{px+20}px;top:{L["rt"]}px;font-size:{L["rs"]}px">{t["rib"]}</div>'
       f'<div class="cta" style="left:{px+28}px;width:{pw-56}px;top:{L["ct"]}px">{t["cta"]} →</div>'
       f'<div class="foot" style="top:{L["ft"]}px">Тренер, кінезіотерапевт · <b>@konoplyanik2.0</b></div></div>')
    S.append((i,h))
P45=dict(pad=(56,56,968,1238),sn=60,bh=720,br=-80,bb=170,lt=110,ht=160,hs=108,st=468,ss=64,subt=580,subs=30,pt=632,ps=38,rt=878,rs=34,ct=1040,ft=1186)
P916=dict(pad=(56,236,968,1400),sn=90,bh=820,br=-120,bb=420,lt=300,ht=356,hs=110,st=670,ss=70,subt=790,subs=34,pt=848,ps=44,rt=1126,rs=38,ct=1330,ft=1474)
for k in T:
    frame('l'+k.lower()+'45',1350,T[k],P45); frame('l'+k.lower()+'916',1920,T[k],P916)
open(D+'/kl.html','w',encoding='utf-8').write(CSS+''.join(h for _,h in S)+'</body></html>')
json.dump([i for i,_ in S],open(D+'/idsl.json','w')); print(len(S))
