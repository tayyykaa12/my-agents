# Карусель C1 21.12 «Аналізи, коли вага стоїть»: текст из teksty/2026-12-21-karusel-C1-analizy.md (v2)
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2026-12-21-karusel-C1-analizy.md',encoding='utf-8').read()
ROWS={}
for line in MD.split('\n'):
    m=re.match(r'\| (\d) \| (.+?) \| (.+?) \| (.+?) \|$',line)
    if m and int(m.group(1)) not in ROWS and len(m.group(3))>60: ROWS[int(m.group(1))]=(m.group(2),m.group(3))
CSS=open(D+'/base.css.txt').read().replace('</style>','''
.eh{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:18px}
.pass{margin-top:28px;border:2px solid #2E2E2E;background:#161616;border-radius:6px;padding:18px 26px;font:600 29px/1.42 Montserrat;color:#B3B3B3}
.pass b{color:#fff}
.kudy{margin-top:30px;border-top:2px solid #2E2E2E;padding-top:20px;font:600 29px/1.4 Montserrat;color:#B3B3B3}
.kudy b{color:#E1141B;letter-spacing:2px;font-weight:700}
.cap{font:600 30px/1.4 Montserrat;color:#B3B3B3}
.hzc{position:absolute;inset:0;z-index:1;background:radial-gradient(circle at 100% 0%,rgba(92,10,13,.85) 0,rgba(92,10,13,.35) 30%,rgba(92,10,13,0) 55%)}
.prog{position:absolute;left:72px;right:72px;top:40px;height:6px;background:#2E2E2E;z-index:3}.prog i{display:block;height:100%;background:#E1141B}
.big{position:absolute;right:50px;top:90px;font:700 330px/1 Oswald;color:#5C0A0D;opacity:.55;z-index:2}
.how div{font:500 34px/1.42 Montserrat;padding:18px 0;border-bottom:2px solid #2E2E2E;padding-left:40px;position:relative}
.how div:before{content:"—";color:#E1141B;position:absolute;left:0;font-weight:700}
.sh div{font:600 33px/1.3 Montserrat;padding:11px 0 11px 40px;position:relative}
.sh div:before{content:"▸";color:#E1141B;position:absolute;left:0}
</style>''')
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;|>)([А-Яа-яІіЇїЄєҐґ'«]{1,2}) ",r'\1\2&nbsp;',s)
    s=re.sub(r'(\d) (?=[А-Яа-яІіЇїЄєҐґ])',r'\1&nbsp;',s)
    return s.replace(' —','&nbsp;—').replace(' без ',' без&nbsp;').replace('ніж ','ніж&nbsp;')
def strip(s): return s.replace('**','')
S=[];T=9
def K(id,inner,n,bg):
    S.append(f'<div class="s k" id="{id}">{bg}<div class="num">{n:02d} / {T:02d}</div>{inner}<div class="nick">@konoplyanik2.0</div></div>')
G='<div class="glow"></div>'
# 1 cover
K('k1','''<div class="ph" style="background-image:url(43.jpg)"></div><div class="gb" style="background:linear-gradient(180deg,rgba(10,10,10,0) 28%,rgba(10,10,10,.82) 52%,#0A0A0A 70%)"></div><div class="hzc"></div>
<div class="wrap" style="bottom:150px"><div class="eh" style="color:#fff"><span class="r">▸</span> СПИСОК ДЛЯ ЛАБОРАТОРІЇ</div>
<h1 style="font-size:86px;line-height:1.1">«Я ЗДАВАЛА КРОВ —<br>УСЕ НОРМАЛЬНО».<br>А <span class="r">ФЕРИТИНУ Й&nbsp;ТТГ</span><br>ТАМ НЕ БУЛО</h1>
<div class="cap" style="margin-top:26px;color:#fff"><span class="r" style="font:700 44px Oswald">7</span> аналізів, які варто дописати до&nbsp;списку, коли вага стоїть, і&nbsp;що покаже кожен</div></div><div class="pill">ГОРТАЙ →</div>''',1,'')
# 2-7
BIG={2:'1',3:'2',4:'3',5:'4–5',6:'6',7:'7'}
for n in range(2,8):
    head,body=ROWS[n]
    lab,_,h=head.partition(' · '); h=strip(h); lab=lab.replace(' З 7',' ІЗ 7')
    a,_,rest=h.partition('. ')
    if n==5: a,rest='ГЛЮКОЗА <span class="r">+</span> ІНСУЛІН НАТЩЕ','ТІЛЬКИ В ПАРІ'
    h2=f'{a}.<br><span class="r">{rest}</span>'
    parts=dict(re.findall(r'\*\*(Показує|Текст|Куди з результатом):\*\* (.+?)(?= <br>|$)',body))
    K(f'k{n}',f'''<div class="prog"><i style="width:{(n-1)/7*100:.1f}%"></i></div><div class="big">{BIG[n]}</div>
<div class="wrap mid"><div class="eh">{lab}</div><h2 style="font-size:{64 if len(h)>40 else 72}px;line-height:1.08">{NB(h2)}</h2>
<div class="pass"><b>Показує:</b> {NB(parts["Показує"])}</div>
<div class="body" style="font-size:35px;margin-top:28px;line-height:1.45">{NB(parts["Текст"])}</div>
<div class="kudy"><b>КУДИ З РЕЗУЛЬТАТОМ ▸</b> {NB(parts["Куди з результатом"][0].upper()+parts["Куди з результатом"][1:])}</div></div>''',n,G)
# 8
head,body=ROWS[8]
items=[x.strip() for x in body.split('<br>— ') if x.strip()]
items[0]=items[0].lstrip('— ')
K('k8',f'''<div class="prog"><i style="width:100%"></i></div><div class="wrap mid"><div class="eh">ПЕРЕД ЛАБОРАТОРІЄЮ</div><h2 style="font-size:78px">ЯК ЗДАТИ ВСЕ<br><span class="r">ЗА ОДИН РАНОК</span></h2>
<div class="how" style="margin-top:30px">{"".join(f"<div>{NB(i)}</div>" for i in items)}</div></div>''',8,G)
# 9
sh=['загальний аналіз крові','феритин','ТТГ','глюкоза натще','інсулін натще<br>(в один ранок)','вітамін D (25-OH)','B12']
K('k9',f'''<div class="ph" style="background-image:url(02.jpg)"></div><div class="gb" style="background:linear-gradient(90deg,rgba(10,10,10,0) 26%,rgba(10,10,10,.88) 44%,#0A0A0A 52%)"></div><div class="hzc"></div>
<div class="gt" style="background:linear-gradient(0deg,rgba(10,10,10,.85) 0,rgba(10,10,10,0) 14%)"></div><div class="wrap" style="left:500px;top:150px;bottom:130px;display:flex;flex-direction:column;justify-content:center">
<h2 style="font-size:50px;line-height:1.12;white-space:nowrap"><span class="r">ПЕРЕШЛИ ПОДРУЗІ,</span><br>ЯКА «ЇСТЬ ЯК ПТАШКА»<br>І НЕ ХУДНЕ</h2>
<div class="eh" style="margin-top:34px;margin-bottom:6px;letter-spacing:2px;font-size:25px">ШПАРГАЛКА · 7 АНАЛІЗІВ</div>
<div class="sh">{"".join(f"<div>{NB(x)}</div>" for x in sh)}</div>
<div class="cap" style="margin-top:26px;font-size:25px">Результати обговори з&nbsp;лікарем: аналізи самі діагноз не&nbsp;ставлять.</div></div>''',9,'')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,10)],open(D+'/ids.json','w'))
print(len(S),sorted(ROWS))
