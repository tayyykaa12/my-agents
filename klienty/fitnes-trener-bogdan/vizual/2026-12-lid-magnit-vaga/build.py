# Чек-лист «Чому вага стоїть. 12 перевірок» — 7 сторінок 1080×1350, брендбук Богдана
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
 ("Ти спиш менше 6 годин або ночі рвані.", "У дослідженні 2010 року ті самі люди худнули на однаковому дефіциті двічі: з 8,5 години сну і з 5,5. Після коротких ночей жиру в мінусі на вагах було на 55% менше, а голод — сильнішим щодня.", "Після ночі з тривогами сон не завжди в твоїх руках. Тоді на наступний день — вечеря з білком і 20 хвилин денного відпочинку, якщо є змога."),
]
BLOCKS = [  # (сторінка, блок, назва, підзаголовок, пункти)
 (2, 1, "ТАРІЛКА", "скільки ти їси насправді", range(0, 3)),
 (3, 1, "ТАРІЛКА", "скільки ти їси насправді", range(3, 6)),
 (4, 2, "ВАГИ", "вага йде, але її не видно", range(6, 9)),
 (5, 3, "ПОЗА ТАРІЛКОЮ", "де губиться дефіцит", range(9, 12)),
]
RES = [
 ("1–4", "Дефіцит є на папері, але не в тарілці. Їсти менше не потрібно — спершу побач, що ти вже їси."),
 ("5–6", "Їжі замало, і тіло відповідає голодом і зривами. Тут крок — додати білок і 200–300 ккал, а не урізати."),
 ("7–9", "Вага, найімовірніше, не стоїть. Її ховає вода. Два тижні нічого не змінюй у плані, рахуй середню вагу за тиждень і міряй талію."),
 ("10–12", "Тарілка в порядку, дефіцит губиться в рухах і сні. Тут допомагає не нова дієта, а кроки, тренування без «відпрацювання» і режим, підлаштований під твої ночі."),
 ("6+", "Твій план тримається на силі волі, а не на системі. Так довго не протримається ніхто, і справа не в характері."),
]
RES_HEAD = ["«Так» у пунктах 1–4", "«Так» у пунктах 5–6", "«Так» у пунктах 7–9", "«Так» у пунктах 10–12", "«Так» у 6 і більше пунктах або в усіх трьох блоках"]
e = html.escape

def foot(n):
    return f'<div class="foot"><span>@konoplyanik2.0</span><span>{n} / 7</span></div>'

def check():
    return '<div class="chk"><span class="box"></span><b class="y">ТАК</b><span class="box"></span><b>НІ</b></div>'

pages = []
pages.append(f'''<section class="pg cover">
<div class="ph" style="background-image:url(data:image/jpeg;base64,{img})"></div>
<div class="cv">
 <div class="kick">Чек-лист · 12 перевірок · 10 хвилин</div>
 <h1>ЧОМУ ВАГА<br><span class="r">СТОЇТЬ</span></h1>
 <p class="lead">Перш ніж урізати вечерю чи додавати ще одне кардіо, перевір, куди дівається твій дефіцит. Здебільшого він нікуди не зник. Він витікає в одному з трьох місць: <b>у тарілці, на вагах або поза тарілкою.</b></p>
 <p class="how">Як проходити: біля кожного пункту чесно постав «так» або «ні». Наприкінці побачиш, у якому блоці твоя причина.</p>
 <div class="sign">— Богдан Коноплянік, <span>тренер і кінезіотерапевт</span></div>
</div>{foot(1)}</section>''')

for pg, bl, name, sub, rng in BLOCKS:
    prog = ''.join(f'<i class="{"on" if i<=bl else ""}"></i>' for i in (1,2,3))
    its = ''.join(f'''<div class="it"><div class="num">{i+1}</div><div class="body">
<h3>{e(ITEMS[i][0])}</h3><p>{e(ITEMS[i][1])}</p><p class="do">{e(ITEMS[i][2])}</p>{check()}</div></div>''' for i in rng)
    pages.append(f'''<section class="pg{" roomy" if pg<5 else ""}">
<div class="hd"><div class="prog" style="text-transform:none">Блок {bl} з 3 <span class="bar">{prog}</span></div>
<h2>{name}<span>: {sub}</span></h2></div>
<div class="list">{its}</div>{foot(pg)}</section>''')

cards = ''.join(f'''<div class="card{' wide' if k==4 else ''}"><div class="tag">{RES[k][0]}</div><div><h4>{e(RES_HEAD[k])}</h4><p>{e(RES[k][1])}</p></div></div>''' for k in range(5))
pages.append(f'''<section class="pg">
<div class="hd"><div class="prog">Результат</div><h2>ЩО ПОКАЗАВ <span class="r2">ТВІЙ РЕЗУЛЬТАТ</span></h2></div>
<div class="cards">{cards}</div>{foot(6)}</section>''')

