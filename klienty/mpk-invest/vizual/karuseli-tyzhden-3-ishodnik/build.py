# Карусели недели 3 mpk-invest (К7 30.11, К8 2.12, К9 4.12), 1080x1350
import json,os
D=os.path.dirname(os.path.abspath(__file__))
CSS='''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@500;600;800&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#444}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;margin-bottom:20px;background:#1C1C1C;color:#fff;font-family:Montserrat}
.ph{position:absolute;inset:0;background-size:cover;background-position:center;filter:grayscale(.92) brightness(.62) contrast(1.08)}
.gr{position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,28,28,.55) 0%,rgba(28,28,28,.1) 28%,rgba(28,28,28,.55) 52%,#1C1C1C 86%)}
.flat{position:absolute;inset:0;background:radial-gradient(120% 80% at 80% 0%,#262626 0%,#1C1C1C 60%,#161616 100%)}
.h{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:1}
.o{color:#F28C1E}
.label{font-weight:600;font-size:24px;letter-spacing:.24em;text-transform:uppercase;color:#A6A6A6}
.num{position:absolute;right:72px;top:72px;font-weight:600;font-size:22px;letter-spacing:.2em;color:#A6A6A6}
.kick{font-family:Oswald;font-weight:700;color:#F28C1E;font-size:44px;letter-spacing:.06em}
.body{font-weight:500;font-size:36px;line-height:1.42;color:#E4E4E2}
.plates{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px}
.plate{background:#E4E4E2;color:#1C1C1C;font-family:Oswald;font-weight:700;font-size:44px;padding:10px 24px;line-height:1.15}
.logo{position:absolute;left:72px;top:64px;width:210px}
.arrow{position:absolute;right:72px;bottom:72px;width:90px;height:90px;border:2px solid #5A5A5A;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:42px}
.myth{display:inline-block;background:#2E2E2E;border:3px solid #5A5A5A;font-family:Oswald;font-weight:700;font-size:40px;padding:6px 20px;color:#A6A6A6;text-decoration:line-through;text-decoration-color:#F28C1E;text-decoration-thickness:5px}
.say{position:absolute;background:#2E2E2E;border-left:8px solid #F28C1E;font:600 32px/1.35 Montserrat;padding:22px 28px}
.small{font-weight:500;font-size:26px;line-height:1.5;color:#A6A6A6}
.credit{position:absolute;right:20px;bottom:14px;font-size:15px;color:rgba(255,255,255,.45)}
.list div{display:flex;gap:26px;align-items:center;font-family:Oswald;font-weight:700;font-size:58px;text-transform:uppercase;margin:24px 0}
.list i{width:22px;height:22px;background:#F28C1E;flex:none}
</style></head><body>'''
S=[];E=lambda t:t
def plates(p): return '<div class="plates">'+''.join(f'<span class="plate">{x}</span>' for x in p)+'</div>' if p else ''
def bottom(html,b=110): return f'<div style="position:absolute;left:72px;right:72px;bottom:{b}px">{html}</div>'
def add(cid,i,n,inner): S.append((f'{cid}_{i}',f'<div class="s" id="{cid}_{i}">{inner}</div>'))
def photo(img,pos='center',credit=''): return f'<div class="ph" style="background-image:url(img/{img});background-position:{pos}"></div><div class="gr"></div>'+(f'<div class="credit">Фото: {credit} / Unsplash</div>' if credit else '')
NUM=lambda i,n:f'<div class="num">{i:02d}/{n:02d}</div>'
LOGO='<img class="logo" src="logo.png">'
SHB='<img src="shch.png" style="position:absolute;right:30px;bottom:0;width:{w}px">'
# ---------------- К7
n=8;c='k7'
add(c,1,n,photo('k7c.jpg','center 40%')+LOGO+bottom('<div class="label">ШПАРГАЛКА ДЛЯ ПРОРАБА</div><div class="h" style="font-size:132px;margin-top:22px">ЯКИЙ ЩЕБІНЬ КУДИ: <span class="o">6 ОБ\'ЄКТІВ</span></div><div class="body" style="margin-top:26px;color:#A6A6A6">Фракція під кожен тип об\'єкта. МПК Інвест, Чернігів. Гортайте →</div>',120)+'<div class="arrow">→</div>')
K7=[('01','ФУНДАМЕНТ І БЕТОН',['20–40','5–20'],'20–40 — масивні фундаменти і плити. 5–20 — стрічки, колони, перекриття з частою арматурою. Правило: зерно не більше ¾ просвіту між стрижнями.','fundament.jpg','Sim Kimhort'),
('02','ДОРОГИ І ПРОЇЗДИ',['40–70','ЩПС 0–70','ЩПС 0–40'],'Нижній шар основи — 40–70 або ЩПС 0–70. Верхній — ЩПС 0–40: дрібні зерна заповнюють пустоти між великими, і після катка шар тримає навантаження.','doroga-katok-snig.jpg','Ryan Ancill'),
('03','МАЙДАНЧИКИ І СТОЯНКИ',['40–70','20–40','5–10','5–20'],'Під вантажівки й техніку основа — 40–70, під легкові — 20–40. Зверху 5–10 або 5–20 на розклинцювання: дрібне зерно заклинює великі.','stoyanka.jpg','Guillaume Didelet'),
('04','ТРОТУАРНА ПЛИТКА',['ЩПС 0–40','20–40','ПІСОК З ВІДСІВІВ 0–5'],'Основа — ЩПС 0–40 або щебінь 20–40. Під саму плитку — вирівнювальний шар піску з відсівів дроблення.','plytka.jpg','Brett Jordan'),
('05','ДРЕНАЖ',['20–40','40–70'],'Навколо дренажної труби — 20–40. Поглинальні колодязі й широкі траншеї — 40–70. Граніт не розмокає, а вода йде крізь пустоти між зернами.','drenazh-truba.jpg','Brooke Balentine'),
('06','АСФАЛЬТ І ЗБВ',['5–10','10–20','5–20'],'5–10 і 10–20 ідуть в асфальтобетон. 5–20 — у товарний бетон і залізобетонні вироби.','asfalt-ukladnyk.jpg','Vadym Alyekseyenko')]
for j,(k,t,p,b,img,cr) in enumerate(K7,2):
    add(c,j,n,photo(img,'center 35%',cr)+NUM(j,n)+bottom(f'<div class="kick">{k}</div><div class="h" style="font-size:96px;margin-top:10px">{t}</div>'+plates(p)+f'<div class="body" style="margin-top:28px">{b}</div>',90))
