# К15 mpk-invest, 21.12: «Майданчик під генератор», 8 слайдов 1080x1350
# Стиль и хелперы из karuseli-tyzhden-4-ishodnik/build.py (до блока К11), как в К14
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
OLD = open(D + '/../karuseli-tyzhden-4-ishodnik/build.py', encoding='utf-8').read()
pre = OLD[:OLD.index('# ---------------- К11')]
g = {'__file__': D + '/../karuseli-tyzhden-4-ishodnik/build.py'}
exec(pre, g)
CSS, photo, top, bottom, NUM, BAR, LOGO = (g[k] for k in ('CSS', 'photo', 'top', 'bottom', 'NUM', 'BAR', 'LOGO'))
CSS = CSS.replace('</style>', '''
.tag{position:absolute;background:#2E2E2E;color:#E4E4E2;font:700 30px/1 Oswald;letter-spacing:.12em;padding:12px 22px}
.step{display:flex;align-items:center;gap:18px;margin-bottom:16px}
.step .plate{font-size:44px}.step .ar{color:#F28C1E;font:700 44px Oswald}
svg text{font-family:Oswald;font-weight:700}
.h{line-height:1.27!important}\n.credit{color:rgba(255,255,255,.85)!important;background:rgba(20,20,20,.7);padding:4px 10px;font-size:16px!important}
.topfade{position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(20,20,20,.85),rgba(20,20,20,0))}
</style>''')

MD = open(D + '/../../teksty/2026-12-21-karusel-k15-maydanchyk-generator.md', encoding='utf-8').read()
rows = {}
for ln in MD[MD.index('## Слайды'):MD.index('### Для dizayner')].split('\n'):
    m = re.match(r'\| (\d) \| (.*?) \| (.*?) \| (.*) \|\s*$', ln)
    if m: rows[int(m.group(1))] = (m.group(2), m.group(3))
def q(s):
    i, j = s.find('«'), s.rfind('»')
    return s[i + 1:j] if i >= 0 else s
def nb(s):
    s = re.sub(r'(\d+)–(\d+)', r'<span style="white-space:nowrap">\1–\2</span>', s)
    s = s.replace(' × ', '&nbsp;×&nbsp;'); s = re.sub(r'(\d) (м³|м²|м|т|см)\b', r'\1&nbsp;\2', s)
    for _ in range(2): s = re.sub(r"(^| )([А-Яа-яІіЇїЄєҐґ']{1,2}) ", r'\1\2&nbsp;', s)
    return s
O = lambda t: f'<span class="o">{t}</span>'
ST = 'stroke="#E4E4E2" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"'
def gen(x, y, s=1, col='#F28C1E'):  # генератор на рамі, вид збоку
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="0" y="0" width="120" height="70" fill="none" stroke="{col}" stroke-width="5"/>'
            f'<rect x="14" y="14" width="40" height="26" fill="none" stroke="{col}" stroke-width="4"/><path d="M70 20 H106 M70 34 H106 M120 20 H140 V8" stroke="{col}" stroke-width="4" fill="none"/>'
            f'<circle cx="22" cy="84" r="13" fill="none" stroke="{col}" stroke-width="5"/><circle cx="98" cy="84" r="13" fill="none" stroke="{col}" stroke-width="5"/></g>')
S = []
n = 8
def add(i, inner): S.append((f'k15_{i}', f'<div class="s" id="k15_{i}">{inner}</div>'))

# 1 обложка
sub = q(rows[1][1].split('Под заголовком:')[1]).replace(' Гортайте →', '&nbsp;Гортайте&nbsp;→')
add(1, photo('gen.jpg', 820, 'center 100%', '- Kenny') + '<div class="topfade"></div>' + LOGO + bottom(
    '<div class="label" style="color:#E4E4E2;text-shadow:0 2px 12px #000">ШПАРГАЛКА СЕЗОНУ · МАЙДАНЧИК НА ЩЕБЕНІ</div>'
    f'<div class="h" style="font-size:112px;margin-top:24px">{O("5 КРОКІВ,")} ЩОБ ГЕНЕРАТОР НЕ&nbsp;ПРОСІВ У&nbsp;ВІДЛИГУ</div>'
    f'<div class="body" style="margin-top:28px;color:#A6A6A6">{nb(sub)}</div>', 100)
    + BAR(1, n))

