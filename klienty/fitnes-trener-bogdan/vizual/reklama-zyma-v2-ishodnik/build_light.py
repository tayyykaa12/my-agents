# Таргет Богдана, зима v3 «світла» (09.12.2026): засніжена ялинка + матова панель, за референсом директора
import json, os, random
D = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(D + '/text_light.json', encoding='utf-8'))
FLAKE = '<svg viewBox="0 0 40 40" width="{s}" height="{s}"><g stroke="#C9CCD1" stroke-width="2.4" stroke-linecap="round"><path d="M20 3v34M5.3 11.5l29.4 17M5.3 28.5l29.4-17"/><path d="M15 6l5 4 5-4M15 34l5-4 5 4"/></g></svg>'
CSS = '''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700&family=Marck+Script&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#333}
.s{position:relative;width:1080px;overflow:hidden;font-family:Montserrat;margin-bottom:20px;background:#e9e9e9}
.ph{position:absolute;inset:-20px;background:url(yalynka.jpg) center/cover;filter:blur(1.5px) brightness(1.03) saturate(1.1)}
.panel{position:absolute;border-radius:30px;background:rgba(255,255,255,.58);backdrop-filter:blur(16px) saturate(1.1);-webkit-backdrop-filter:blur(16px);border:2px solid rgba(255,255,255,.85);box-shadow:0 20px 60px rgba(60,50,30,.18)}
.lab{position:absolute;font:600 21px Montserrat;letter-spacing:.2em;text-transform:uppercase;color:#4A4A4A;display:flex;align-items:center;gap:14px}
.lab:before{content:'';width:10px;height:10px;border-radius:50%;background:#E1141B}
.h{position:absolute;font-family:Oswald;font-weight:600;text-transform:uppercase;line-height:1.0;letter-spacing:.005em;color:#0A0A0A}
.h .r{color:#E1141B}
.scr{position:absolute;font-family:'Marck Script';color:#A50E14;transform:rotate(-4deg);white-space:nowrap}
.sub{position:absolute;font:500 26px Montserrat;color:#555;letter-spacing:.01em}
.pts{position:absolute;display:flex;flex-direction:column;gap:14px}
.lim{position:absolute;font:600 var(--ls) Montserrat;color:#E1141B;letter-spacing:.02em;display:flex;align-items:center;gap:10px}
.lim:before{content:'';width:12px;height:12px;border-radius:50%;background:#E1141B}
.pts div{font:600 var(--ps)/1.18 Montserrat;color:#141414;display:flex;align-items:flex-start;gap:18px}
.pts div:before{content:'';flex:none;width:calc(var(--ps)*.95);height:calc(var(--ps)*.95);margin-top:calc(var(--ps)*.1);border-radius:50%;background:#E1141B url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='white' stroke-width='2.6' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/70% no-repeat}
.bog{position:absolute}
.rule{position:absolute;height:1.5px;background:rgba(10,10,10,.14)}
.disc{position:absolute;display:flex;align-items:center;gap:16px}
.disc b{font:600 var(--ds) Oswald;color:#E1141B;line-height:.9;letter-spacing:-.01em}
.disc span{font:600 calc(var(--ds)*.27)/1.25 Montserrat;color:#141414;text-transform:uppercase;letter-spacing:.05em}
.cta{position:absolute;border-radius:999px;background:#0A0A0A;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 14px 0 48px;font:600 var(--cs) Oswald;text-transform:uppercase;letter-spacing:.03em;box-shadow:0 14px 34px rgba(0,0,0,.22)}
.cta i{font-style:normal;width:calc(var(--ch) - 28px);height:calc(var(--ch) - 28px);border-radius:50%;background:#E1141B;display:flex;align-items:center;justify-content:center;font:600 calc(var(--cs)*1.05) Montserrat}
.foot{position:absolute;left:0;right:0;text-align:center;font:500 23px Montserrat;color:#4A4A4A;letter-spacing:.02em}
.foot b{color:#0A0A0A;font-weight:600}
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
       f'<div class="panel" style="left:{px}px;top:{py}px;width:{pw}px;height:{ph}px"></div>'+
       (f'<div class="fl" style="left:{px+pw//2-24}px;top:{py-70}px">{FLAKE.format(s=52)}</div>' if py>100 else '')+
       f'<img class="bog" src="bogdan-hudi-fade.png" style="height:{L["bh"]}px;left:{1080-L["br"]-bw}px;top:{H-L["bb"]-L["bh"]}px">'
       f'<div class="lab" style="left:{px+48}px;top:{L["lt"]}px">{t["lab"]}</div>'
       f'<div class="h" style="left:{px+44}px;top:{L["ht"]}px;font-size:{round(L["hs"]*t.get("hsk",1))}px">{t["h"]}</div>'
       f'<div class="scr" style="left:{px+70}px;top:{L["st"]}px;font-size:{L["ss"]}px">{t["scr"]}</div>'
       f'<div class="sub" style="left:{px+48}px;top:{L["subt"]}px;font-size:{L["subs"]}px">{t["sub"]}</div>'
       f'<div class="pts" style="left:{px+48}px;top:{L["pt"]}px;--ps:{L["ps"]}px">{pts}</div>'
       f'<div class="rule" style="left:{px+48}px;width:{L["rw"]}px;top:{L["dt"]-24}px"></div>'
       f'<div class="disc" style="left:{px+48}px;top:{L["dt"]}px;--ds:{L["ds"]}px"><b>−30%</b><span>{t["disc"]}</span></div>'
       f'<div class="lim" style="left:{px+48}px;top:{L["lt2"]}px;--ls:{L["ls"]}px">{t.get("lim","")}</div>'
       f'<div class="cta" style="left:{px+44}px;width:{pw-88}px;top:{L["ct"]}px;height:{L["ch"]}px;--ch:{L["ch"]}px;--cs:{L["cs"]}px">{t["cta"]}<i>→</i></div>'
       f'<div class="foot" style="top:{L["ft"]}px">Тренер, кінезіотерапевт · <b>@konoplyanik2.0</b></div></div>')
    S.append((i,h))
P45=dict(pad=(56,56,968,1238),sn=50,bh=720,br=-80,bb=170,lt=116,ht=166,hs=94,st=440,ss=52,subt=500,subs=26,pt=548,ps=29,rw=470,dt=904,ds=92,lt2=1008,ls=26,ct=1074,ch=104,cs=38,ft=1212)
P916=dict(pad=(56,236,968,1400),sn=80,bh=800,br=-165,bb=420,lt=306,ht=360,hs=104,st=664,ss=56,subt=730,subs=29,pt=782,ps=34,rw=500,dt=1188,ds=104,lt2=1306,ls=30,ct=1384,ch=116,cs=42,ft=1532)
for k in T:
    frame('l'+k.lower()+'45',1350,T[k],P45); frame('l'+k.lower()+'916',1920,T[k],P916)
open(D+'/kl.html','w',encoding='utf-8').write(CSS+''.join(h for _,h in S)+'</body></html>')
json.dump([i for i,_ in S],open(D+'/idsl.json','w')); print(len(S))
