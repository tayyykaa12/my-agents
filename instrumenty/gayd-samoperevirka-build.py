import base64, io, os
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
FOTO = '/home/user/my-agents/klienty/fitnes-trener-bogdan/foto/07-svetr-cegla-vpevnena-poza-1.jpg'

im = ImageOps.exif_transpose(Image.open(FOTO)).convert('RGB')
w, h = im.size
im = im.crop((int(w*0.12), int(h*0.24), int(w*0.88), int(h*0.80)))
im.thumbnail((1400, 1400))
buf = io.BytesIO(); im.save(buf, 'JPEG', quality=88)
photo = 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()

INK = '#0B1B33'; AC = '#004AAD'; HL = '#2E8BFF'
S = f'fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"'
WALL = '<rect x="{x}" y="14" width="22" height="262" fill="#9DB9DE"/><line x1="10" y1="270" x2="390" y2="270" stroke="#9DB9DE" stroke-width="6"/>'

def head(x, y): return f'<circle cx="{x}" cy="{y}" r="17" fill="{INK}"/>'

svg = {}
svg[1] = (WALL.format(x=306) +
  f'<polyline points="180,266 213,206 244,150 250,74" {S}/>'
  f'<polyline points="244,150 292,198 228,262 272,266" {S}/>'
  f'<polyline points="248,86 302,106" {S}/>' + head(256, 50) +
  f'<circle cx="296" cy="198" r="15" fill="none" stroke="{HL}" stroke-width="5"/>'
  f'<line x1="272" y1="290" x2="306" y2="290" stroke="{HL}" stroke-width="4"/>'
  f'<line x1="272" y1="282" x2="272" y2="298" stroke="{HL}" stroke-width="4"/><line x1="306" y1="282" x2="306" y2="298" stroke="{HL}" stroke-width="4"/>'
  f'<text x="289" y="316" font-family="Montserrat" font-weight="700" font-size="20" fill="{HL}" text-anchor="middle">10 см</text>')
svg[2] = (WALL.format(x=78) +
  f'<polyline points="126,266 116,170 112,80" {S}/>'
  f'<polyline points="112,86 104,10" {S}/>' + head(118, 52) +
  f'<polyline points="112,86 186,96" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round" opacity=".25"/>'
  f'<path d="M196 92 C 196 40, 150 10, 116 6" fill="none" stroke="{HL}" stroke-width="4" stroke-dasharray="8 7"/>'
  f'<polygon points="108,6 124,0 122,14" fill="{HL}"/>'
  f'<line x1="104" y1="150" x2="104" y2="186" stroke="{HL}" stroke-width="5"/>'
  f'<text x="230" y="168" font-family="Montserrat" font-weight="700" font-size="18" fill="{HL}">поперек</text>'
  f'<text x="230" y="190" font-family="Montserrat" font-weight="700" font-size="18" fill="{HL}">біля стіни</text>')
svg[3] = (
  f'<rect x="20" y="168" width="250" height="26" rx="6" fill="#9DB9DE"/><rect x="34" y="194" width="12" height="76" fill="#9DB9DE"/><rect x="244" y="194" width="12" height="76" fill="#9DB9DE"/>'
  f'<line x1="10" y1="270" x2="390" y2="270" stroke="#9DB9DE" stroke-width="6"/>' + head(50, 146) +
  f'<polyline points="66,154 250,156" {S}/>'
  f'<polyline points="250,156 196,92 152,118" {S}/>'
  f'<polyline points="120,150 170,108" {S}/>'
  f'<polyline points="250,158 318,160 322,252" {S}/>'
  f'<line x1="258" y1="140" x2="322" y2="140" stroke="{HL}" stroke-width="4" stroke-dasharray="7 6"/>'
  f'<text x="336" y="146" font-family="Montserrat" font-weight="700" font-size="18" fill="{HL}">рівно</text>')
