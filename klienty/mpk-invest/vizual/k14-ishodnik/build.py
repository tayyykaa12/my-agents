# К14 mpk-invest, 18.12: «Яма після відлиги», 8 слайдов 1080x1350
# Стиль и хелперы берутся из karuseli-tyzhden-4-ishodnik/build.py (до блока К11)
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
OLD = open(D + '/../karuseli-tyzhden-4-ishodnik/build.py', encoding='utf-8').read()
pre = OLD[:OLD.index('# ---------------- К11')]
g = {'__file__': D + '/../karuseli-tyzhden-4-ishodnik/build.py'}
exec(pre, g)
CSS, photo, top, bottom, NUM, BAR, LOGO, plates = (g[k] for k in ('CSS', 'photo', 'top', 'bottom', 'NUM', 'BAR', 'LOGO', 'plates'))
CSS = CSS.replace('</style>', '''
.col{flex:1;padding:30px 30px 34px}.col.dk{background:#2E2E2E}.col.lt{background:#E4E4E2;color:#1C1C1C}
.col .h{font-size:58px}.col ul{list-style:none;margin-top:22px}.col li{font:600 31px/1.35 Montserrat;padding-left:44px;position:relative;margin-bottom:16px}
.col li:before{content:'';position:absolute;left:4px;top:6px;width:14px;height:24px;border:solid #F28C1E;border-width:0 6px 6px 0;transform:rotate(45deg)}
.zyma{position:absolute;right:72px;top:64px;background:#2E2E2E;color:#E4E4E2;font:700 30px/1 Oswald;letter-spacing:.12em;padding:12px 22px}
svg text{font-family:Oswald;font-weight:700}
</style>''')

MD = open(D + '/../../teksty/2026-12-18-karusel-k14-yama.md', encoding='utf-8').read()
rows = {}
for ln in MD[MD.index('## Слайды'):MD.index('### Для dizayner')].split('\n'):
    m = re.match(r'\| (\d) \| (.*?) \| (.*?) \| (.*) \|\s*$', ln)
    if m: rows[int(m.group(1))] = (m.group(2), m.group(3))
def q(s):
    s = re.sub(r'\s*\(\d+\)\s*$', '', s.strip()); i, j = s.find('«'), s.rfind('»')
    return s[i + 1:j] if i >= 0 else s

import re as _re
def nb(s):
    s = _re.sub(r'(\d+)–(\d+)', r'<span style="white-space:nowrap">\1–\2</span>', s)
    for _ in range(2): s = _re.sub(r"(^| )([А-Яа-яІіЇїЄєҐґ']{1,2}) ", r'\1\2&nbsp;', s)
    return s
ST = 'stroke="#E4E4E2" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"'
def ic(kind, x, y, s=1, col='#E4E4E2'):
    st = ST.replace('#E4E4E2', col)
    d = {'vidro': f'<path d="M6 14 H54 L48 62 H12 Z M10 14 Q30 -10 50 14" {st}/>',
         'lopata': f'<path d="M30 2 V40 M20 2 H40 M18 40 H42 L40 58 Q30 66 20 58 Z" {st}/>',
         'lom': f'<path d="M14 62 L46 6 Q52 -2 58 6" {st}/>',
         'katok': f'<path d="M4 54 A14 14 0 1 0 32 54 A14 14 0 1 0 4 54 M18 40 L58 8 M50 4 L62 14" {st}/><path d="M2 68 H62" {st}/>'}[kind]
    return f'<g transform="translate({x},{y}) scale({s})">{d}</g>'
S = []
def add(i, inner): S.append((f'k14_{i}', f'<div class="s" id="k14_{i}">{inner}</div>'))
n = 8
O = lambda t: f'<span class="o">{t}</span>'

# 1 обложка
add(1, photo('zyma-05-krop.jpg', 760, 'center') + LOGO + '<div class="zyma">ЗИМА</div>' + bottom(
    '<div class="label" style="color:#E4E4E2;text-shadow:0 2px 12px #000">ШПАРГАЛКА СЕЗОНУ · 4 КРОКИ</div>'
    f'<div class="h" style="font-size:120px;margin-top:24px">ЯМА ПІСЛЯ ВІДЛИГИ, А&nbsp;РЕМОНТ — {O("ТІЛЬКИ НАВЕСНІ")}</div>'
    f'<div class="body" style="margin-top:28px;color:#A6A6A6;margin-right:120px">{q(rows[1][1].split("Под заголовком:")[1])}</div>', 100)
    + '<div class="arrow">→</div>')