SCH = {
2: '''<svg width="936" height="250" viewBox="0 0 936 250">
<rect x="0" y="10" width="300" height="230" fill="#2E2E2E"/><text x="150" y="60" fill="#A6A6A6" font-size="30" text-anchor="middle">БУДИНОК</text>
<rect x="40" y="110" width="60" height="60" fill="none" stroke="#E4E4E2" stroke-width="4"/><rect x="200" y="110" width="60" height="60" fill="none" stroke="#E4E4E2" stroke-width="4"/>
<rect x="125" y="150" width="50" height="90" fill="none" stroke="#E4E4E2" stroke-width="4"/>
<path d="M310 125 H470" stroke="#F28C1E" stroke-width="5" stroke-dasharray="14 10"/><path d="M318 110 L304 125 L318 140 M462 110 L476 125 L462 140" stroke="#F28C1E" stroke-width="5" fill="none"/>
<text x="560" y="212" fill="#F28C1E" font-size="23" text-anchor="middle" style="font-family:Montserrat;font-weight:600">відстань —</text><text x="560" y="240" fill="#F28C1E" font-size="23" text-anchor="middle" style="font-family:Montserrat;font-weight:600">за інструкцією виробника</text>
''' + gen(490, 80) + '''
<path d="M700 160 Q790 230 880 160" stroke="#A6A6A6" stroke-width="5" fill="none"/><text x="790" y="236" fill="#A6A6A6" font-size="28" text-anchor="middle">НИЗИНА</text>
<path d="M750 40 L830 120 M830 40 L750 120" stroke="#F28C1E" stroke-width="9"/></svg>''',
3: '''<svg width="936" height="250" viewBox="0 0 936 250">
<rect x="180" y="10" width="576" height="230" fill="#E4E4E2"/><rect x="348" y="80" width="240" height="90" fill="#8C8C8C"/>
<text x="468" y="136" fill="#1C1C1C" font-size="34" text-anchor="middle">ГЕНЕРАТОР</text>
<g stroke="#F28C1E" stroke-width="5" fill="none"><path d="M468 74 V22 M454 36 L468 20 L482 36"/><path d="M468 176 V228 M454 214 L468 230 L482 214"/>
<path d="M342 125 H196 M210 111 L194 125 L210 139"/><path d="M594 125 H740 M726 111 L742 125 L726 139"/></g>
<text x="260" y="105" fill="#1C1C1C" font-size="26" text-anchor="middle">ПРОХІД</text><text x="676" y="105" fill="#1C1C1C" font-size="26" text-anchor="middle">ПРОХІД</text></svg>''',
4: '''<svg width="936" height="240" viewBox="0 0 936 240">
<rect x="0" y="120" width="936" height="120" fill="#4A3F36"/><text x="40" y="215" fill="#A6A6A6" font-size="28">ГЛИНА / ҐРУНТ</text>
<path d="M150 70 V112 H786 V70" stroke="#F28C1E" stroke-width="8" fill="none"/><text x="468" y="98" fill="#F28C1E" font-size="30" text-anchor="middle">ГЕОТЕКСТИЛЬ</text>
<text x="468" y="50" fill="#E4E4E2" font-size="30" text-anchor="middle">МІСЦЕ ПІД ЩЕБІНЬ</text>
<path d="M650 220 V150 M636 164 L650 148 L664 164" stroke="#A6A6A6" stroke-width="5" fill="none"/><path d="M620 200 L680 150" stroke="#F28C1E" stroke-width="7"/></svg>''',
5: '''<svg width="936" height="270" viewBox="0 0 936 270">
<rect x="0" y="230" width="936" height="40" fill="#4A3F36"/><path d="M60 228 H876" stroke="#F28C1E" stroke-width="6"/>
<rect x="60" y="150" width="816" height="76" fill="#8C8C8C"/><text x="468" y="202" fill="#1C1C1C" font-size="42" text-anchor="middle">ЗНИЗУ 20–40</text>
<rect x="60" y="96" width="816" height="52" fill="#E4E4E2"/><text x="468" y="136" fill="#1C1C1C" font-size="38" text-anchor="middle">ЗВЕРХУ 5–20</text>
''' + gen(394, 0, .9) + '''</svg>''',
6: '''<svg width="936" height="250" viewBox="0 0 936 250">
<rect x="0" y="10" width="150" height="230" fill="#2E2E2E"/><text x="75" y="130" fill="#A6A6A6" font-size="26" text-anchor="middle">БУДИНОК</text>
<path d="M150 200 H936" stroke="#A6A6A6" stroke-width="5"/><path d="M200 200 L230 140 L650 162 L680 200 Z" fill="#8C8C8C"/>
<path d="M240 128 L640 149" stroke="#E4E4E2" stroke-width="10"/><circle cx="275" cy="118" r="12" fill="#F28C1E"/>
<path d="M300 110 H360" stroke="#F28C1E" stroke-width="4"/><path d="M296 110 L310 102 M296 110 L310 118" stroke="#F28C1E" stroke-width="4"/>
<g stroke="#F28C1E" stroke-width="6" fill="none"><path d="M650 170 Q700 178 740 196"/><path d="M718 182 L742 197 L716 204"/></g>
<path d="M760 200 Q800 240 840 200" stroke="#F28C1E" stroke-width="6" fill="none"/><text x="800" y="170" fill="#F28C1E" font-size="26" text-anchor="middle">КАНАВКА</text>
<text x="450" y="100" fill="#E4E4E2" font-size="26" text-anchor="middle">ДОШКА З РІВНЕМ</text></svg>''',
}
for j in range(2, 7):
    t = rows[j][0]
    m = re.match(r'(\d\d) (.*)', t)
    k, tt = m.group(1), m.group(2)
    tt = re.sub(r' (\S{1,2}) ', r' \1&nbsp;', tt); tt = tt.replace('— ', '—&nbsp;')
    add(j, '<div class="flat"></div>' + NUM(j, n) + top(
        f'<div class="kick">{k}</div><div class="h" style="font-size:78px;margin-top:14px">{tt}</div>'
        + f'<div style="margin-top:34px">{SCH[j]}</div>'
        + f'<div class="body" style="font-size:34px;margin-top:30px">{nb(q(rows[j][1]))}</div>', 130) + BAR(j, n))