svg[4] = (
  f'<line x1="10" y1="270" x2="390" y2="270" stroke="#9DB9DE" stroke-width="6"/>' + head(200, 40) +
  f'<polyline points="200,62 200,150" {S}/>'
  f'<polyline points="182,72 158,112 184,146" {S}/><polyline points="218,72 242,112 216,146" {S}/>'
  f'<polyline points="186,154 186,266 166,266" {S}/>'
  f'<polyline points="214,154 226,178 222,214" {S}/>'
  f'<line x1="150" y1="152" x2="250" y2="152" stroke="{HL}" stroke-width="5"/>'
  f'<line x1="150" y1="152" x2="138" y2="152" stroke="{HL}" stroke-width="5"/>'
  f'<text x="262" y="158" font-family="Montserrat" font-weight="700" font-size="18" fill="{HL}">таз рівно</text>'
  f'<circle cx="310" cy="60" r="30" fill="none" stroke="{HL}" stroke-width="5"/>'
  f'<text x="310" y="67" font-family="Montserrat" font-weight="700" font-size="19" fill="{HL}" text-anchor="middle">30 с</text>')
svg[5] = (
  f'<line x1="10" y1="270" x2="390" y2="270" stroke="#9DB9DE" stroke-width="6"/>' + head(214, 82) +
  f'<polyline points="252,266 214,262 228,196 166,190 204,108" {S}/>'
  f'<polyline points="204,116 292,124" {S}/>'
  f'<rect x="326" y="150" width="34" height="60" rx="7" fill="none" stroke="{HL}" stroke-width="5"/>'
  f'<circle cx="343" cy="198" r="4" fill="{HL}"/>'
  f'<line x1="150" y1="196" x2="270" y2="196" stroke="{HL}" stroke-width="4" stroke-dasharray="7 6"/>'
  f'<text x="140" y="190" font-family="Montserrat" font-weight="700" font-size="18" fill="{HL}" text-anchor="end">стегна</text><text x="140" y="212" font-family="Montserrat" font-weight="700" font-size="18" fill="{HL}" text-anchor="end">паралельно</text>')

TESTS = [
 ('КОЛІНО ДО СТІНИ', 'гомілкостоп',
  'Стань обличчям до стіни, великий палець стопи — за 10 см від неї. Не відриваючи п\'яту, нахили коліно вперед до стіни. Потім друга нога.',
  'Коліно торкається стіни з 10 см, п\'ята на підлозі.',
  'Гомілкостоп обмежений. У присіді коліно не може піти вперед, і тіло шукає обхід: п\'яти відриваються або корпус сильно падає вперед, навантаження йде в поперек.',
  'Запиши, на скільки сантиметрів вийшло, і різницю між ногами.'),
 ('РУКИ ВГОРУ БІЛЯ СТІНИ', 'плечі й грудний відділ',
  'Стань спиною до стіни, п\'яти за 10 см від неї, коліна м\'які. Потилиця, лопатки й поперек біля стіни: між попереком і стіною проходить тільки долоня. Повільно підніми прямі руки вперед і вгору.',
  'Великі пальці торкаються стіни над головою, поперек не відходить, ребра не «виїжджають» уперед.',
  'Руки зупиняються раніше або поперек прогинається. Жими над головою поки підуть із компенсацією через поперек і шию.',
  None),
 ('КРАЙ ЛІЖКА', 'передня поверхня стегна',
  'Сядь на самий край ліжка, ляж на спину, притягни одне коліно руками до грудей. Друга нога вільно звисає.',
  'Стегно ноги, що звисає, лежить на ліжку, гомілка висить майже вертикально.',
  'Стегно піднімається над ліжком — згиначі стегна вкорочені, часто після сидячої роботи. Гомілка відходить уперед — затиснутий прямий м\'яз стегна. Такі м\'язи тягнуть таз уперед і посилюють прогин у попереку.',
  None),
 ('СТІЙКА НА ОДНІЙ НОЗІ', 'таз і стопа',
  'Стань перед дзеркалом, руки на поясі, підніми одне коліно до рівня стегна. Стій 30 секунд. Потім друга нога.',
  '30 секунд без підстрибувань, таз рівний, стопа не завалюється всередину.',
  'Таз просідає в бік піднятої ноги — середній сідничний м\'яз опорної ноги не втримує його. Стопа завалюється — слабка арка. У випадах і на сходах коліно поїде всередину.',
  None),
 ('ПРИСІД ІЗ РУКАМИ ВПЕРЕД', 'усе разом',
  'Стопи на ширині плечей, руки витягнуті вперед. 5 повільних присідань так глибоко, як виходить без болю. Зніми себе на телефон спереду і збоку.',
  'П\'яти на підлозі, коліна йдуть за напрямком пальців ніг, спина рівна, стегна хоча б паралельно підлозі.',
  None,
  None),
]

