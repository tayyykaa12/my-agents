# Карусели недели 4 mpk-invest (К11 7.12, К12 9.12, К13 11.12), 1080x1350
# Тексты берутся из teksty/2026-12-tyzhden-4-karuseli.md (таблицы «Слайды»)
import json, os, re
D = os.path.dirname(os.path.abspath(__file__))
MD = open(D + '/../../teksty/2026-12-tyzhden-4-karuseli.md', encoding='utf-8').read()

def section(n):
    a = MD.index(f'## Карусель {n} ')
    b = MD.find('\n## ', a + 5)
    s = MD[a:b if b > 0 else None]
    t = s[s.index('### Слайды'):]
    rows = {}
    for ln in t.split('\n'):
        m = re.match(r'\| (\d+) \|(.*)\|\s*$', ln)
        if m:
            rows[int(m.group(1))] = [c.strip() for c in m.group(2).split(' | ')]
    return rows

def q(cell):
    """Текст в «…» без пометки (≈N)."""
    cell = re.sub(r'\s*\(≈\d+\)', '', cell)
    i, j = cell.find('«'), cell.rfind('»')
    return cell[i + 1:j] if i >= 0 and j > i else cell

def big(cell):
    cell = re.sub(r'\*\*.*?\*\*', '', cell).strip()
    return cell.replace('«', '"').replace('»', '"') if cell.startswith(('1', '2', '3', '4', '5', '6', '7')) and '«' in cell else cell

CSS = '''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@500;600;800&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#444}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;margin-bottom:20px;background:#1C1C1C;color:#fff;font-family:Montserrat}
.ph{position:absolute;left:0;right:0;top:0;background-size:cover;background-position:center;filter:grayscale(.92) brightness(.66) contrast(1.08)}
.fade{position:absolute;left:0;right:0;background:linear-gradient(180deg,rgba(28,28,28,0) 0%,#1C1C1C 100%)}
.flat{position:absolute;inset:0;background:radial-gradient(120% 80% at 80% 0%,#262626 0%,#1C1C1C 60%,#161616 100%)}
.h{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:1.02}
.o{color:#F28C1E}
.label{font-weight:600;font-size:24px;letter-spacing:.22em;text-transform:uppercase;color:#A6A6A6}
.num{position:absolute;right:72px;top:72px;font-weight:600;font-size:22px;letter-spacing:.2em;color:#A6A6A6}
.kick{font-family:Oswald;font-weight:700;color:#F28C1E;font-size:64px;line-height:1}
.body{font-weight:500;font-size:34px;line-height:1.45;color:#E4E4E2}
.plates{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.plate{background:#E4E4E2;color:#1C1C1C;font-family:Oswald;font-weight:700;font-size:40px;padding:8px 22px;line-height:1.15}
.plate.dk{background:#2E2E2E;color:#A6A6A6;border:3px solid #5A5A5A}
.plate.ob{outline:5px solid #F28C1E;outline-offset:3px}
.logo{position:absolute;left:72px;top:64px;width:210px}
.arrow{position:absolute;right:72px;bottom:72px;width:90px;height:90px;border:2px solid #5A5A5A;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:42px}
.say{background:#2E2E2E;border-left:8px solid #F28C1E;font:600 30px/1.35 Montserrat;padding:20px 26px;display:inline-block}
.small{font-weight:500;font-size:26px;line-height:1.5;color:#A6A6A6}
.credit{position:absolute;right:20px;top:14px;font-size:15px;color:rgba(255,255,255,.5)}
.chk div{display:flex;gap:28px;align-items:center;font-family:Oswald;font-weight:700;font-size:50px;text-transform:uppercase;margin:0 0 26px;line-height:1.05}
.chk i{width:46px;height:46px;border:4px solid #F28C1E;flex:none;position:relative}
.chk i:after{content:'';position:absolute;left:11px;top:2px;width:14px;height:26px;border:solid #F28C1E;border-width:0 6px 6px 0;transform:rotate(45deg)}
.bar{position:absolute;left:72px;right:72px;bottom:54px;height:6px;background:#2E2E2E}
.bar b{display:block;height:100%;background:#F28C1E}
.form{display:inline-block;background:#E4E4E2;color:#1C1C1C;font-family:Oswald;font-weight:700;font-size:96px;padding:6px 30px 10px;line-height:1.1;border-bottom:6px solid #5A5A5A}
</style></head><body>'''

S = []
def add(cid, i, inner): S.append((f'{cid}_{i}', f'<div class="s" id="{cid}_{i}">{inner}</div>'))
def photo(img, h=760, pos='center', credit=''):
    return (f'<div class="ph" style="height:{h}px;background-image:url(img/{img});background-position:{pos}"></div>'
            f'<div class="fade" style="top:{h-360}px;height:362px"></div>'
            + (f'<div class="credit">Фото: {credit} / Unsplash</div>' if credit else ''))
