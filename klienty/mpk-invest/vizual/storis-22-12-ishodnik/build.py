# Сторис mpk-invest 22.12 «Запитай Щебіньчика»: прозрачные слои текста (Playwright) + фон (ffmpeg, compose.py)
# CSS и хелперы — из сторис 17.12; тексты — из scenarii/2026-12-22-storis-zapytay-shchebinchyka.md
# Зоны под стикеры Instagram (викторина на 2, вопрос на 6) оставлены пустыми.
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
OLD = open(D + '/../2026-12-17-storis-beton-moroz/ishodnik/build.py', encoding='utf-8').read()
g = {'__file__': D + '/x.py'}
exec(OLD[:OLD.index('# ---------- 17.12')], g)
CSS, T, B, lab, SH, say = (g[k] for k in ('CSS', 'T', 'B', 'lab', 'SH', 'say'))
CSS = CSS.replace('line-height:1.02}', 'line-height:1.2}')
MD = open(D + '/../../scenarii/2026-12-22-storis-zapytay-shchebinchyka.md', encoding='utf-8').read()
rows = {}
for ln in MD[MD.index('## Сторис'):MD.index('## Проверка правил')].split('\n'):
    m = re.match(r'\| (\d) [^|]*\|([^|]*)\|([^|]*)\|', ln)
    if m: rows[int(m.group(1))] = m.group(3)
def small(i):
    return re.search(r'Мелко[^«]*«(.*?)»(?= \(|\s*Реплика|\s*$)', rows[i].strip()).group(1)
def rep(i):
    s = rows[i].split('Реплика:')[1]; return s[s.index('«') + 1:s.index('»')]
def nb(s):
    s = re.sub(r'(\d+)–(\d+)', r'<span style="white-space:nowrap">\1–\2</span>', s)
    for _ in range(2): s = re.sub(r"(^| )([А-Яа-яІіЇїЄєҐґ']{1,2}) ", r'\1\2&nbsp;', s)
    return s
L = []
def add(i, inner): L.append((i, f'<div class="s" id="{i}">{inner}</div>'))
O = lambda t: f'<span class="o">{t}</span>'
LB = lambda n: lab(f'ЗАПИТАЙ ЩЕБІНЬЧИКА · {n}/6')
LOGO = '<img class="logo" src="logo.png" style="top:230px">'
SAY = lambda t, css: say(t, css + ';font-weight:500;border-left-color:#5A5A5A')
ST = 'stroke="#8C8C8C" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"'

# 1 хук: фото сверху
add('22-12_1', '<div style="position:absolute;left:0;right:0;top:0;height:620px;background:linear-gradient(180deg,rgba(28,28,28,.95) 0%,rgba(28,28,28,.92) 68%,rgba(28,28,28,0) 100%)"></div>'
    '<div class="edge" style="top:720px"></div>' + LOGO + '<div class="tag" style="top:250px">ЗИМА</div>'
    + B(400, LB(1) + f'<div class="h" style="font-size:100px;margin-top:24px">«РОЖЕВИЙ ЩЕБІНЬ {O("МІЦНІШИЙ")} ЗА&nbsp;СІРИЙ»</div>'
        f'<div class="body" style="margin-top:32px;font-size:40px">{nb(small(1))}</div>'))

# 2 ситуация + место под викторину
add('22-12_2', T(250, LB(2) + '<div style="display:flex;gap:24px;margin-top:40px"><span class="plate" style="font-size:38px;white-space:nowrap">20–40 · РОЖЕВИЙ ВІДТІНОК</span><span class="plate" style="font-size:38px;white-space:nowrap">20–40 · СІРИЙ</span></div>'
    f'<div class="h" style="font-size:120px;margin-top:50px">ЯКИЙ {O("МІЦНІШИЙ?")}</div>'
    f'<div class="body" style="margin-top:30px;font-size:38px">{nb(small(2))}</div>')
    + SAY(rep(2), 'right:300px;bottom:330px;width:440px') + SH(220, 'right:50px;bottom:270px'))

# 3 ответ 1: схема зерна
GR = f'''<svg width="920" height="330" viewBox="0 0 920 330"><path d="M330 40 L520 20 L640 110 L610 260 L430 310 L290 230 L270 110 Z" {ST}/>
<path d="M360 90 L430 70 L450 140 L380 150 Z" {ST}/><path d="M480 150 L570 130 L580 210 L500 230 Z" {ST}/><circle cx="380" cy="230" r="14" {ST}/><circle cx="430" cy="210" r="9" {ST}/><circle cx="540" cy="70" r="10" {ST}/>
<g stroke="#A6A6A6" stroke-width="3"><path d="M405 110 L160 60"/><path d="M530 180 L665 150"/><path d="M380 230 L160 280"/></g>
<g fill="#A6A6A6" font-size="34" style="font-family:Oswald;font-weight:700"><text x="20" y="70">КВАРЦ</text><text x="690" y="140">ПОЛЬОВИЙ</text><text x="690" y="180">ШПАТ</text><text x="20" y="300">СЛЮДА</text></g></svg>'''
add('22-12_3', T(230, LB(3) + f'<div style="margin-top:30px">{GR}</div>'
    f'<div class="h" style="font-size:84px;margin-top:30px">ВІДПОВІДЬ: {O("В.")} ЗА&nbsp;КОЛЬОРОМ НЕ&nbsp;ВИЗНАЧИТИ</div>'
    f'<div class="body" style="margin-top:28px;font-size:33px;line-height:1.4">{nb(small(3))}</div>')
    + SAY(rep(3), 'left:80px;bottom:270px;width:560px') + SH(175, 'right:80px;bottom:250px'))

