# Карусель C2 18.12 «6 зимових фруктів»: текст из teksty/2026-12-18-karusel-C2-zymovi-frukty.md
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
MD=open(D+'/../../../teksty/2026-12-18-karusel-C2-zymovi-frukty.md',encoding='utf-8').read()
def slide(n):
    m=re.search(r'### Слайд %d[^\n]*\n(.*?)(?=\n### |\n---|\n## )'%n,MD,re.S); b=m.group(1)
    def f(k):
        mm=re.search(r'- \*\*'+k+r'[^*]*?:\*\* ?(.+)',b); return mm.group(1).strip() if mm else ''
    return b,f
CSS=open(D+'/base.css.txt').read().replace('</style>','''
.eh{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:18px}
.pass{margin-top:26px;border:2px solid #2E2E2E;background:#161616;border-radius:6px;padding:18px 26px;font:600 27px/1.45 Montserrat;color:#B3B3B3}
.pass b{color:#fff}
.cap{font:600 28px/1.4 Montserrat;color:#B3B3B3}
.hzc{position:absolute;inset:0;z-index:1;background:radial-gradient(circle at 100% 0%,rgba(92,10,13,.85) 0,rgba(92,10,13,.35) 30%,rgba(92,10,13,0) 55%)}
.prog{position:absolute;left:72px;right:72px;top:40px;height:6px;background:#2E2E2E;z-index:3}.prog i{display:block;height:100%;background:#E1141B}
.ico{position:absolute;right:72px;top:120px;z-index:3}
.tb div{display:flex;justify-content:space-between;align-items:baseline;font:600 46px/1 Montserrat;padding:15px 0;border-bottom:2px solid #2E2E2E}
.tb div.m{color:#B3B3B3}.tb b{font:700 52px Oswald}
</style>''')
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;|>)([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s)
    s=re.sub(r'(\d) (?=[А-Яа-яІіЇїЄєҐґ])',r'\1&nbsp;',s)
    return re.sub(r' (C)(?=[ ,.]|$)',r'&nbsp;\1',s)
S=[];T=8
def K(id,inner,n,bg):
    S.append(f'<div class="s k" id="{id}">{bg}<div class="num">{n:02d} / {T:02d}</div>{inner}<div class="nick">@konoplyanik2.0</div></div>')
G='<div class="glow"></div>'
st='stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"'
ICO={
2:f'<ellipse cx="100" cy="100" rx="80" ry="64" {st}/><ellipse cx="100" cy="100" rx="52" ry="40" stroke="#E1141B" stroke-width="6" fill="none"/><ellipse cx="100" cy="100" rx="16" ry="12" fill="#fff"/>'+''.join(f'<circle cx="{100+34*__import__("math").cos(a/12*6.283):.0f}" cy="{100+26*__import__("math").sin(a/12*6.283):.0f}" r="4" fill="#fff"/>' for a in range(12)),
3:f'<path d="M100 20 C150 30 165 110 150 160 C138 190 62 190 50 160 C35 110 50 30 100 20 Z" {st}/><path d="M88 20 L100 6 L112 20" {st}/>',
4:f'<circle cx="100" cy="110" r="72" {st}/><path d="M100 38 Q112 14 140 18 Q126 40 100 38 Z" fill="#E1141B"/><path d="M58 96 Q66 70 92 60" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".55"/><circle cx="100" cy="112" r="5" fill="#fff" opacity=".6"/>',
5:f'<circle cx="100" cy="112" r="70" {st}/><path d="M80 46 L84 26 L94 40 L100 22 L106 40 L116 26 L120 46" {st}/>'+''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#E1141B"/>' for x,y in [(80,100),(100,95),(120,104),(90,120),(112,124),(100,142),(78,136),(124,140)]),
6:f'<path d="M100 60 C170 55 180 120 150 160 C125 185 75 185 50 160 C20 120 30 55 100 60 Z" {st}/><path d="M70 62 L100 40 L130 62 M100 40 L100 58" stroke="#E1141B" stroke-width="7" fill="none" stroke-linejoin="round"/>',
7:f'<path d="M100 60 C70 40 25 60 30 115 C36 170 80 190 100 176 C120 190 164 170 170 115 C175 60 130 40 100 60 Z" {st}/><path d="M100 60 Q98 36 110 20" {st}/><path d="M106 34 Q130 18 148 30 Q128 46 106 34 Z" fill="#E1141B"/>',
}
b,f=slide(1)
h=f("Заголовок").replace('6 ЗИМОВИХ ФРУКТІВ: ','6 ЗИМОВИХ ФРУКТІВ:<br>').replace('ДЕ ВІТАМІН C, ','ДЕ ВІТАМІН C,<br>').replace('ПРОСТО ЦУКОР','<span class="r">ПРОСТО ЦУКОР</span>')
K('k1',f'<div class="ph" style="background-image:url(41g.jpg);background-size:1080px 1350px;background-position:0 0"></div><div class="gb"></div><div class="hzc"></div><div class="wrap" style="bottom:150px"><div class="eh" style="color:#fff"><span class="r">▸</span> {f("Надзаголовок").replace("▸ ","")}</div><h1 style="font-size:96px;line-height:1.02">{h}</h1><div class="cap" style="margin-top:22px;color:#fff">{NB(f("Под заголовком"))}</div></div><div class="pill">ГОРТАЙ →</div>',1,'')
for n in range(2,8):
    b,f=slide(n)
    hh=f("Заголовок"); nm,_,rest=hh.partition('. ')
    h2=f'<span class="r">{nm}.</span> {rest}' if rest else hh
    ps=f("Паспорт"); pl,_,pr=ps.partition(':')
    K(f'k{n}',f'<div class="prog"><i style="width:{(n-1)/6*100:.1f}%"></i></div><svg class="ico" width="170" height="170" viewBox="0 0 200 200">{ICO[n]}</svg><div class="wrap mid"><div class="eh">{f("Надзаголовок")}</div><h2 style="font-size:{66 if len(hh)>36 else 76}px;line-height:1.05;margin-right:{150 if len(hh)<=36 else 0}px">{NB(h2)}</h2><div class="pass"><b>{pl}:</b>{pr}</div><div class="body" style="font-size:33px;margin-top:26px">{NB(f("Текст"))}</div></div>',n,G)
b,f=slide(8)
rows=re.findall(r'  - (.+?) — (≈\d+ мг)',b)
tb='<div class="tb" style="margin-top:40px">'+''.join(f'<div class="{"" if i<3 else "m"}"><span>{a}</span><b class="{"r" if i==0 else ""}">{v}</b></div>' for i,(a,v) in enumerate(rows))+'</div>'
K('k8',f'<div class="wrap" style="top:130px"><h2 style="font-size:80px">{f("Заголовок").replace("ШПАРГАЛКА:","ШПАРГАЛКА:<br>")}</h2>{tb}<div class="cap" style="margin-top:34px;font-size:29px">{NB(f("Под таблицей"))}</div><div class="eh" style="margin-top:40px;color:#fff;font-size:28px"><span class="r">▸</span> {f("Внизу")}</div></div>',8,G)
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,9)],open(D+'/ids.json','w'))
print(len(S),len(rows))