pages.append(f'''<section class="pg last">
<div class="hd"><div class="prog">Важливо</div><h2>КОЛИ ДО ЛІКАРЯ</h2></div>
<div class="doc"><p>Якщо всі 12 пунктів чесно «ні», а середня вага стоїть більше 6 тижнів, або з'явилися <b>постійна втома, мерзлякуватість, випадіння волосся, набряки</b>, чи ти почала приймати нові ліки, — покажи це терапевту.</p>
<p>Він вирішить, чи потрібен аналіз на ТТГ (гормон щитоподібної залози) та інші обстеження.</p></div>
<div class="next"><h2>ЩО <span class="r">ДАЛІ</span></h2>
<p class="cta">Напиши мені в Direct номери пунктів, де поставила «так».</p>
<p class="cta2">Я подивлюся особисто і скажу, який пункт змінити першим.</p>
<div class="handle">@konoplyanik2.0</div>
<div class="sign2">Богдан Коноплянік · тренер і кінезіотерапевт</div></div>
{foot(7)}</section>''')

CSS = '''
@page { size: 1080px 1350px; margin: 0 }
* { box-sizing: border-box; margin: 0; padding: 0 }
body { background: #0A0A0A; font-family: Montserrat, sans-serif; color: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact }
.pg { width: 1080px; height: 1350px; position: relative; overflow: hidden; background: #0A0A0A; padding: 84px 84px 0; page-break-after: always }
.foot { position: absolute; left: 84px; right: 84px; bottom: 46px; display: flex; justify-content: space-between; font: 600 22px Montserrat; color: #B3B3B3; border-top: 1px solid #2E2E2E; padding-top: 22px }
.r { color: #E1141B }
/* cover */
.cover { padding: 0 }
.cover .ph { position: absolute; left: 0; top: 0; width: 1080px; height: 760px; background-size: 1080px auto; background-position: 50% 0 }
.cover .ph::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,10,10,0) 45%, #0A0A0A 100%) }
.cv { position: absolute; left: 84px; right: 84px; top: 610px }
.kick { font: 600 24px Montserrat; color: #B3B3B3; letter-spacing: .04em; text-transform: uppercase }
h1 { font: 700 132px/0.96 Oswald, sans-serif; margin-top: 14px; letter-spacing: .005em }
.lead { font: 500 27px/1.45 Montserrat; margin-top: 30px; color: #fff }
.lead b { font-weight: 700 }
.how { font: 500 23px/1.45 Montserrat; color: #B3B3B3; margin-top: 18px }
.sign { margin-top: 26px; font: 700 24px Montserrat } .sign span { font-weight: 500; color: #B3B3B3 }
/* header */
.prog { font: 600 22px Montserrat; color: #B3B3B3; text-transform: uppercase; letter-spacing: .08em; display: flex; align-items: center; gap: 18px }
.bar { display: flex; gap: 8px } .bar i { width: 56px; height: 8px; border-radius: 4px; background: #2E2E2E } .bar i.on { background: #E1141B }
h2 { font: 700 72px/1.02 Oswald, sans-serif; margin-top: 14px }
h2 span { color: #B3B3B3; font-weight: 600; font-size: 44px }
h2 .r, h2 .r2 { color: #E1141B; font-size: 72px; font-weight: 700 }
.list { margin-top: 30px; display: flex; flex-direction: column; gap: 18px }
.it { display: flex; gap: 26px; background: #161616; border-radius: 22px; padding: 24px 30px 22px 24px }
.num { font: 700 70px/0.9 Oswald; color: #E1141B; min-width: 82px; text-align: center }
.body h3 { font: 700 28px/1.22 Montserrat; }
.body p { font: 500 20.5px/1.4 Montserrat; color: #D9D9D9; margin-top: 10px }
.body p.do { color: #fff; font-weight: 600 }
.roomy .body h3 { font-size: 29px } .roomy .body p { font-size: 21.5px; line-height: 1.42 } .roomy .list { gap: 20px }
.chk { display: flex; align-items: center; gap: 14px; margin-top: 14px }
.box { width: 42px; height: 42px; border: 3px solid #fff; border-radius: 8px }
.chk b { font: 700 24px Oswald; letter-spacing: .06em; margin-right: 30px } .chk b.y { color: #E1141B }
/* results */
.cards { margin-top: 34px; display: flex; flex-direction: column; gap: 16px }
.card { display: flex; gap: 26px; align-items: flex-start; background: #161616; border-radius: 22px; padding: 24px 30px }
.card .tag { font: 700 46px/1 Oswald; color: #E1141B; min-width: 150px }
.card h4 { font: 700 25px/1.28 Montserrat } .card p { font: 500 22px/1.4 Montserrat; color: #D9D9D9; margin-top: 8px }
.card.wide { background: #5C0A0D } .card.wide .tag { color: #fff } .card.wide p { color: #fff }
/* last */
.doc { margin-top: 30px; background: #161616; border-left: 8px solid #E1141B; border-radius: 0 22px 22px 0; padding: 34px 40px }
.doc p { font: 500 27px/1.48 Montserrat } .doc p + p { margin-top: 16px; color: #D9D9D9 } .doc b { font-weight: 700 }
.next { margin-top: 70px }
.next .cta { font: 700 44px/1.25 Montserrat; margin-top: 26px }
.next .cta2 { font: 500 28px/1.45 Montserrat; color: #D9D9D9; margin-top: 18px }
.handle { display: inline-block; margin-top: 40px; background: #E1141B; border-radius: 16px; padding: 20px 40px; font: 700 44px Oswald; letter-spacing: .02em }
.sign2 { margin-top: 26px; font: 500 22px Montserrat; color: #B3B3B3 }
'''
out = f'''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>'''
open(os.path.join(D, 'chek-list-vaga.html'), 'w').write(out)
print('ok')
