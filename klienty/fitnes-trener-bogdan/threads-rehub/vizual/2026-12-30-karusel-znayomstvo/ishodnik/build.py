# Rehub Instagram: карусель-знайомство 30.12. Текст из threads-rehub/teksty/2026-12-30-instagram-rehub-znayomstvo.md
# Палитра директора (palitra-referens.jpg): Blue #0000FF, Dodger Blue #1E90FF, Day Sky Blue #82CAFF, чёрный фон, белый текст.
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2026-12-30-instagram-rehub-znayomstvo.md',encoding='utf-8').read()
def slide(n):
    b=re.search(r'### Слайд %d\n(.*?)(?=\n### |\n---)'%n,MD,re.S).group(1)
    g=lambda k:re.search(r'\*\*'+k+r':\*\* ?(.*?)(?=\n\*\*|\Z)',b,re.S).group(1).strip()
    return g('Надзаголовок'),g('Заголовок'),g('Текст')
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;|>)([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s)
    s=re.sub(r'(\d) (?=[А-Яа-яІіЇїЄєҐґ])',r'\1&nbsp;',s)
    return re.sub(r' (\S+)$',r'&nbsp;\1',s).replace(' —','&nbsp;—')
def body(t):
    out=[];lst=[]
    for l in t.split('\n'):
        l=l.strip()
        if not l: continue
        if l.startswith('— '): lst.append(f'<li>{NB(l[2:])}</li>')
        elif l.startswith('❌ '): lst.append(f'<li class="x">{NB(l[2:])}</li>')
        else:
            if lst: out.append('<ul>'+''.join(lst)+'</ul>');lst=[]
            out.append(f'<p>{NB(l)}</p>')
    if lst: out.append('<ul>'+''.join(lst)+'</ul>')
    return ''.join(out)
def acc(h,w): return h.replace(w,f'<span class="a">{w}</span>',1)
CSS='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700;800;900&family=Marck+Script&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#333}
.s{position:relative;overflow:hidden;width:1080px;height:1350px;background:#000;color:#fff;font-family:Montserrat;margin:10px}
.glow{position:absolute;inset:0;background:radial-gradient(circle at 100% 0%,rgba(0,0,255,.32) 0,rgba(0,0,255,0) 55%),radial-gradient(circle at 0% 100%,rgba(30,144,255,.16) 0,rgba(30,144,255,0) 50%)}
.wrap{position:absolute;left:80px;right:80px;z-index:3}
.lab{font:700 26px Montserrat;letter-spacing:5px;text-transform:uppercase;color:#82CAFF;display:flex;align-items:center;gap:18px}
.lab:before{content:"";width:46px;height:6px;background:#1E90FF}
h1,h2{font-weight:900;text-transform:uppercase;line-height:1.02;letter-spacing:-1px}
h1{font-size:92px}h2{font-size:68px;margin-top:26px}
.a{color:#1E90FF}
.cnt{position:absolute;right:80px;top:70px;font:800 28px Montserrat;color:#82CAFF;letter-spacing:2px;z-index:4}.cnt b{color:#fff}
.tx{margin-top:40px;font:500 36px/1.45 Montserrat}
.tx p+p,.tx ul+p,.tx p+ul{margin-top:24px}
.tx ul{list-style:none}.tx li{position:relative;padding-left:44px;margin-top:16px}
.tx li:before{content:"";position:absolute;left:0;top:20px;width:22px;height:6px;background:#1E90FF}
.tx li.x:before{content:"✕";background:none;width:auto;height:auto;top:-2px;color:#1E90FF;font-weight:900}
.scr{font-family:'Marck Script';color:#82CAFF}
.bar{position:absolute;left:0;right:0;bottom:0;height:14px;background:linear-gradient(90deg,#0000FF,#1E90FF,#82CAFF)}
.pill{position:absolute;right:80px;bottom:80px;font:800 26px Montserrat;letter-spacing:3px;border:3px solid #fff;border-radius:40px;padding:14px 30px;z-index:4}
</style></head><body>'''
S=[]
def K(n,inner,bg='<div class="glow"></div>'):
    S.append(f'<div class="s" id="k{n}">{bg}{inner}<div class="bar"></div></div>')
cnt=lambda n:f'<div class="cnt"><b>{n:02d}</b> / 08</div>'
# 1 обложка
l,h,t=slide(1)
K(1,f'''<div style="position:absolute;left:0;top:0;width:1080px;height:1080px;background:url(foto1.jpg) center/cover;filter:contrast(1.05) saturate(.9)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,rgba(0,0,0,.88) 64%,#000 74%)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,255,.18),rgba(0,0,255,0) 40%)"></div>
<div class="wrap" style="bottom:130px"><div class="lab" style="font-size:21px;letter-spacing:3px;white-space:nowrap">{l}</div><h1 style="margin-top:24px;font-size:86px">Я ДИВЛЮСЯ <span class="a">НЕ&nbsp;ТУДИ</span>,<br>ДЕ В&nbsp;ТЕБЕ БОЛИТЬ</h1>
<div style="margin-top:26px;font:500 34px/1.4 Montserrat;color:#ddd;margin-right:280px">{NB(t)}</div></div><div class="pill">ГОРТАЙ →</div>''','')
A={2:'КІНЕЗІОТЕРАПЕВТ',3:'В ОДНОМУ РЯДКУ',4:'ПРИЧИНУ ПОРУЧ',5:'ПОТІМ ВПРАВИ',6:'Я НЕ ЛІКАР.',7:'БЕЗ БОЛЮ'}
FS={2:70,3:70,4:66,5:72,6:66,7:68}
for n in range(2,8):
    l,h,t=slide(n);hh=acc(h.upper(),A[n])
    if n==4: hh='БОЛИТЬ ТУТ —<br>ШУКАЮ <span class="a">ПРИЧИНУ ПОРУЧ</span>'
    K(n,f'{cnt(n)}<div class="wrap" style="top:120px;bottom:120px;display:flex;flex-direction:column;justify-content:center"><div class="lab">{l}</div><h2 style="font-size:{FS[n]}px">{hh if n==4 else NB(hh)}</h2><div class="tx" style="font-size:{37 if len(t)>430 else 39}px">{body(t)}</div></div>')
l,h,t=slide(8)
K(8,f'''{cnt(8)}<div style="position:absolute;right:-120px;top:60px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(30,144,255,.35),rgba(0,0,255,0) 70%)"></div>
<div class="wrap" style="top:330px"><div class="lab">{l}</div><h1 style="font-size:100px;margin-top:30px">НАПИШИ<br><span style="display:inline-block;background:#0000FF;padding:6px 24px 2px;margin:10px 0">«REHUB»</span><br>У&nbsp;DIRECT</h1>
<div class="tx" style="font-size:38px">{body(t)}</div><div class="scr" style="font-size:72px;margin-top:50px;transform:rotate(-4deg)">— Богдан</div></div>''')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,9)],open(D+'/ids.json','w'));print(len(S))