# схемы
SCH = {
2: '''<svg width="936" height="190" viewBox="0 0 936 190"><rect x="0" y="20" width="400" height="150" fill="#2E2E2E"/>
''' + ic("lopata", 28, 58, 1.1, "#A6A6A6") + '''<text x="225" y="112" fill="#F28C1E" font-size="64" text-anchor="middle">ЗАРАЗ</text><text x="225" y="152" fill="#A6A6A6" font-size="26" text-anchor="middle" style="font-family:Montserrat;font-weight:600">тимчасово</text>
<path d="M425 95 H505 M485 75 L507 95 L485 115" stroke="#F28C1E" stroke-width="8" fill="none"/>
<rect x="536" y="20" width="400" height="150" fill="#E4E4E2"/>''' + ic("katok", 560, 56, 1.1, "#5A5A5A") + '''<text x="766" y="112" fill="#1C1C1C" font-size="64" text-anchor="middle">НАВЕСНІ</text>
<text x="766" y="152" fill="#5A5A5A" font-size="26" text-anchor="middle" style="font-family:Montserrat;font-weight:600">остаточно</text></svg>''',
3: '''<svg width="936" height="230" viewBox="0 0 936 230"><path d="M0 40 H220 L270 170 H560 L610 40 H936" stroke="#A6A6A6" stroke-width="6" fill="none"/>
<path d="M232 72 H598 L585 105 H245 Z" fill="#2E2E2E"/><path d="M246 104 L276 73" stroke="#F28C1E" stroke-width="4"/><path d="M280 104 L310 73" stroke="#F28C1E" stroke-width="4"/><path d="M314 104 L344 73" stroke="#F28C1E" stroke-width="4"/><path d="M348 104 L378 73" stroke="#F28C1E" stroke-width="4"/><path d="M382 104 L412 73" stroke="#F28C1E" stroke-width="4"/><path d="M416 104 L446 73" stroke="#F28C1E" stroke-width="4"/><path d="M450 104 L480 73" stroke="#F28C1E" stroke-width="4"/><path d="M484 104 L514 73" stroke="#F28C1E" stroke-width="4"/><path d="M518 104 L548 73" stroke="#F28C1E" stroke-width="4"/><path d="M552 104 L582 73" stroke="#F28C1E" stroke-width="4"/><text x="415" y="222" fill="#E4E4E2" font-size="30" text-anchor="middle">ВОДА · ЛІД · КАША — ГЕТЬ</text><path d="M620 40 H880 M860 22 L882 40 L860 58" stroke="#F28C1E" stroke-width="7" fill="none"/>
<text x="750" y="92" fill="#F28C1E" font-size="30" text-anchor="middle">РІВЧАК УБІК</text></svg>''' + '<svg width="936" height="90" viewBox="0 0 936 90" style="margin-top:18px">' + ic("vidro",0,10,1.1) + ic("lopata",110,10,1.1) + ic("lom",220,10,1.1) + '<text x="320" y="58" fill="#A6A6A6" font-size="28" style="font-family:Montserrat;font-weight:600">відро · лопата · лом</text></svg>',
4: '''<svg width="936" height="230" viewBox="0 0 936 230"><path d="M0 30 H200 L250 210 H600 L650 30 H936" stroke="#A6A6A6" stroke-width="6" fill="none"/>
<path d="M214 60 H636 L611 140 H239 Z" fill="#E4E4E2"/><text x="425" y="112" fill="#1C1C1C" font-size="40" text-anchor="middle">ЗВЕРХУ 5–20</text>
<path d="M239 140 H611 L592 207 H258 Z" fill="#8C8C8C"/><text x="425" y="186" fill="#1C1C1C" font-size="40" text-anchor="middle">ЗНИЗУ 20–40</text>
<path d="M206 54 H644 L604 214 H246 Z" fill="none" stroke="#F28C1E" stroke-width="5"/></svg>''' + '<div class="plates" style="margin-top:22px"><span class="plate">5–20</span><span class="plate">10–20</span><span class="plate ob">20–40 + 5–20</span><span class="plate dk" style="color:#C8C8C8">ЩПС · ВІДСІВ <small style="font:600 26px Montserrat;color:#C8C8C8">влітку</small></span></div>',
5: '''<svg width="936" height="210" viewBox="0 0 936 210"><path d="M0 70 H220 L260 200 H560 L600 70 H936" stroke="#A6A6A6" stroke-width="6" fill="none"/>
<path d="M226 90 L232 70 Q410 22 588 70 L594 90 Z" fill="#E4E4E2"/><path d="M234 90 H586 L556 198 H264 Z" fill="#8C8C8C"/>
<path d="M410 12 V48 M394 34 L410 52 L426 34" stroke="#F28C1E" stroke-width="7" fill="none"/>
<text x="640" y="40" fill="#F28C1E" font-size="34">ГОРБИК</text><text x="640" y="130" fill="#A6A6A6" font-size="28" style="font-family:Montserrat;font-weight:600">під колесами</text><text x="640" y="166" fill="#A6A6A6" font-size="28" style="font-family:Montserrat;font-weight:600">осяде</text></svg>''',
6: '''<svg width="936" height="190" viewBox="0 0 936 190"><rect x="0" y="0" width="560" height="190" fill="#2E2E2E"/>
<g style="font-family:Montserrat;font-weight:600" font-size="34" fill="#E4E4E2"><text x="34" y="50">• де</text><text x="34" y="92">• розмір</text><text x="34" y="132">• звідки вода</text><text x="34" y="172">• фракція</text></g>
<rect x="680" y="20" width="26" height="170" fill="#8C8C8C"/><path d="M640 70 H760 L800 95 L760 120 H640 Z" fill="#F28C1E"/><text x="840" y="108" fill="#F28C1E" font-size="34">МІТКА</text></svg>''',
}
for j in range(2, 7):
    t = rows[j][0]
    m = re.match(r'(\d\d) (.*)', t)
    k, tt = (m.group(1), m.group(2)) if m else ('', t)
    tt = re.sub(r' (\S{1,2})$', r'&nbsp;\1', tt); tt = re.sub(r' ([ІАВЗУ]|НА) ', r' \1&nbsp;', tt)
    if j == 2: tt = tt.replace('ЗАРАЗ', O('ЗАРАЗ'))
    add(j, '<div class="flat"></div>' + NUM(j, n) + top(
        (f'<div class="kick">{k}</div>' if k else '') + f'<div class="h" style="font-size:{80 if j>2 else 92}px;margin-top:14px">{tt}</div>'
        + f'<div style="margin-top:{28 if j in (3,4) else 40}px">{SCH[j]}</div>'
        + f'<div class="body" style="font-size:{33 if j in (3,4) else 38}px;margin-top:{26 if j in (3,4) else 36}px">{nb(q(rows[j][1]))}</div>', (130 if j in (3,4) else 150) if k else 170) + BAR(j, n))

