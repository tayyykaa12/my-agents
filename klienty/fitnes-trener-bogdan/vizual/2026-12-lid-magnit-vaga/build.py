# Чек-лист «Чому вага стоїть. 12 перевірок» — 9 сторінок (версія тексту 3) 1080×1350, брендбук Богдана
import base64, os, html
D = os.path.dirname(os.path.abspath(__file__))
FOTO = os.path.join(D, '../../foto/47-tsegla-temna-futbolka-ruky-na-poyasi.jpg')
img = base64.b64encode(open(FOTO, 'rb').read()).decode()

ITEMS = [
 ("Олію ти наливаєш «на око» і не записуєш.", "Столова ложка олії — 13–14 г жиру і близько 120 ккал. Три сковороди за день дають 360 ккал, яких немає в жодному звіті.", "Як перевірити: тиждень наливай олію столовою ложкою або змащуй сковороду силіконовим пензлем."),
 ("Ти п'єш калорії.", "Раф 350 мл — близько 300 ккал, лате 400 мл із сиропом — 250, склянка апельсинового соку — 110, келих вина — 120–130. Рідина майже не насичує, тому ці калорії йдуть поверх звичайної їжі.", "Почни з сиропу: мінус 60–70 ккал із кожної чашки."),
 ("Ти перекушуєш на ходу і пробуєш.", "Жменя горіхів, поки закипає чайник. Шматочок сиру, поки ріжеш салат. Ложка соусу «перевірити сіль». За день набирається 150–300 ккал, і жодна з них не відчувається як їжа.", "Правило: все, що з'їла стоячи, теж записуєш."),
 ("Твої вихідні не схожі на будні.", "П'ять буднів по −400 ккал — це −2000 за тиждень. Субота з піцою і неділя в гостях по +1000 — і тиждень закінчується в нулі.", "Заплануй на вихідні одну вільну їжу замість двох вільних днів."),
 ("У половині твоїх прийомів їжі майже немає білка.", "Вівсянка на воді, гречка з овочами, салат на вечерю — за день це може бути менше 40 г білка. Без нього голод повертається через 2 години, а на дефіциті тіло віддає м'язи разом із жиром.", "Орієнтир — 25–30 г білка в кожному основному прийомі: 2 яйця і 100 г сиру 5% на сніданок, 150 г курячого філе в обід."),
 ("Ти їси занадто мало.", "1000–1200 ккал на буднях здаються дисципліною. Але такий голод довго не тримається ні в кого: десь на третій-четвертий день він забирає своє з надлишком, найчастіше ввечері або у вихідні.", "Робочий дефіцит — 300–500 ккал від твоєї норми, а не половина тарілки."),
 ("Ти порівнюєш окремі дні.", "Солона вечеря чи суші — плюс 0,5–1 кг води наступного ранку. Порівняла таку суботу з минулим вівторком — і здається, що все стоїть.", "Зважуйся щоранку після туалету, до їжі, рахуй середнє за 7 днів і порівнюй середні між собою."),
 ("Ти зважуєшся в тиждень перед менструацією.", "За кілька днів до циклу тіло затримує воду, і вага буває вищою на 0,5–2 кг. Жир за цей час не з'являється.", "Порівнюй цей тиждень із таким самим тижнем минулого місяця."),
 ("Ти нещодавно почала силові або змінила програму.", "Після нового навантаження м'язи запасають більше глікогену, а кожен грам глікогену тримає близько 3 г води. Перші 2–4 тижні ваги можуть стояти, коли талія вже меншає.", "Раз на тиждень вранці міряй талію стрічкою на рівні пупка."),
 ("Ти стала менше ходити.", "На дефіциті тіло економить на рухах, яких ти не помічаєш: частіше сідаєш, менше ходиш, обираєш ліфт. Було 8000 кроків, стало 4000 — мінус 160–200 ккал на день, майже половина дефіциту.", "Відкрий у телефоні середнє за місяць до старту і порівняй із теперішнім."),
 ("Ти «відпрацьовуєш» їжу кардіо і віриш браслету.", "Пульс браслет міряє пристойно, а калорії — ні: у перевірці 7 популярних моделей (Стенфорд, 2017) похибка витрати була від 27 до 93%. Браслет пише «спалено 500», ти з'їдаєш за це перекус, а реально могла витратити 300.", "Тренування вважай бонусом до дефіциту, а не дозволом на десерт."),
 ("Ти спиш менше 6 годин або ночі рвані.", "У дослідженні 2010 року ті самі люди худнули на однаковому дефіциті двічі: з 8,5 години сну і з 5,5. Після коротких ночей жиру пішло на 55% менше, а голод був сильнішим щодня.", "Після ночі з тривогами сон не завжди в твоїх руках. Тоді на наступний день — вечеря з білком і 20 хвилин денного відпочинку, якщо є змога."),
]

