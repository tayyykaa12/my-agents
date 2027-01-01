# Карусель C2 1.01: текст из teksty/2027-01-01-karusel-C2-ne-karay-sebe.md
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2027-01-01-karusel-C2-ne-karay-sebe.md',encoding='utf-8').read()
def slide(n):
    b=re.search(r'### Слайд %d[^\n]*\n(.*?)(?=\n### |\nОбъём)'%n,MD,re.S).group(1)
    def f(k):
        m=re.search(r'- \*\*'+k+r'[^\n]*?:\*\* (.*)',b); return m.group(1).strip() if m else ''
    return f,b
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;|>)([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s)
    s=re.sub(r'(\d) (?=[А-Яа-яІіЇїЄєҐґ])',r'\1&nbsp;',s)
    s=s.replace('3–4','<span style="white-space:nowrap">3–4</span>')
    return re.sub(r' (\S+)$',r'&nbsp;\1',s).replace(' —','&nbsp;—')
def red(h,p): assert p in h,(h,p); return h.replace(p,f'<span class="r">{p}</span>')
CSS=open(D+'/base.css.txt').read().replace('</style>','''
.eh{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:26px}
.prog{position:absolute;left:72px;right:72px;top:40px;height:6px;background:#2E2E2E;z-index:3}.prog i{display:block;height:100%;background:#E1141B}
.top{position:absolute;left:72px;right:72px;top:200px;z-index:4}
h1,h2{line-height:1.08!important}
.tx{font:500 39px/1.5 Montserrat;margin-top:44px}
</style>''')
S=[]
def K(i,inner,bg=''): S.append(f'<div class="s k k{i}" id="k{i}">{bg}{inner}<div class="nick">@konoplyanik2.0</div></div>')
f,_=slide(1)
K(1,f"""<div class="ph" style="background-image:url(38.jpg);background-size:1080px auto;background-position:60px -90px;bottom:auto;height:900px;filter:brightness(.85) contrast(1.08) saturate(.9)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,0) 38%,rgba(10,10,10,.92) 56%,#0A0A0A 63%)"></div>
<div style="position:absolute;inset:0;height:900px;background:#5C0A0D;mix-blend-mode:multiply;opacity:.4"></div>
<div class="wrap" style="bottom:130px"><h1 style="font-size:104px">СВЯТА <span class="r">НЕ ТРЕБА</span><br>ВІДПРАЦЬОВУВАТИ</h1>
<h2 style="font-size:48px;margin-top:26px">{NB(red(f('Заголовок уровень 2'),'4'))}</h2>
<div style="font:600 30px/1.4 Montserrat;color:#B3B3B3;margin-top:24px;margin-right:230px">{NB(f('Под заголовком'))}</div></div><div class="pill">ГОРТАЙ →</div>""")
RED={2:'О 23:00',3:'ВОДА',4:'ЯК У ВІВТОРОК',5:'НЕ СТИРАЄ',6:'ЯК ЧАСТИНУ ОБІДУ',7:'СПЕРШУ СОН'}
for n in range(2,8):
    f,_=slide(n)
    K(n,f'<div class="prog"><i style="width:{(n-1)/7*100:.0f}%"></i></div><div class="top"><div class="eh">{f("Надзаголовок")}</div><h2 style="font-size:82px">{red(f("Заголовок").replace(" —","&nbsp;—"),RED[n]).replace("О 23:00","О&nbsp;23:00")}</h2><div class="tx">{NB(f("Текст"))}</div></div>','<div class="glow"></div>')
f,_=slide(8)
K(8,f"""<div class="ph" style="background-image:url(28.jpg);background-size:auto 1350px;background-position:-230px 0;left:520px"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A0A0A 48%,rgba(10,10,10,.75) 58%,rgba(10,10,10,0) 72%)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(0deg,#0A0A0A 0,rgba(10,10,10,0) 25%)"></div>
<div class="wrap" style="top:170px;right:470px"><h2 style="font-size:80px">{red(f('Заголовок'),'ГОЛОД')}</h2><div style="font:500 36px/1.48 Montserrat;margin-top:36px">{NB(f('Текст'))}</div>
<div style="font:700 36px/1.4 Montserrat;margin-top:40px;border:3px solid #A50E14;padding:24px 26px;background:#0A0A0A">{NB(f('Призыв'))}</div></div>""")
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,9)],open(D+'/ids.json','w'))
