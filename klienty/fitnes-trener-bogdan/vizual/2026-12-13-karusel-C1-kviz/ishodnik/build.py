# Карусель C1 13.12 «квіз»: текст парсится из teksty/2026-12-13-karusel-C1-kviz.md
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2026-12-13-karusel-C1-kviz.md',encoding='utf-8').read()
def slide(n):
    m=re.search(r'### Слайд %d[^\n]*\n(.*?)(?=\n### |\n---|\n## )'%n,MD,re.S); b=m.group(1)
    def f(k):
        mm=re.search(r'- \*\*'+k+r'[^*]*?:\*\* ?(.+)',b); return mm.group(1).strip() if mm else ''
    return b,f
CSS=open(D+'/base.css.txt').read()
EXTRA='''
.tag{font:600 26px Montserrat;color:#B3B3B3;letter-spacing:3px;text-transform:uppercase;margin-bottom:22px}
.eh{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:18px}
.yn{display:flex;gap:22px;margin-top:40px}
.yn span{display:flex;align-items:center;gap:14px;font:700 32px Montserrat;letter-spacing:2px}
.yn i{width:52px;height:52px;border:3px solid #fff;border-radius:6px;display:block}
.yn span:first-child{color:#E1141B}
.key{margin-top:30px;display:flex;flex-direction:column;gap:18px}
.key div{background:#161616;border:2px solid #2E2E2E;border-radius:6px;padding:22px 28px;font:500 30px/1.38 Montserrat}
.key b{display:block;font:700 44px/1.1 Oswald;color:#E1141B;margin-bottom:8px;text-transform:uppercase}
.key div:last-child{border-color:#A50E14}
.cap{font:600 28px/1.4 Montserrat;color:#B3B3B3}
'''
CSS=CSS.replace('</style>',EXTRA+'</style>')
S=[];T=8
def red(t,w): return t.replace(w,f'<span class="r">{w}</span>',1) if w else t
def K(id,inner,n,bg):
    S.append(f'<div class="s k" id="{id}">{bg}<div class="num">{n:02d} / {T:02d}</div>{inner}<div class="nick">@konoplyanik2.0</div></div>')
G='<div class="glow"></div>'
# 1
b,f=slide(1)
K('k1',f'<div class="ph" style="background-image:url(21.jpg);background-size:2898px auto;background-position:-794px -682px"></div><div class="gb"></div><div class="wrap" style="bottom:150px"><div class="tag">▸ {f("Надзаголовок")}</div><h1 style="font-size:96px;line-height:1.02">{red(f("Заголовок"),"ТРЕНЕР")}</h1><div class="cap" style="margin-top:22px;color:#fff">{f("Под заголовком")}</div></div><div class="pill">ГОРТАЙ →</div>',1,'')
for n in range(2,7):
    b,f=slide(n)
    h=f("Заголовок"); t=f("Текст")
    K(f'k{n}',f'<div class="wrap mid"><div class="eh">{f("Надзаголовок").replace(" З 5"," / 5")}</div><h2 style="font-size:{78 if len(h)>48 else 86}px;line-height:1.04">{h}</h2><div class="body" style="font-size:34px;margin-top:28px">{t}</div><div class="yn"><span><i></i>ТАК</span><span><i></i>НІ</span></div></div>',n,G)
b,f=slide(7)
blocks=[f("Блок 1"),f("Блок 2"),f("Блок 3")]
def kb(s):
    a,_,c=s.partition(' — '); return f'<div><b>{a}</b>{c}</div>'
K('k7',f'<div class="wrap mid"><div class="eh">{f("Надзаголовок")}</div><h2 style="font-size:88px">{red(f("Заголовок"),"«ТАК»")}</h2><div class="key">{"".join(kb(x) for x in blocks)}</div></div>',7,G)
b,f=slide(8)
K('k8',f'<div class="ph" style="background-image:url(24.jpg);left:380px;background-size:2512px auto;background-position:-1300px -694px"></div><div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A0A0A 40%,rgba(10,10,10,.75) 55%,rgba(10,10,10,0) 78%)"></div><div style="position:absolute;inset:0;background:linear-gradient(0deg,#0A0A0A 38%,rgba(10,10,10,.6) 48%,rgba(10,10,10,0) 62%)"></div><div class="wrap" style="top:170px;right:400px"><h2 style="font-size:104px">{red(f("Заголовок"),"«ФОРМА»")}</h2></div><div class="wrap" style="bottom:140px"><div class="body" style="font-size:35px;margin:0">{f("Текст")}</div><div class="cap" style="margin-top:28px;color:#fff"><span class="r">●</span> {f("Строка внизу")}</div></div>',8,'')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,9)],open(D+'/ids.json','w'))