import re
BLK = {1:("ТАРІЛКА","скільки ти їси насправді"),2:("ВАГИ","вага йде, але її не видно"),3:("ПОЗА ТАРІЛКОЮ","де губиться дефіцит")}
def blk(i): return 1 if i<6 else (2 if i<9 else 3)
PAIRS = [(0,1),(2,3),(4,5),(6,7),(8,9),(10,11)]
RES = [
 ("1–4","«Так» у пунктах 1–4","Дефіцит є на папері, але не в тарілці. Перш ніж їсти менше, побач, що ти вже їси."),
 ("5–6","«Так» у пунктах 5–6","«Так» у п. 5 — добери білок за рахунок частини гарніру або перекусу, калорії не додавай. «Так» у п. 6 — додай 200–300 ккал на день."),
 ("7–9","«Так» у пунктах 7–9","Вага, найімовірніше, не стоїть. Її ховає вода. Два тижні нічого не змінюй у плані, рахуй середню вагу за тиждень і міряй талію."),
 ("10–12","«Так» у пунктах 10–12","Тарілка в порядку, дефіцит губиться в рухах і сні. Тут допомагають кроки, тренування без «відпрацювання» і режим під твої ночі."),
 ("6+","«Так» у 6 і більше пунктах або в усіх трьох блоках","Твій план тримається на силі волі, а не на системі. Так довго не протримається ніхто, і справа не в характері."),
]
N = 9
def t(x):
    x = html.escape(x, quote=False)
    x = re.sub(r'(\d[\d,]*(?:–\d[\d,]*)?%?) (ккал|г|кг|мл|години|годин|хвилин|днів|тижні|тижнів|кроків|яйця)(?=[\s.,:;)]|$)', lambda m: '<span class="nw">'+m.group(1)+'&nbsp;'+m.group(2)+'</span>', x)
    x = re.sub(r'(\S) —', '\\1&nbsp;—', x)
    x = re.sub(r'п\. (\d)', 'п.&nbsp;\\1', x)
    x = re.sub(r'(?<![^\s(«])([уваіозкйУВАІОЗКЙ]) ', '\\1&nbsp;', x)
    return x
def foot(n): return f'<div class="foot"><span>@konoplyanik2.0</span><span>{n} / {N}</span></div>'
def check(): return '<div class="chk"><span class="box"></span><b class="y">ТАК</b><span class="box"></span><b>НІ</b></div>'
def item(i):
    return f'<div class="it"><h3><span class="num">{i+1}</span><span>{t(ITEMS[i][0])}</span></h3><p>{t(ITEMS[i][1])}</p><p class="do">{t(ITEMS[i][2])}</p>{check()}</div>'

pages = []
pages.append(f"""<section class="pg cover">
<div class="ph" style="background-image:url(data:image/jpeg;base64,{img})"></div>
<div class="cv">
 <div class="kick">Чек-лист · 12 перевірок · 10 хвилин</div>
 <h1>ЧОМУ ВАГА<br><span class="r">СТОЇТЬ</span></h1>
 <p class="lead">{t("Перш ніж урізати вечерю чи додавати ще одне кардіо, перевір, куди дівається твій дефіцит. Здебільшого він нікуди не зник. Він витікає в одному з трьох місць:")} <b>у&nbsp;тарілці, на вагах або поза тарілкою.</b></p>
 <p class="how">{t("Як проходити: біля кожного пункту чесно постав «так» або «ні». Наприкінці побачиш, у якому блоці твоя причина.")}</p>
 <div class="sign">— Богдан Коноплянік, <span>тренер і кінезіотерапевт</span></div>
</div>{foot(1)}</section>""")

for k,(a,b) in enumerate(PAIRS):
    pg = k+2; bl = blk(a); bl2 = blk(b)
    prog = ''.join(f'<i class="{"on" if i<=bl else ""}"></i>' for i in (1,2,3))
    body = item(a)
    if bl2!=bl:
        n2,s2 = BLK[bl2]
        body += f'<div class="sub2">Блок {bl2} з 3 · <b>{n2}</b>: {s2}</div>'
    body += item(b)
    n,sb = BLK[bl]
    pages.append(f"""<section class="pg">
<div class="prog">Блок {bl} з 3 <span class="bar">{prog}</span></div>
<h2>{n}<span>: {sb}</span></h2>
<div class="list">{body}</div>{foot(pg)}</section>""")

cards = ''.join(f'<div class="card{" wide" if k==4 else ""}"><h4><span class="tag">{r[0]}</span><span>{t(r[1])}</span></h4><p>{t(r[2])}</p></div>' for k,r in enumerate(RES))
pages.append(f"""<section class="pg">
<div class="prog">Підсумок</div><h2>ЩО ПОКАЗАВ <span class="r2">ТВІЙ РЕЗУЛЬТАТ</span></h2>
<div class="cards">{cards}</div>{foot(8)}</section>""")