def plates(p): return '<div class="plates">' + ''.join(f'<span class="plate {c}">{x}</span>' for x, c in p) + '</div>' if p else ''
def bottom(html, b=110, r=72): return f'<div style="position:absolute;left:72px;right:{r}px;bottom:{b}px">{html}</div>'
def top(html, t=150, r=72): return f'<div style="position:absolute;left:72px;right:{r}px;top:{t}px">{html}</div>'
NUM = lambda i, n: f'<div class="num">{i:02d}/{n:02d}</div>'
BAR = lambda i, n: f'<div class="bar"><b style="width:{i/n*100:.1f}%"></b></div>'
LOGO = '<img class="logo" src="logo.png">'
SHB = lambda w, r=30: f'<img src="shch.png" style="position:absolute;right:{r}px;bottom:0;width:{w}px">'
def hl(t, words):
    for w in words: t = t.replace(w, f'<span class="o">{w}</span>', 1)
    return t
def title(cell):
    m = re.match(r'(\d\d) (.*)', cell)
    k, t = (m.group(1), m.group(2)) if m else ('', cell)
    return k, re.sub(r' (\S{1,2})$', r'&nbsp;\1', t)

# ---------------- К11 · 10 слайдов
R = section(11); n = 10; c = 'k11'
add(c, 1, '<div class="flat"></div>' + LOGO + top(
    '<div class="label">ЧЕК-ЛИСТ ДЛЯ ЗАКУПІВЕЛЬ І ГРОМАД · 7 ПУНКТІВ</div>'
    '<div style="margin-top:56px"><span class="form">«ЩЕБІНЬ, 20 ТОНН»</span></div>'
    '<div class="h" style="font-size:132px;margin-top:34px">— ЦЕ ЩЕ <span class="o">НЕ ЗАЯВКА</span></div>', 260)
    + bottom(f'<div class="body" style="color:#A6A6A6;margin-right:120px">{q(R[1][1])}</div>', 120) + '<div class="arrow">→</div>')
PL11 = {2: [('20–40', ''), ('5–20', ''), ('ЩПС 0–40', ''), ('ЩПС 0–70', '')], 3: [('м³ → т', '')],
        4: [('ціна / т', ''), ('+ ПДВ', ''), ('+ доставка', 'dk')]}
PH11 = {5: ('gruntovka.jpg', 'center 60%', 'Annie Spratt'), 6: ('IMG_7030-5.jpg', 'center 62%', ''), 7: ('IMG_7027-4.jpg', 'center 45%', '')}
for j in range(2, 9):
    k, t = title(R[j][0]); body = q(R[j][1])
    if j in PH11:
        img, pos, cr = PH11[j]
        bg = photo(img, 620, pos, cr); tt = 470
    else:
        bg = '<div class="flat"></div>'; tt = 210
    fs = 34 if j in PH11 else 39
    add(c, j, bg + NUM(j, n) + top(f'<div class="kick">{k}</div><div class="h" style="font-size:84px;margin-top:14px">{t}</div>'
        + plates(PL11.get(j)) + f'<div class="body" style="margin-top:34px;font-size:{fs}px">{body}</div>', tt) + BAR(j, n))
items = [x.strip() for x in q(R[9][1].split('Внизу')[0]).split('·')]
foot = q(R[9][1].split('Внизу')[1])
add(c, 9, '<div class="flat"></div>' + NUM(9, n) + top('<div class="h" style="font-size:96px">ЧЕК-ЛИСТ <span class="o">ЗАЯВКИ</span></div>'
    '<div class="chk" style="margin-top:56px">' + ''.join(f'<div><i></i>{x}</div>' for x in items) + '</div>', 150)
    + bottom(f'<div class="body" style="color:#A6A6A6">{foot}</div>', 120) + BAR(9, n))
add(c, 10, '<div class="flat"></div>' + LOGO + NUM(10, n) + top('<div class="h" style="font-size:118px">НАДІШЛІТЬ ЗАЯВКУ ЗА ЦИМИ 7 ПУНКТАМИ <span class="o" style="white-space:nowrap">В ДИРЕКТ</span></div>'
    f'<div class="body" style="margin-top:44px;font-size:40px">{q(R[10][1])}</div>', 300)
    + bottom('<div class="small">МПК Інвест · Чернігів</div>', 110) + BAR(10, n))

# ---------------- К12 · 8 слайдов, ведёт Щебіньчик
R = section(12); n = 8; c = 'k12'
cov = big(R[1][0])
add(c, 1, '<div class="flat"></div>' + LOGO + top('<div class="label">ВІДПОВІДАЄ ЩЕБІНЬЧИК</div>'
    f'<div class="h" style="font-size:112px;margin-top:30px">{cov.replace("7 ВІДПОВІДЕЙ", '<span class="o" style="white-space:nowrap">7 ВІДПОВІДЕЙ</span>')}</div>'
    f'<div class="body" style="margin-top:30px;color:#A6A6A6;margin-right:280px">{q(R[1][1])}</div>', 250)
    + bottom(f'<div class="say">{q(R[1][2])}</div>', 90, 420) + SHB(400))