add(c,8,n,'<div class="ph" style="background-image:url(img/man33b.jpg);background-position:center 45%;filter:grayscale(.95) brightness(.35)"></div><div class="gr"></div>'+LOGO+NUM(8,n)+bottom('<div class="h" style="font-size:130px">НАДІШЛІТЬ <span class="o">КОЛЕЗІ</span></div><div class="body" style="margin-top:28px">Тому, хто наступним замовлятиме щебінь на об\'єкт. Остаточну фракцію задає проєкт.</div><div class="small" style="margin-top:40px">Щебінь гранітний 5–10 … 40–70 мм, ЩПС, пісок. Об\'єми: від мішка до самоскида.<br>050 010 66 25 · 050 444 45 21 · <span class="o" style="font-weight:800">mpc-invest.com.ua</span></div>',100))
# ---------------- К8
n=7;c='k8'
def say(t,css): return f'<div class="say" style="{css}">{t}</div>'
add(c,1,n,'<div class="flat"></div>'+LOGO+f'<div style="position:absolute;left:72px;right:300px;top:260px"><div class="h" style="font-size:128px">ВЕЛИКИЙ ЩЕБІНЬ МІЦНІШИЙ? <span class="o">НІ.</span><br>І ЩЕ 3 МІФИ</div></div>'+say('Гортай — розкладу по фракціях!','left:72px;bottom:110px;width:520px')+SHB.format(w=380)+'<div class="arrow" style="left:72px;right:auto;bottom:40px;display:none">→</div>')
M8=[('МІФ 1','ЧИМ БІЛЬША ФРАКЦІЯ, ТИМ МІЦНІШЕ','<b class="o">ПРАВДА:</b> міцність задає порода. Граніт лишається гранітом і в 5–20, і в 40–70. Фракцію обирають під конструкцію: у бетон з частою арматурою 40–70 між стрижнями не пройде.',['5–20','40–70'],'Я маленький, але гранітний!','k8c.jpg'),
('МІФ 2','ЩПС — ЦЕ БРУДНИЙ ЩЕБІНЬ','<b class="o">ПРАВДА:</b> ЩПС — суміш зерен від 0 до 40 або 70 мм у підібраній пропорції. Дрібні зерна заповнюють пустоти між великими, тому основа з ЩПС ущільнюється краще, ніж з однієї фракції.',['ЩПС 0–40','ЩПС 0–70'],'Це не бруд, це рецепт!',None),
('МІФ 3','МОЖНА ВІДСИПАТИ ОДНИМ ТОВСТИМ ШАРОМ','<b class="o">ПРАВДА:</b> основу відсипають шарами по 15–20 см і ущільнюють кожен катком або віброплитою. Товстий шар ущільнюється лише зверху, а знизу лишається пухким і з часом просідає.',[],'Шар за шаром — і ніяких ям.','katok.jpg'),
('МІФ 4','ЩЕБІНЬ ПРОДАЮТЬ ЛИШЕ МАШИНАМИ','<b class="o">ПРАВДА:</b> беріть стільки, скільки треба об\'єкту — від мішка до самоскида. Рахуємо в тоннах.',[],'Хоч на доріжку, хоч на майданчик.','s56.jpg')]
for j,(m,t,b,p,sy,img) in enumerate(M8,2):
    bg=photo(img,'center 55%','Daniel Begel' if img=='katok.jpg' else '') if img else '<div class="flat"></div>'
    add(c,j,n,bg+NUM(j,n)+f'<div style="position:absolute;left:72px;right:72px;top:110px"><span class="myth">{m}</span><div class="h" style="font-size:88px;margin-top:22px">{t}</div></div>'+bottom(f'<div class="body" style="margin-right:250px">{b}</div>'+plates(p)+f'<div class="say" style="position:relative;margin-top:30px;display:inline-block;font-size:28px">{sy}</div>',80)+SHB.format(w=230))