pages.append(f"""<section class="pg last">
<div class="prog">Важливо</div><h2><span class="r2">▸</span> КОЛИ ДО ЛІКАРЯ</h2>
<div class="doc"><p>{t("Якщо всі 12 пунктів чесно «ні», а середня вага стоїть більше 6 тижнів, або з'явилися")} <b>постійна втома, мерзлякуватість, випадіння волосся, набряки</b>, {t("чи ти почала приймати нові ліки, — покажи це терапевту.")}</p>
<p class="m">{t("Він вирішить, чи потрібен аналіз на ТТГ (гормон щитоподібної залози) та інші обстеження.")}</p></div>
<div class="next"><h2>ЩО <span class="r2">ДАЛІ</span></h2>
<p class="cta">{t("Напиши мені в Direct номери пунктів, де поставила «так».")}</p>
<p class="cta2">{t("Я подивлюся особисто і скажу, який пункт змінити першим.")}</p></div>
{foot(9)}</section>""")

CSS = """
@page { size: 1080px 1350px; margin: 0 }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { background: #0A0A0A; font-family: Montserrat, sans-serif; color: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact }
.nw { white-space: nowrap }
.pg { width: 1080px; height: 1350px; position: relative; overflow: hidden; background: #0A0A0A; padding: 60px 72px 0; page-break-after: always }
.foot { position: absolute; left: 72px; right: 72px; bottom: 30px; display: flex; justify-content: space-between; font: 600 26px Montserrat; color: #B3B3B3; border-top: 1px solid #2E2E2E; padding-top: 16px }
.r { color: #E1141B }
.cover { padding: 0 }
.cover .ph { position: absolute; left: 0; top: 0; width: 1080px; height: 700px; background-size: 1080px auto; background-position: 50% 0 }
.cover .ph::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,10,10,0) 40%, #0A0A0A 100%) }
.cv { position: absolute; left: 72px; right: 72px; top: 520px }
.kick { font: 600 28px Montserrat; color: #B3B3B3; letter-spacing: .03em; text-transform: uppercase }
h1 { font: 700 136px/1.08 Oswald, sans-serif; margin-top: 12px }
.lead { font: 500 31px/1.42 Montserrat; margin-top: 28px }
.lead b { font-weight: 700 }
.how { font: 500 27px/1.42 Montserrat; color: #B3B3B3; margin-top: 18px }
.sign { margin-top: 22px; font: 700 27px Montserrat } .sign span { font-weight: 500; color: #B3B3B3 }
.prog { font: 600 26px Montserrat; color: #B3B3B3; letter-spacing: .04em; display: flex; align-items: center; gap: 18px }
.bar { display: flex; gap: 8px } .bar i { width: 56px; height: 8px; border-radius: 4px; background: #2E2E2E } .bar i.on { background: #E1141B }
h2 { font: 700 72px/1.02 Oswald, sans-serif; margin-top: 8px }
h2 span { color: #B3B3B3; font-weight: 600; font-size: 44px }
h2 .r2 { color: #E1141B; font-size: inherit; font-weight: 700 }
.list { margin-top: 24px; display: flex; flex-direction: column; gap: 20px }
.it { background: #161616; border-radius: 6px; padding: 24px 32px 22px }
.it h3 { font: 700 35px/1.2 Montserrat; display: flex; gap: 18px; align-items: baseline }
.num { font: 700 64px/0.8 Oswald; color: #E1141B; min-width: 44px }
.it p { font: 500 30px/1.36 Montserrat; color: #B3B3B3; margin-top: 10px }
.it p.do { color: #fff; font-weight: 600 }
.sub2 { font: 600 26px Montserrat; color: #B3B3B3; margin: 6px 0 -4px } .sub2 b { font: 700 34px Oswald; color: #fff; letter-spacing: .02em }
.chk { display: flex; align-items: center; gap: 16px; margin-top: 14px }
.box { width: 56px; height: 56px; border: 3px solid #fff; border-radius: 6px }
.chk b { font: 700 30px Oswald; letter-spacing: .06em; margin-right: 36px } .chk b.y { color: #E1141B }
.cards { margin-top: 24px; display: flex; flex-direction: column; gap: 12px }
.card { background: #161616; border-radius: 6px; padding: 20px 30px }
.card h4 { font: 700 28px/1.25 Montserrat; display: flex; gap: 18px; align-items: baseline }
.card .tag { font: 700 44px/1 Oswald; color: #E1141B; min-width: 120px }
.card p { font: 500 26px/1.37 Montserrat; color: #B3B3B3; margin-top: 8px }
.card.wide { background: #5C0A0D } .card.wide .tag { color: #fff } .card.wide p { color: #fff }
.doc { margin-top: 30px; background: #161616; border: 2px solid #2E2E2E; border-radius: 6px; padding: 34px 40px }
.doc p { font: 500 31px/1.45 Montserrat } .doc p.m { margin-top: 18px; color: #B3B3B3 } .doc b { font-weight: 700 }
.next { margin-top: 80px }
.next .cta { font: 700 48px/1.22 Montserrat; margin-top: 22px }
.next .cta2 { font: 500 31px/1.42 Montserrat; color: #B3B3B3; margin-top: 20px }
"""
out = f"""<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>"""
open(os.path.join(D, 'chek-list-vaga.html'), 'w').write(out)
print('ok')