PL12 = {2: [(x, '') for x in ['5–10', '5–20', '10–20', '20–40', '40–70']], 3: [('ЦІНА / Т · З ПДВ', '')],
        5: [('6 × 10 м · 15 см → т', '')], 6: [('5–10', ''), ('5–20', 'ob'), ('10–20', '')],
        7: [('<s>ПГС: ОБКАТАНИЙ ГРАВІЙ</s>', 'dk'), ('ЩПС 0–40 · 0–70: ДРОБЛЕНЕ ЗЕРНО', '')]}
for j in range(2, 8):
    qq = big(R[j][0]); m = re.match(r'(\d)\. "(.*)"', qq)
    k, t = (m.group(1), m.group(2)) if m else ('', qq)
    bg = photo('IMG_7033-6.jpg', 520, 'center 40%') if j == 4 else '<div class="flat"></div>'
    tt = 400 if j == 4 else 150
    add(c, j, bg + NUM(j, n) + top(f'<div class="kick">{k}/7</div><div class="h" style="font-size:80px;margin-top:14px">«{t}»</div>'
        + plates(PL12.get(j)) + f'<div class="body" style="margin-top:30px;font-size:{32 if j == 4 else 36}px">{q(R[j][1])}</div>', tt if j == 4 else 190)
        + bottom(f'<div class="say" style="font-size:27px">{q(R[j][2])}</div>', 80, 300) + SHB(230, 20) + BAR(j, n))
add(c, 8, '<div class="flat"></div>' + LOGO + NUM(8, n) + top('<div class="kick">7/7</div><div class="h" style="font-size:96px;margin-top:14px">«ЯК ЗАМОВИТИ?»</div>'
    '<div class="h o" style="font-size:132px;margin-top:20px">ЗАТЕЛЕФОНУЙТЕ</div>'
    '<div class="h" style="font-size:72px;margin-top:30px;line-height:1.25">050 010 66 25<br>050 444 45 21</div>'
    f'<div class="body" style="margin-top:30px;margin-right:330px">{q(R[8][1].split("Мелко:")[1])}</div>', 210)
    + bottom(f'<div class="say">{q(R[8][2])}</div>', 90, 440) + SHB(380))

# ---------------- К13 · 8 слайдов
R = section(13); n = 8; c = 'k13'
add(c, 1, photo('zyma-11.jpg', 760, 'center') + LOGO + bottom('<div class="label">ПІДСУМКИ РОКУ · 5 СПРАВ ДО 31 ГРУДНЯ</div>'
    '<div class="h" style="font-size:128px;margin-top:24px">БУРТ ЩЕБЕНЮ Є, А В ОПИСІ — <span class="o">НУЛЬ</span></div>'
    f'<div class="body" style="margin-top:28px;color:#A6A6A6;margin-right:110px">{q(R[1][1])}</div>', 110) + '<div class="arrow">→</div>')
PL13 = {3: [('31.12', 'ob')], 5: [('20 × 30 м × 0,2 м = 120 м³', '')], 2: [('h · d → м³ → т', '')]}
PH13 = {4: ('lid.jpg', 'center', 'Paul Kapischka'), 6: ('IMG_7025-2.jpg', 'center 55%', '')}
for j in range(2, 7):
    k, t = title(R[j][0])
    if j in PH13:
        img, pos, cr = PH13[j]; bg = photo(img, 600, pos, cr); tt = 450
    else:
        bg = '<div class="flat"></div>'; tt = 210
    fs = 34 if j in PH13 else 39
    add(c, j, bg + NUM(j, n) + top(f'<div class="kick">{k}</div><div class="h" style="font-size:84px;margin-top:14px">{t}</div>'
        + plates(PL13.get(j)) + f'<div class="body" style="margin-top:34px;font-size:{fs}px">{q(R[j][1])}</div>', tt) + BAR(j, n))
items = [x.strip() for x in q(R[7][1].split('Внизу')[0]).split('·')]
foot = q(R[7][1].split('Внизу')[1])
add(c, 7, '<div class="flat"></div>' + NUM(7, n) + top('<div class="h" style="font-size:96px">П\'ЯТЬ <span class="o">«ТАК»</span> ДО КІНЦЯ РОКУ</div>'
    '<div class="chk" style="margin-top:60px">' + ''.join(f'<div><i></i>{x}</div>' for x in items) + '</div>', 150)
    + bottom(f'<div class="body" style="color:#A6A6A6">{foot}</div>', 120) + BAR(7, n))
add(c, 8, '<div class="flat"></div>' + LOGO + NUM(8, n) + top('<div class="h" style="font-size:124px"><span class="o">ПЕРЕШЛІТЬ</span> ТОМУ, ХТО ЗАКРИВАЄ РІК У ВАШІЙ КОМАНДІ</div>'
    f'<div class="body" style="margin-top:44px;font-size:40px">{q(R[8][1])}</div>', 280)
    + bottom('<div class="small">МПК Інвест · Чернігів</div>', 110) + BAR(8, n))

open(D + '/k.html', 'w', encoding='utf-8').write(CSS + ''.join(h for _, h in S) + '</body></html>')
json.dump([i for i, _ in S], open(D + '/ids.json', 'w')); print(len(S))
