# Карусель C2 15.12 «індивідуально»: текст парсится из teksty/2026-12-15-karusel-C2-individualno.md
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2026-12-15-karusel-C2-individualno.md',encoding='utf-8').read()
def slide(n):
    m=re.search(r'### Слайд %d[^\n]*\n(.*?)(?=\n### |\n---|\n## )'%n,MD,re.S); b=m.group(1)
    def f(k):
        mm=re.search(r'- \*\*'+k+r'[^*]*?:\*\* ?(.+)',b); return mm.group(1).strip() if mm else ''
    return b,f
CSS=open(D+'/base.css.txt').read()
EXTRA='''
.tag{font:600 26px Montserrat;color:#B3B3B3;letter-spacing:3px;text-transform:uppercase;margin-bottom:22px}
.eh{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:18px}
.warn{margin-top:36px;border:2px solid #A50E14;background:#161616;border-radius:6px;padding:22px 28px;font:500 29px/1.38 Montserrat;color:#fff}
.warn b{display:block;font:700 24px Montserrat;letter-spacing:3px;color:#E1141B;margin-bottom:8px}
.cap{font:600 28px/1.4 Montserrat;color:#B3B3B3}
'''
CSS=CSS.replace('</style>',EXTRA+'</style>')
S=[];T=7
def red(t,w): return t.replace(w,f'<span class="r">{w}</span>',1) if w else t
def K(id,inner,n,bg):
    S.append(f'<div class="s k" id="{id}">{bg}<div class="num">{n:02d} / {T:02d}</div>{inner}<div class="nick">@konoplyanik2.0</div></div>')
G='<div class="glow"></div>'
b,f=slide(1)
h=f("Заголовок")
K('k1',f'<div class="ph" style="background-image:url(17.jpg);background-size:3024px auto;background-position:-316px -124px"></div><div class="gb"></div><div class="wrap" style="bottom:150px"><div class="tag">▸ {f("Надзаголовок")}</div><h1 style="font-size:92px;line-height:1.04">{red(h,"«ІНДИВІДУАЛЬНО»")}</h1><div class="cap" style="margin-top:22px;color:#fff">{f("Под заголовком")}</div></div><div class="pill">ГОРТАЙ →</div>',1,'')
for n in range(2,7):
    b,f=slide(n)
    h=f("Заголовок"); t=f("Текст"); w=f("Внизу")
    lab,_,rest=w.partition(':')
    K(f'k{n}',f'<div class="wrap mid"><div class="eh">{f("Надзаголовок").replace(" З 5"," / 5")}</div><h2 style="font-size:{68 if len(h)>52 else 76}px;line-height:1.05">{h}</h2><div class="body" style="font-size:33px;margin-top:26px">{t}</div><div class="warn"><b>{lab.strip()}</b>{rest.strip()}</div></div>',n,G)
b,f=slide(7)
K('k7',f'<div class="ph" style="background-image:url(22.jpg);left:380px;background-size:4830px auto;background-position:-2348px -1880px"></div><div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A0A0A 40%,rgba(10,10,10,.75) 55%,rgba(10,10,10,0) 78%)"></div><div style="position:absolute;inset:0;background:linear-gradient(0deg,#0A0A0A 46%,rgba(10,10,10,.6) 56%,rgba(10,10,10,0) 68%)"></div><div class="wrap" style="top:150px;right:360px"><h2 style="font-size:80px">{red(f("Заголовок"),"«ФОРМА»")}</h2></div><div class="wrap" style="bottom:140px"><div class="body" style="font-size:33px;margin:0">{f("Текст")}</div><div class="cap" style="margin-top:26px;color:#fff"><span class="r">●</span> {f("Строка внизу")}</div></div>',7,'')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,8)],open(D+'/ids.json','w'))
