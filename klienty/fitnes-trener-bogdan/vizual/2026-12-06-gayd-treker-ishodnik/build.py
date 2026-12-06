import json, html, sys
D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'content.json'))
E = lambda s: s  # тексты уже с разметкой <b>
DAYS = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Нд']

CSS = '''
@page{size:A4;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'DM Sans',sans-serif;color:#0E1A33;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#C2DCFF;padding:16mm 15mm 18mm}
.pg:last-child{page-break-after:auto}
.sig{position:absolute;right:12mm;bottom:8mm;font:500 10pt 'DM Sans';color:#0E1A33;opacity:.8}
.cover .sig{color:#fff}
h2{font:800 22pt/1.1 'Noto Sans';text-transform:uppercase;text-align:center;letter-spacing:.02em;margin-bottom:5mm}
h3{font:800 13pt/1.2 'Noto Sans';text-transform:uppercase;margin:6mm 0 3mm}
p,li{font-size:11pt;line-height:1.5}
.acc{color:#004AAD;font-weight:700}
/* cover */
.cover{background:#004AAD;color:#fff;padding:0}
.cover .ph{position:absolute;right:-6mm;bottom:0;height:205mm}
.cover .btn{position:absolute;left:15mm;top:40mm;border:1.6pt solid #fff;border-radius:3mm;padding:2.2mm 9mm;font:700 13pt 'Noto Sans';letter-spacing:.12em}
.cover h1{position:absolute;left:15mm;top:60mm;width:120mm;font:700 46pt/1.02 'Oswald';letter-spacing:.01em}
.cover .sub{position:absolute;left:15mm;top:143mm;width:92mm;font:500 13pt/1.4 'DM Sans';color:#E6F0FF}
.cover .chips{position:absolute;left:15mm;top:172mm;width:95mm;display:flex;flex-direction:column;gap:3mm}
.cover .chip{background:#fff;color:#004AAD;font:800 11pt 'Noto Sans';text-transform:uppercase;padding:2.6mm 4mm;border-radius:2mm;width:max-content}
.cover .tg{position:absolute;left:15mm;bottom:14mm;font:600 10.5pt 'DM Sans';color:#C2DCFF}
/* cards */
.card{background:#fff;border-radius:4mm;padding:5mm 6mm}
ul.rules{list-style:none;display:flex;flex-direction:column;gap:2.4mm}
ul.rules li{padding-left:7mm;position:relative}
ul.rules li:before{content:'';position:absolute;left:0;top:1.6mm;width:3mm;height:3mm;border-radius:50%;background:#004AAD}
table{width:100%;border-collapse:collapse;background:#fff;border-radius:3mm;overflow:hidden}
th,td{border:.6pt solid #9DBDF0;font-size:9.5pt;padding:2.6mm 2.5mm;text-align:left;vertical-align:middle}
th{background:#004AAD;color:#fff;font:700 9.5pt 'Noto Sans';text-align:center}
th:first-child{text-align:left}
.wk td{height:16mm}
.wk td:first-child{width:46mm;font-weight:600}
.wk tr.f td{background:#E3EEFF}
.wk tr.f td:first-child{color:#004AAD;font-weight:800}
.fill{display:inline-block;border-bottom:.8pt solid #0E1A33;min-width:30mm;height:5mm;vertical-align:bottom}
.line{border-bottom:.8pt solid #6C8FC7;height:10mm}
.focus{background:#004AAD;color:#fff;border-radius:4mm;padding:4.5mm 6mm;margin-bottom:5mm}
.focus .k{font:700 9pt 'Noto Sans';letter-spacing:.14em;opacity:.8}
.focus .t{font:700 22pt/1.05 'Oswald';margin:1.5mm 0 2mm;letter-spacing:.01em}
.focus p{color:#EAF2FF;font-size:10.5pt;line-height:1.5}
.qs{display:flex;flex-direction:column;gap:1.5mm}
.qs .q{font-size:10pt;font-weight:600}
.qs .line{height:11mm;margin-bottom:2mm}
.meas{margin-top:4mm;font-size:10.5pt;font-weight:700}
.muted{font-size:9pt;color:#3E557F;line-height:1.4}
.about{display:flex;gap:5mm;align-items:flex-end;margin-top:5mm}
.about img{height:56mm;flex:none}
.cta{background:#004AAD;color:#fff;border-radius:4mm;padding:5mm 6mm;margin-top:4mm}
.p7q .line{height:8mm;margin-bottom:1mm}
.cta p{font-size:10.5pt;color:#EAF2FF}
.cta .w{display:inline-block;background:#fff;color:#004AAD;font:800 15pt 'Noto Sans';padding:1mm 4mm;border-radius:2mm;margin:0 1mm}
'''