FOOT = '<div class="foot">konoplyanik 2.0</div>'
pages = []
pages.append(f'''<section class="page cover">
<div class="pill">ГАЙД</div>
<h1>САМОПЕРЕВІРКА<br>ЗА 5 ХВИЛИН</h1>
<p class="sub">5 тестів біля стіни: з чим твоє тіло прийде на перше тренування</p>
<div class="need"><b>Що потрібно</b><span>стіна</span><span>ліжко</span><span>дзеркало або телефон на таймері</span><span>босоніж і зручний одяг</span></div>
<div class="photo"><img src="{photo}" alt=""></div>
<div class="by">Богдан Коноплянік<br><small>тренер і кінезіотерапевт</small></div>
{FOOT}</section>''')
for i, (t, sub, how, norm, bad, note) in enumerate(TESTS, 1):
    badhtml = f'<div class="blk bad"><h3>Не виходить</h3><p>{bad}</p></div>' if bad else ''
    if i == 5:
        badhtml = ('<div class="blk bad"><h3>Що записати</h3><ul>'
                   '<li><b>П\'яти відриваються</b> — дивись тест 1</li>'
                   '<li><b>Коліна йдуть усередину</b> — тест 4</li>'
                   '<li><b>Корпус сильно падає вперед або поперек округлюється внизу</b> — тест 1</li></ul></div>')
    notehtml = f'<p class="note">{note}</p>' if note else ''
    pages.append(f'''<section class="page in">
<div class="num">ТЕСТ {i} / 5</div>
<h2>{t}</h2><div class="what">{sub}</div>
<div class="pic"><svg viewBox="0 0 400 330" xmlns="http://www.w3.org/2000/svg">{svg[i]}</svg></div>
<div class="blk"><h3>Як</h3><p>{how}</p></div>
<div class="blk ok"><h3>Норма</h3><p>{norm}</p></div>
{badhtml}{notehtml}
{FOOT}</section>''')
rows = ['1. Коліно до стіни, см', '2. Руки вгору: так / ні', '3. Стегно на ліжку: так / ні', '4. Стійка 30 с: так / ні, що помітила', '5. Присід: п\'яти / коліна / поперек']
tr = ''.join(f'<tr><td>{r}</td><td></td><td></td><td></td><td></td></tr>' for r in rows)
pages.append(f'''<section class="page in">
<h2>ТВОЇ РЕЗУЛЬТАТИ</h2>
<p class="lead">Запиши, що вийшло сьогодні, і перевір себе ще раз через 4 тижні.</p>
<table><thead><tr><th rowspan="2">Тест</th><th colspan="2">Сьогодні, дата ______</th><th colspan="2">Через 4 тижні, дата ______</th></tr>
<tr><th>ліва</th><th>права</th><th>ліва</th><th>права</th></tr></thead><tbody>{tr}</tbody></table>
<div class="warn"><b>Важливо.</b> Це самоперевірка, а не діагностика. Біль під час тесту — зупинись і звернися до лікаря.</div>
<div class="cta">Який тест не вийшов з першого разу? Напиши в коментарях під постом.</div>
<div class="sign">Богдан Коноплянік · тренер і кінезіотерапевт · <a href="https://t.me/tvoiprovidnukyformy">t.me/tvoiprovidnukyformy</a></div>
{FOOT}</section>''')