add(c,6,n,'<div class="flat"></div>'+NUM(6,n)+'<div style="position:absolute;left:72px;right:72px;top:150px"><div class="kick">КОРОТКО</div><div class="list" style="margin-top:30px"><div><i></i>Фракція — під конструкцію</div><div><i></i>ЩПС — для щільної основи</div><div><i></i>Відсипати — шарами</div><div><i></i>Об\'єм — від мішка до самоскида</div></div></div>'+SHB.format(w=260))
add(c,7,n,'<div class="flat"></div>'+LOGO+NUM(7,n)+'<div style="position:absolute;left:72px;right:72px;top:250px"><div class="h" style="font-size:104px">НАПИШІТЬ <span class="plate" style="font-size:96px;padding:0 18px">ФРАКЦІЯ</span> У ДИРЕКТ — ЗРОБИМО <span class="o">РОЗРАХУНОК</span></div></div>'+say('Міфів більше нема. Лишилось вибрати фракцію.','left:72px;bottom:250px;width:560px')+bottom('<div class="small" style="margin-right:340px">МПК Інвест, Чернігів<br>050 010 66 25 · 050 444 45 21<br>mpc-invest.com.ua</div>',70)+SHB.format(w=320))
# ---------------- К9
n=8;c='k9'
add(c,1,n,photo('zyma-12.jpg','center')+LOGO+bottom('<div class="h" style="font-size:130px">ГРУДЕНЬ, СНІГ, А ЩЕБІНЬ ЇДЕ. <span class="o">ПОКАЗУЄМО БАЗУ</span></div><div class="body" style="margin-top:26px;color:#A6A6A6">Шість кадрів з нашої бази в Чернігові: від вагона до вашого об\'єкта. Гортайте →</div>',120)+'<div class="arrow">→</div>')
K9=[('01','ВАГОН','Цей піввагон прийшов на нашу базу залізницею. Розвантажують через люки в днищі.','zyma-01.jpg','center 60%',None),
('02','ЗАЧИСТКА ВРУЧНУ','Що не висипалось через люки, бригада вибирає лопатами. І в мороз теж.','zyma-03b.jpg','center 55%',None),
('03','БУРТИ','Матеріал лежить у буртах на відкритому майданчику. Сніг тільки зверху, між буртами — свіжі сліди техніки.','zyma-11.jpg','center',None),
('04','НАВАНТАЖУВАЧ','Фронтальний навантажувач набирає з бурту і завантажує машину. Кадр — з нашої бази після снігопаду.','zyma-05.jpg','center 40%',None),
('05','ВАГИ','На базі — автомобільні ваги. Щебінь продаємо в тоннах.','zyma-08.jpg','center 70%','ГАРАНТІЯ ТОЧНОЇ ВАГИ'),
('06','ДО ВАШОГО ОБ\'ЄКТА','Самоскид везе щебінь на ваш об\'єкт у Чернігові та області.','man32b.jpg','center 68%','ПРИВЕЗЕМО ВЧАСНО, ЩОБ МАЙСТРИ НЕ ЧЕКАЛИ')]
for j,(k,t,b,img,pos,pl) in enumerate(K9,2):
    add(c,j,n,photo(img,pos)+NUM(j,n)+bottom(f'<div class="kick">{k}</div><div class="h" style="font-size:100px;margin-top:10px">{t}</div><div class="body" style="margin-top:24px">{b}</div>'+(plates([pl]) if pl else ''),90))
add(c,8,n,'<div class="ph" style="background-image:url(img/zyma-07.jpg);filter:grayscale(.95) brightness(.35)"></div><div class="gr"></div>'+LOGO+NUM(8,n)+bottom('<div class="h" style="font-size:120px">ЗАМОВТЕ ДОСТАВКУ НА</div><div class="h o" style="font-size:96px;white-space:nowrap;margin-top:10px;text-transform:none">mpc-invest.com.ua</div><div class="body" style="margin-top:28px">Щебінь гранітний 5–10 … 40–70 мм, ЩПС, пісок. Об\'єми: від мішка до самоскида.</div><div class="small" style="margin-top:30px">050 010 66 25 · 050 444 45 21</div>',100))
open(D+'/k.html','w',encoding='utf-8').write(CSS+''.join(h for _,h in S)+'</body></html>')
json.dump([i for i,_ in S],open(D+'/ids.json','w')); print(len(S))