# 4 вопрос 2
PL = '<svg viewBox="0 0 52 52"><rect x="6" y="18" width="40" height="8"/><path d="M4 34 Q14 30 26 34 T48 34"/><path d="M10 42h4M22 44h4M34 42h4"/></svg>'
add('22-12_4', T(250, f'<div class="ico" style="margin-top:0"><div class="c">{PL}</div></div><div style="margin-top:30px">' + LB(4) + '</div>'
    '<div class="body" style="margin-top:26px;color:#A6A6A6;font-size:36px">«Лийте підлогу просто на землю»</div>'
    f'<div class="h" style="font-size:100px;margin-top:16px">БЕЗ ЩЕБЕНЮ ПЛИТА ТЯГНЕ {O("ВОЛОГУ")} ІЗ&nbsp;ЗЕМЛІ</div>'
    f'<div class="body" style="margin-top:30px;font-size:35px;line-height:1.42">{nb(small(4))}</div>')
    + SAY(rep(4), 'left:80px;bottom:270px;width:620px') + SH(175, 'right:80px;bottom:250px'))

# 5 пример: два разреза
HAT = lambda x, y, w, h: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#ht)"/>'
SEC = f'''<svg width="920" height="440" viewBox="0 0 920 440"><defs><pattern id="ht" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0 V22" stroke="#4A4A4A" stroke-width="4"/></pattern></defs>
<g fill="#A6A6A6" font-size="34" style="font-family:Oswald;font-weight:700"><text x="10" y="40">БЕЗ ПІДСИПКИ</text><text x="500" y="40">З ПІДСИПКОЮ</text></g>
<g transform="translate(70,62)"><circle cx="20" cy="20" r="18" {ST}/><circle cx="20" cy="20" r="6" {ST}/></g><g transform="translate(270,62)"><circle cx="20" cy="20" r="18" {ST}/><circle cx="20" cy="20" r="6" {ST}/></g>
<rect x="10" y="104" width="400" height="56" {ST}/><path d="M170 104 L230 160" stroke="#E4E4E2" stroke-width="6"/>
'''+HAT(10,164,400,200)+f'''
<path d="M50 164 Q90 210 130 164 M250 164 Q290 210 330 164" stroke="#E4E4E2" stroke-width="4" stroke-dasharray="10 10" fill="none"/>
<path d="M90 190 V240 M78 228 L90 242 L102 228 M290 190 V240 M278 228 L290 242 L302 228" stroke="#A6A6A6" stroke-width="4" fill="none"/>
<rect x="500" y="104" width="400" height="56" {ST}/><path d="M500 168 H900" stroke="#E4E4E2" stroke-width="3"/>
''' + ''.join(f'<circle cx="{520+40*k+(20 if r%2 else 0)}" cy="{190+28*r}" r="12" {ST}/>' for r in range(3) for k in range(9 if r%2 else 10)) + '''
<path d="M500 262 H900" stroke="#5A5A5A" stroke-width="4"/>''' + HAT(500,266,400,98) + '''
<g fill="#A6A6A6" font-size="22" style="font-family:Montserrat;font-weight:600"><text x="500" y="96">ПЛИТА · ПЛІВКА</text></g>
<rect x="560" y="384" width="280" height="56" fill="#E4E4E2"/><text x="700" y="424" fill="#1C1C1C" font-size="34" text-anchor="middle" style="font-family:Oswald;font-weight:700">ЩЕБІНЬ 20–40</text>
<path d="M700 384 V246" stroke="#E4E4E2" stroke-width="3"/></svg>'''
add('22-12_5', T(230, LB(5) + f'<div style="margin-top:34px">{SEC}</div>'
    f'<div class="h" style="font-size:92px;margin-top:34px">ПІД ГОТОВУ ПЛИТУ ЩЕБІНЬ {O("УЖЕ НЕ&nbsp;ДОДАТИ")}</div>'
    f'<div class="body" style="margin-top:28px;font-size:35px">{nb(small(5))}</div>')
    + SAY(rep(5), 'left:80px;bottom:270px;width:600px') + SH(175, 'right:80px;bottom:250px'))

# 6 призыв + место под вопрос-стикер (y≈900–1290 пусто)
add('22-12_6', LOGO + T(430, LB(6) + f'<div class="h" style="font-size:120px;margin-top:26px">ЩО РОЗІБРАТИ {O("В&nbsp;СІЧНІ?")}</div>')
    + B(560, f'<div class="body" style="font-size:34px;color:#A6A6A6">{nb(small(6))}</div>', 80)
    + SAY(rep(6), 'right:80px;bottom:300px;width:520px') + SH(270, 'left:60px;bottom:250px'))

open(D + '/s.html', 'w', encoding='utf-8').write(CSS + ''.join(h for _, h in L) + '</body></html>')
json.dump([i for i, _ in L], open(D + '/ids.json', 'w'))
print(len(L), [small(i)[:30] for i in range(1, 7)])