html = f'''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
<style>
@page {{ size: A4; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ font-family: Montserrat, sans-serif; color: {INK}; -webkit-print-color-adjust: exact; print-color-adjust: exact }}
.page {{ width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; padding: 18mm 18mm 16mm }}
.foot {{ position: absolute; right: 16mm; bottom: 9mm; font-size: 10px; font-weight: 600; opacity: .7 }}
.cover {{ background: {AC}; color: #fff }}
.cover .foot {{ color: #fff; right: auto; left: 18mm }}
.pill {{ display: inline-block; border: 2px solid #fff; border-radius: 8px; padding: 6px 26px; font: 700 14px Montserrat; letter-spacing: .12em }}
h1 {{ font: 700 64px/1.02 Oswald, sans-serif; margin-top: 14mm; letter-spacing: .01em }}
.sub {{ font-size: 17px; font-weight: 600; margin-top: 6mm; max-width: 120mm; line-height: 1.4 }}
.need {{ margin-top: 10mm; display: flex; flex-direction: column; gap: 8px; font-size: 15px; font-weight: 500; max-width: 80mm }}
.need b {{ font: 700 12px Montserrat; letter-spacing: .12em; text-transform: uppercase; color: #C2DCFF; margin-bottom: 2px }}
.need span::before {{ content: ''; display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: #C2DCFF; margin-right: 10px }}
.photo {{ position: absolute; right: 0; bottom: 0; width: 112mm; height: 150mm; overflow: hidden; border-top-left-radius: 22px }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; object-position: 50% 30% }}
.by {{ position: absolute; left: 18mm; bottom: 20mm; font: 700 18px Oswald; letter-spacing: .02em }}
.by small {{ font: 500 12px Montserrat; opacity: .85 }}
.in {{ background: #C2DCFF }}
.num {{ font: 700 12px Montserrat; letter-spacing: .14em; color: {AC} }}
h2 {{ font: 700 40px/1.05 Oswald, sans-serif; margin-top: 3mm; color: {INK} }}
.what {{ font-size: 17px; font-weight: 600; color: {AC}; margin-top: 2mm }}
.pic {{ background: #fff; border-radius: 18px; margin: 6mm 0; padding: 6mm 10mm; height: 100mm; display: flex; align-items: center; justify-content: center }}
.pic svg {{ height: 100%; width: auto }}
.blk {{ background: rgba(255,255,255,.55); border-radius: 12px; padding: 5mm 6mm; margin-bottom: 4.5mm; border-left: 5px solid #8FB4E3 }}
.blk.ok {{ border-left-color: {AC} }}
.blk.bad {{ border-left-color: {INK} }}
.blk h3 {{ font: 700 12px Montserrat; letter-spacing: .12em; text-transform: uppercase; color: {AC}; margin-bottom: 1.5mm }}
.blk p, .blk li {{ font-size: 15.5px; line-height: 1.5; font-weight: 500 }}
.blk ul {{ padding-left: 5mm }}
.note {{ font-size: 15px; font-weight: 700; color: {AC}; margin-top: 1mm }}
.lead {{ font-size: 15px; font-weight: 600; margin: 4mm 0 8mm }}
table {{ width: 100%; border-collapse: collapse; background: #fff; border-radius: 12px; overflow: hidden; font-size: 14px }}
th {{ background: {AC}; color: #fff; font-weight: 700; padding: 3mm; text-align: left; border: 1px solid #fff }}
td {{ border: 1px solid #C2DCFF; padding: 0 3mm; height: 22mm; font-weight: 600 }}
td:first-child {{ width: 62mm }}
.warn {{ margin-top: 10mm; background: {INK}; color: #fff; border-radius: 12px; padding: 5mm 6mm; font-size: 15px; line-height: 1.5 }}
.warn b {{ color: #8FC3FF }}
.cta {{ margin-top: 6mm; font: 700 20px/1.3 Oswald; color: {AC} }}
.sign {{ position: absolute; left: 18mm; bottom: 16mm; font-size: 12px; font-weight: 700; color: {AC} }}
.sign a {{ color: {AC}; text-decoration: none }}
</style></head><body>{"".join(pages)}</body></html>'''
open(os.path.join(HERE, 'samoperevirka.html'), 'w', encoding='utf-8').write(html)
print('ok')
