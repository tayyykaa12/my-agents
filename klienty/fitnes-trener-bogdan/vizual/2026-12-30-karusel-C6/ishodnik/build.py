# Карусель C6 30.12: текст из teksty/2026-12-30-karusel-C6-pislya-testuvannya.md
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2026-12-30-karusel-C6-pislya-testuvannya.md',encoding='utf-8').read()
def slide(n):
    m=re.search(r'### Слайд %d[^\n]*\n(.*?)(?=\n### |\n---|\n## |\nОбъём)'%n,MD,re.S); b=m.group(1)
    def f(k):
        mm=re.search(r'- \*\*'+k+r'[^*]*?:\*\* ?(.*)',b); return mm.group(1).strip() if mm else ''
    paras=[x.strip() for x in re.findall(r'^  (\*\*.+)$',b,re.M)]
    return f,paras
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;|>)([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s)
    s=re.sub(r'(\d) (?=[А-Яа-яІіЇїЄєҐґ])',r'\1&nbsp;',s)
    s=re.sub(r' (\S+)$',r'&nbsp;\1',s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s)
    return s.replace(' —','&nbsp;—').replace('−30%','<span style="white-space:nowrap">−30%</span>')
def red(h,part): return h.replace(part,f'<span class="r">{part}</span>').replace('<span class="r">→ ','<br><span class="r">→&nbsp;')
CSS=open(D+'/base.css.txt').read().replace('</style>','''
.eh{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:22px}
.cap{font:600 30px/1.4 Montserrat;color:#B3B3B3}
.prog{position:absolute;left:72px;right:72px;top:40px;height:6px;background:#2E2E2E;z-index:3}.prog i{display:block;height:100%;background:#E1141B}
.num{display:none}
.top{position:absolute;left:72px;right:72px;top:245px;z-index:4}
.pp p:last-child{letter-spacing:-.015em}
h1,h2{line-height:1.06!important}
.pp p{font:500 35px/1.42 Montserrat;margin-top:22px}.pp b{font-weight:800}
.pp p b{color:#fff}
.frame{margin-top:40px;border:3px solid #A50E14;padding:22px 28px;font:700 31px/1.4 Montserrat}
</style>''')
S=[];T=8
def K(id,inner,bg=''):
    S.append(f'<div class="s k {id}" id="{id}">{bg}{inner}<div class="nick">@konoplyanik2.0</div></div>')
G='<div class="glow"></div>'
f,_=slide(1)
K('k1',f'''<div class="ph" style="background-image:url(36.jpg);background-size:1620px auto;background-position:-520px -170px;bottom:auto;height:900px;filter:brightness(.8) contrast(1.1) saturate(.85)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,0) 30%,rgba(10,10,10,.9) 52%,#0A0A0A 62%)"></div>
<div style="position:absolute;inset:0;height:900px;background:#5C0A0D;mix-blend-mode:multiply;opacity:.45"></div><div style="position:absolute;inset:0;background:radial-gradient(circle at 0% 100%,#5C0A0Daa 0,transparent 50%)"></div>
<div class="wrap" style="bottom:130px"><div class="eh"><span class="r">▸</span> {f("Надзаголовок").replace("▸ ","")}</div>
<h1 style="font-size:96px;line-height:1"><span class="r">5</span> РЕЧЕЙ, ЯКІ Я МІНЯЮ<br>В ПРОГРАМІ ПІСЛЯ<br>ТЕСТУВАННЯ</h1>
<h2 style="font-size:50px;margin-top:20px">{NB(f("Заголовок уровень 2"))}</h2>
<div class="cap" style="margin-top:22px;margin-right:250px">{NB(f("Под заголовком"))}</div></div><div class="pill">ГОРТАЙ →</div>''')
SPLIT={6:('СЛАБКИЙ КОРПУС<br><span class="r">→&nbsp;«ПТАШКА-СОБАКА»</span><br>ДО ПЛАНКИ')}
REDP={2:'→ ВИПАДИ ЧЕКАЮТЬ',3:'→ СТІЛЬНИЦЯ І ТЯГИ',4:'→ МІСТ ПЕРЕД ПРИСІДОМ',5:'→ ПІДКЛАДКА ПІД П\'ЯТИ',6:'→ «ПТАШКА-СОБАКА»'}
for n in range(2,7):
    f,paras=slide(n)
    h=f("Заголовок")
    ps=''.join(f'<p>{NB(t)}</p>' for t in paras)
    K(f'k{n}',f'<div class="prog"><i style="width:{(n-1)/7*100:.0f}%"></i></div><div class="top"><div class="eh">{f("Надзаголовок")}</div><h2 style="font-size:76px">{SPLIT.get(n) or red(h,REDP[n])}</h2><div class="pp" style="margin-top:14px">{ps}</div></div>',G)
f,_=slide(7)
K('k7',f'<div class="prog"><i style="width:86%"></i></div><div class="top"><div class="eh">{f("Надзаголовок")}</div><h2 style="font-size:84px">{red(f("Заголовок"),"ПОТІМ ПРОГРАМА")}</h2><div class="body" style="font-size:37px;margin-top:30px">{NB(f("Текст"))}</div><div class="frame">{NB(f("Строка внизу"))}</div></div>',G)
f,_=slide(8)
K('k8',f'''<div class="ph" style="background-image:url(08.jpg);background-size:auto 1500px;background-position:-120px -60px;left:430px"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A0A0A 48%,rgba(10,10,10,.8) 58%,rgba(10,10,10,0) 74%)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(0deg,#0A0A0A 0,rgba(10,10,10,0) 30%)"></div>
<div class="wrap" style="top:300px;right:500px"><h2 style="font-size:96px">НАПИШИ <span class="r">«ФОРМА»</span><br>В&nbsp;DIRECT</h2><div class="body" style="font-size:36px;margin-top:40px">{NB(f("Текст"))}</div></div>''')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,9)],open(D+'/ids.json','w'))
print(len(S))