# 7 расчёт
c7 = rows[7][1]
main = q(c7.split('Мелко внизу')[0]); foot = q(c7.split('Мелко внизу:')[1])
steps = ['2 × 3 м = 6 м²', '15 см = 0,15 м', '6 × 0,15 = 0,9 м³']
st = ''.join(f'<span class="plate" style="font-size:38px">{x}</span><span class="ar" style="color:#F28C1E;font:700 38px Oswald;align-self:center">→</span>' for x in steps)
add(7, '<div class="flat"></div>' + f'<div class="ph" style="height:400px;background-image:url(img/f7030-band.jpg);background-position:center"></div><div class="fade" style="top:200px;height:202px"></div>'
    + '<div class="tag" style="left:72px;top:64px">СЕРПЕНЬ</div>' + NUM(7, n) + top(
    f'<div class="h" style="font-size:84px">СКІЛЬКИ ЩЕБЕНЮ {O("ПІДЕ")}</div>'
    f'<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:26px">{st}<span class="plate ob" style="font-size:38px">0,9 × 1,4 ≈ <span class="o">1,3 т</span></span></div>'
    f'<div class="body" style="font-size:31px;margin-top:28px">{nb(main)}</div>'
    f'<div class="small" style="margin-top:18px">{foot}</div>', 340) + BAR(7, n))

# 8 призыв
add(8, '<div class="flat"></div>' + LOGO + NUM(8, n) + top(
    f'<div class="h" style="font-size:104px">НАПИШІТЬ У&nbsp;ДИРЕКТ {O("«МАЙДАНЧИК»")}</div>'
    f'<div class="body" style="margin-top:44px;font-size:46px">{nb(q(rows[8][1]))}</div>', 330)
    + BAR(8, n))

open(D + '/k.html', 'w', encoding='utf-8').write(CSS + ''.join(h for _, h in S) + '</body></html>')
json.dump([i for i, _ in S], open(D + '/ids.json', 'w')); print(len(S), sorted(rows))