def wk_table(focus_row, n=0):
    rows = ''.join(
        f'<tr class="{"f" if r == focus_row else ""}"><td>{r.replace("правилом,","правилом (с. 4),") if n==1 else r}</td>' + '<td></td>' * 7 + '</tr>'
        for r in D['habits'])
    return '<table class="wk"><tr><th>Звичка</th>' + ''.join(f'<th>{d}</th>' for d in DAYS) + '</tr>' + rows + '</table>'

def qs(lst):
    return '<div class="qs">' + ''.join(f'<div class="q">{i+1}. {q}</div><div class="line"></div>' for i, q in enumerate(lst)) + '</div>'

pages = []
c = D['cover']
pages.append(f'''<section class="pg cover"><div class="btn">{c['btn']}</div><h1>{c['h1']}</h1><div class="sub">{c['sub']}</div>
<div class="chips">{''.join(f'<div class="chip">{x}</div>' for x in c['chips'])}</div>
<img class="ph" src="cover.png"><div class="tg">{c['tg']}</div><div class="sig">konoplyanik 2.0</div></section>''')

p2 = D['p2']
mrows = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td style="width:28mm"></td></tr>' for a, b in p2['meas'])
pages.append(f'''<section class="pg"><h2>Як користуватися</h2><div class="card"><ul class="rules">{''.join(f'<li>{x}</li>' for x in p2['rules'])}</ul></div>
<h3>Точка відліку</h3><p style="margin-bottom:3mm">{p2['meas_intro']}</p>
<table><tr><th>Замір</th><th>Як міряти</th><th>Старт</th></tr>{mrows}</table>
<p class="meas">Дата старту: <span class="fill" style="min-width:45mm"></span></p>
<h3>Моя мета на 4 тижні</h3><p class="muted">{p2['goal_hint']}</p><div class="line"></div><div class="line"></div><div class="line"></div>
<p class="muted" style="margin-top:4mm">{p2['doctor']}</p><div class="sig">konoplyanik 2.0</div></section>''')

for w in D['weeks']:
    extra = f'<p class="meas" style="margin:0 0 4mm">{w["extra"]}</p>' if w.get('extra') else ''
    pages.append(f'''<section class="pg"><h2>Тиждень {w['n']}</h2>
<div class="focus"><div class="k">ФОКУС ТИЖНЯ</div><div class="t">{w['focus']}</div><p>{w['text']}</p></div>{extra}
{wk_table(w['row'], w['n'])}
<h3>Підсумок тижня</h3>{qs(w['qs'])}
<p class="meas">{w['meas']}</p><div class="sig">konoplyanik 2.0</div></section>''')

p7 = D['p7']
srows = ''.join(f'<tr><td><b>{a}</b></td><td style="color:#6C8FC7">{b}</td><td></td><td></td></tr>' for a, b in p7['rows'])
pages.append(f'''<section class="pg"><h2>Підсумок 4 тижнів</h2>
<table class="sum"><tr><th>Показник</th><th>Старт</th><th>Тиждень 4</th><th>Різниця</th></tr>{srows}</table>
<p style="margin:3mm 0 2mm" class="muted">{p7['photo']}</p>
<div class="p7q">{qs(p7["qs"])}</div>
<div class="about"><img src="about.png"><div><h3 style="margin-top:0">Про мене</h3><p>{p7['about']}</p></div></div>
<div class="cta"><p>{p7['cta']}</p></div><div class="sig">konoplyanik 2.0</div></section>''')

open('tracker.html', 'w').write(f'''<!doctype html><html lang="uk"><head><meta charset="utf-8"><title>Трекер прогресу на 4 тижні</title>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=DM+Sans:wght@400;500;600;700;800&family=Noto+Sans:wght@700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>''')
print('ok', len(pages))
