# Карусель C3 23.12: текст из teksty/2026-12-23-karusel-C3-vedennya-30.md
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2026-12-23-karusel-C3-vedennya-30.md',encoding='utf-8').read()
def slide(n):
    m=re.search(r'### Слайд %d[^\n]*\n(.*?)(?=\n### |\n---|\n## |\nОбъём)'%n,MD,re.S); b=m.group(1)
    def f(k):
        mm=re.search(r'- \*\*'+k+r'[^*]*?:\*\* ?(.*)',b); return mm.group(1).strip() if mm else ''
    def items():
        return [x.strip() for x in re.findall(r'^  — (.+)$',b,re.M)]
    return b,f,items
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;|>)([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s)
    s=re.sub(r'(\d) (?=[А-Яа-яІіЇїЄєҐґ])',r'\1&nbsp;',s)
    s=re.sub(r' (\S+)$',r'&nbsp;\1',s)
    s=s.replace('під кутом','під&nbsp;кутом').replace('точки стартуєш&nbsp;ти','точки&nbsp;стартуєш&nbsp;ти')
    return s.replace(' —','&nbsp;—').replace('−30%','<span style="white-space:nowrap">−30%</span>')
def red(h,part): return h.replace(part,f'<span class="r">{part}</span>')
CSS=open(D+'/base.css.txt').read().replace('</style>','''
.eh{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:22px}
.cap{font:600 30px/1.4 Montserrat;color:#B3B3B3}
.prog{position:absolute;left:72px;right:72px;top:40px;height:6px;background:#2E2E2E;z-index:3}.prog i{display:block;height:100%;background:#E1141B}
.it{display:flex;gap:26px;margin-top:38px;font:500 38px/1.42 Montserrat}
.k1 .num{color:#fff;text-shadow:0 0 12px #000}
.it i{flex:0 0 46px;height:46px;margin-top:2px;font:700 30px/46px Oswald;text-align:center;font-style:normal}
.it i.y{background:#E1141B}.it i.n{border:3px solid #E1141B;color:#E1141B;line-height:40px}
.it b{font-weight:700}
.num{display:none}
h1,h2{line-height:1.06!important}
.frame{margin-top:44px;border:2px solid #fff;padding:24px 30px;font:700 32px/1.4 Montserrat}
</style>''')
S=[];T=6
def K(id,inner,n,bg=''):
    S.append(f'<div class="s k {id}" id="{id}">{bg}<div class="num">{n:02d} / {T:02d}</div>{inner}<div class="nick">@konoplyanik2.0</div></div>')
G='<div class="glow"></div>'
# 1 обложка
b,f,_=slide(1)
K('k1',f'''<div class="ph" style="background-image:url(45.jpg);background-size:1700px 1700px;background-position:-470px -60px;bottom:auto;height:1020px;filter:brightness(.78) contrast(1.12) saturate(.85)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,0) 36%,rgba(10,10,10,.88) 54%,#0A0A0A 64%)"></div>
<div style="position:absolute;inset:0;height:1020px;background:#5C0A0D;mix-blend-mode:multiply;opacity:.55"></div><div style="position:absolute;inset:0;background:radial-gradient(circle at 100% 0%,rgba(92,10,13,.9) 0,transparent 45%),radial-gradient(circle at 0% 100%,#5C0A0Daa 0,transparent 50%)"></div>
<div class="wrap" style="bottom:140px"><div class="eh">{f("Надзаголовок")}</div>
<h1 style="font-size:110px;line-height:1"><span class="r">−30%</span> НА<br>ОНЛАЙН-ВЕДЕННЯ</h1>
<h2 style="font-size:60px;margin-top:18px">ЗА ЩО САМЕ ТИ ПЛАТИШ<br>І ЧОГО ТАМ НЕ БУДЕ</h2>
<div class="cap" style="margin-top:24px;margin-right:230px">{NB(f("Под заголовком"))}</div></div><div class="pill">ГОРТАЙ →</div>''',1)
REDP={2:'СВОЇХ ГРОШЕЙ',3:'ЗА ЦІНОЮ',4:'НЕ БУДЕ'}
for n in (2,3,4):
    b,f,items=slide(n)
    h=f("Заголовок")
    mk='n' if n==4 else 'y'; sym='✕' if n==4 else '✓'
    its=''.join(f'<div class="it"><i class="{mk}">{sym}</i><div>{NB(t)}</div></div>' for t in items())
    K(f'k{n}',f'<div class="prog"><i style="width:{(n-1)/5*100:.0f}%"></i></div><div class="wrap mid"><div class="eh">{f("Надзаголовок")}</div><h2 style="font-size:92px">{red(h,REDP[n])}</h2>{its}</div>',n,G)
b,f,_=slide(5)
K('k5',f'<div class="prog"><i style="width:80%"></i></div><div class="wrap mid"><div class="eh">{f("Надзаголовок")}</div><h2 style="font-size:92px">{red(f("Заголовок"),"ТА СКЛАДНОСТІ")}</h2><div class="body" style="font-size:38px;margin-top:34px">{NB(f("Текст"))}</div><div class="frame">{NB(f("Строка внизу"))}</div></div>',5,G)
b,f,_=slide(6)
K('k6',f'''<div class="ph" style="background-image:url(04.jpg);background-size:auto 1420px;background-position:center top;left:470px"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A0A0A 52%,rgba(10,10,10,.8) 62%,rgba(10,10,10,0) 76%)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(0deg,#0A0A0A 0,rgba(10,10,10,0) 30%)"></div>
<div class="wrap" style="top:250px;right:520px"><h2 style="font-size:96px">НАПИШИ <span class="r">«ФОРМА»</span><br>В&nbsp;DIRECT</h2><div class="body" style="font-size:36px;margin-top:40px">{NB(f("Текст"))}</div></div>''',6)
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,7)],open(D+'/ids.json','w'))
print(len(S))