# 7 шпаргалка
c7 = rows[7][1]
now = [x.strip() for x in q(c7.split('**ЗАРАЗ:**')[1].split('**НАВЕСНІ:**')[0]).split(' · ')]
spr = [x.strip() for x in q(c7.split('**НАВЕСНІ:**')[1].split('Внизу')[0]).split(' · ')]
foot = q(c7.split('Внизу:')[1])
col = lambda cls, h, items: f'<div class="col {cls}"><div class="h">{h}</div><ul>' + ''.join(f'<li>{nb(x)}</li>' for x in items) + '</ul></div>'
add(7, '<div class="flat"></div>' + NUM(7, n) + top(f'<div class="h" style="font-size:96px">{O("ЗАРАЗ")} / НАВЕСНІ</div>'
    '<div style="display:flex;gap:24px;margin-top:50px">' + col('dk', O('ЗАРАЗ'), now) + col('lt', 'НАВЕСНІ', spr) + '</div>' + f'<div class="body" style="color:#A6A6A6;font-size:34px;margin-top:44px">{nb(foot)}</div>', 150) + BAR(7, n))

# 8 призыв
add(8, '<div class="flat"></div>' + LOGO + NUM(8, n) + top(f'<div class="h" style="font-size:104px">НАПИШІТЬ&nbsp;У&nbsp;ДИРЕКТ {O("«ЯМА»")}</div>'
    f'<div class="body" style="margin-top:44px;font-size:42px">{nb(q(rows[8][1].split("Без блока")[0]))}</div>', 300)
    + bottom('<div class="small">МПК Інвест · Чернігів</div>', 110) + BAR(8, n))

open(D + '/k.html', 'w', encoding='utf-8').write(CSS + ''.join(h for _, h in S) + '</body></html>')
json.dump([i for i, _ in S], open(D + '/ids.json', 'w')); print(len(S))
