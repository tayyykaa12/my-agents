# Сторис недели 4 mpk-invest (8.12 «Коли холодно», 10.12 «Запитай Щебіньчика»): прозрачные слои текста (Playwright) + фон (ffmpeg, compose.py)
import json,os
D=os.path.dirname(os.path.abspath(__file__))
CSS='''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@500;600;800&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:Montserrat}
.gt{position:absolute;left:0;right:0;top:0;height:700px;background:linear-gradient(180deg,rgba(28,28,28,.92),rgba(28,28,28,.55) 55%,transparent)}
.gb{position:absolute;left:0;right:0;bottom:0;height:1100px;background:linear-gradient(0deg,#1C1C1C 0%,rgba(28,28,28,.9) 50%,transparent)}
.edge{position:absolute;left:0;right:0;height:160px;background:linear-gradient(180deg,transparent,#1C1C1C)}
.logo{position:absolute;left:80px;top:230px;width:240px}
.h{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:1.02}
.o{color:#F28C1E}
.label{font-weight:600;font-size:28px;letter-spacing:.22em;text-transform:uppercase;color:#A6A6A6}
.body{font-weight:500;font-size:38px;line-height:1.42;color:#E4E4E2}
.plate{display:inline-block;background:#E4E4E2;color:#1C1C1C;font-family:Oswald;font-weight:700;font-size:58px;padding:16px 30px;line-height:1.2}
.tag{position:absolute;right:80px;top:250px;background:#2E2E2E;color:#A6A6A6;font:600 26px Montserrat;letter-spacing:.2em;padding:12px 20px}
.say{position:absolute;background:#2E2E2E;border-left:8px solid #F28C1E;font:600 32px/1.35 Montserrat;padding:20px 26px;color:#fff}
.ico{display:flex;gap:30px;align-items:flex-start;margin-top:36px}
.ico .c{flex:none;width:96px;height:96px;border:3px solid #5A5A5A;border-radius:50%;display:flex;align-items:center;justify-content:center}
.ico .c svg{width:52px;height:52px;stroke:#F28C1E;fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
</style></head><body>'''
L=[]
def T(top,html,r=80): return f'<div style="position:absolute;left:80px;right:{r}px;top:{top}px">{html}</div>'
def B(bottom,html,r=80): return f'<div style="position:absolute;left:80px;right:{r}px;bottom:{bottom}px">{html}</div>'
LOGO='<img class="logo" src="logo.png">'
def lab(t): return f'<div class="label">{t}</div>'
def add(i,inner): L.append((i,f'<div class="s" id="{i}">{inner}</div>'))
def SH(w,css): return f'<img src="shch.png" style="position:absolute;width:{w}px;{css}">'
def say(t,css): return f'<div class="say" style="{css}">{t}</div>'
EDGE=lambda y:f'<div class="edge" style="top:{y-160}px"></div>'
# ---------- 8.12 Коли холодно
add('08-12_1','<div class="gt" style="height:560px"></div><div class="gb" style="height:1320px"></div>'+LOGO+B(330,lab('КОЛИ ХОЛОДНО · 1/6')+'<div class="h" style="font-size:132px;margin-top:26px">ПРИВЕЗЛИ ЩПС, А ВРАНЦІ КУПА <span class="o">ЯК КАМІНЬ?</span></div><div class="body" style="margin-top:30px">Верх узявся кіркою, лопата не бере. Розбираємо, чому так буває з ЩПС, піском і відсівом, а зі щебенем 20–40 — ні, і що зробити на об\'єкті до приїзду машини. На фото — наледь на бурті на нашій базі в Чернігові.</div>'))
add('08-12_2',EDGE(768)+T(830,lab('КОЛИ ХОЛОДНО · 2/6')+'<div class="h" style="font-size:96px;margin-top:22px">ЧОМУ ЩПС, ВІДСІВ І ПІСОК НА МОРОЗІ ЗМЕРЗАЮТЬСЯ, А ЩЕБІНЬ <span class="o">20–40</span> — НІ?</div>')+B(290,'<div class="body" style="color:#A6A6A6;font-size:34px">Відповідь — на наступній сторис.</div>'))
add('08-12_3',EDGE(960)+'<div class="tag">ТРАВЕНЬ</div>'+T(1000,lab('КОЛИ ХОЛОДНО · 3/6')+'<div class="h" style="font-size:92px;margin-top:20px">ВІДПОВІДЬ: <span class="o">Б.</span> ВОДА МІЖ ЗЕРНАМИ</div><div class="body" style="margin-top:24px;font-size:35px">Відсів — той самий граніт, тільки подрібнений до піщинки. Справа не в камені, а в розмірі зерна: між дрібними зернами тонкі проміжки, волога з них не стікає і на морозі склеює верх купи. У ЩПС теж є пісок, тому за ніч вона береться кіркою так само. Крізь щебінь 20–40 вода йде вниз, а граніт її майже не вбирає. Тому щебінь на відео з травня такий самий, як у бурті під снігом.</div>'))
SHOV='<svg viewBox="0 0 52 52"><path d="M26 4v26"/><path d="M18 30h16l-2 12a6 6 0 0 1-12 0z"/><path d="M21 4h10"/></svg>'
TARP='<svg viewBox="0 0 52 52"><path d="M6 36 26 14l20 22z"/><path d="M6 36h40"/><path d="M16 36v8M36 36v8"/></svg>'
add('08-12_4',T(300,lab('КОЛИ ХОЛОДНО · 4/6')+'<div class="h" style="font-size:112px;margin-top:24px">ДО ПРИЇЗДУ МАШИНИ: <span class="o">2 СПРАВИ</span> НА ОБ\'ЄКТІ</div>'
 +f'<div class="ico" style="margin-top:60px"><div class="c">{SHOV}</div><div class="body"><b style="color:#fff">1. Розчистіть заїзд і місце під купу.</b> На укоченому снігу гружений самоскид буксує, а пісок, висипаний просто на сніг, знизу примерзає до землі, і нижній шар потім відбивають ломом.</div></div>'
 +f'<div class="ico"><div class="c">{TARP}</div><div class="body"><b style="color:#fff">2. Пісок, відсів і ЩПС, які підуть у роботу не сьогодні, накрийте</b> плівкою або брезентом: сніг не потрапить усередину, а верх не візьметься кіркою.</div></div>'))
add('08-12_5','<div class="gt" style="height:820px"></div>'+T(250,lab('КОЛИ ХОЛОДНО · 5/6')+'<div class="h" style="font-size:120px;margin-top:24px">А ЯК ВАШ ОБ\'ЄКТ <span class="o">ВЗИМКУ?</span></div><div class="body" style="margin-top:24px;font-size:34px">Зачистка піввагона на нашій базі.</div>'))
add('08-12_6',LOGO+T(560,lab('КОЛИ ХОЛОДНО · 6/6')+'<div class="h" style="font-size:132px;margin-top:26px">НАПИШІТЬ У ДИРЕКТ <span class="plate" style="font-size:118px;padding:0 22px;vertical-align:baseline">ЗИМА</span></div><div class="body" style="margin-top:44px;font-size:42px">І додайте, яку фракцію і на який об\'єкт плануєте, — підкажемо, як прийняти її в мороз.</div>'))
# ---------- 10.12 Запитай Щебіньчика
add('10-12_1',LOGO+T(470,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 1/6')+'<div class="h" style="font-size:136px;margin-top:26px">ОЖЕЛЕДЬ НА ДОРІЖЦІ: СІЛЬ ЧИ <span class="o">ЩЕБІНЬ?</span></div><div class="body" style="margin-top:30px;font-size:42px">Три зимові питання про щебінь. Відповідає Щебіньчик.</div>')+say('Я на ожеледі не ковзаюсь.<br>Розкажу чому — тисни далі!','left:80px;bottom:420px;width:560px')+SH(430,'right:30px;bottom:260px'))
add('10-12_2',T(250,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 2/6')+'<div class="h" style="font-size:112px;margin-top:26px">А ЧИМ <span class="o">ПОСИПАЮТЬ</span> БІЛЯ ВАШОГО ОБ\'ЄКТА?</div>')+B(560,'<div class="body" style="color:#A6A6A6;font-size:34px">Відповідь Щебіньчика — далі.</div>',400)+say('Голосуй чесно, я не ображуся.','left:80px;bottom:300px;width:520px')+SH(300,'right:40px;bottom:270px'))
def ans(i,n,y,head,body,sy,shcss,saycss):
    return add(i,EDGE(y)+T(y+40,lab(f'ЗАПИТАЙ ЩЕБІНЬЧИКА · {n}/6')+f'<div class="h" style="font-size:96px;margin-top:20px">{head}</div><div class="body" style="margin-top:22px;font-size:35px">{body}</div>')+say(sy,saycss)+SH(230,shcss))
ans('10-12_3',3,864,'ФРАКЦІЯ <span class="o">2–5</span>','Сіль розтоплює лід, але тала вода вночі знову замерзає, а сольовий розчин роз\'їдає бетон і шви плитки. Річковий пісок обкатаний водою: зерна круглі, тримають гірше і за тиждень розносяться на взутті по коридорах. Зерна 2–5 дроблені й гострі: вмерзають у кірку, тримають підошву і не розчиняються. Навесні їх просто змітають.',
    'Мої молодші брати. Хрустять під ногами!','left:40px;top:640px','left:290px;top:690px;font-size:28px')
# 10.12_4: слой вопроса (_q) и полный
H4=lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 4/6')+'<div class="h" style="font-size:96px;margin-top:24px">У ПРАЙСІ «ПІСОК 2–5» І «ЩЕБІНЬ <span class="o">2/4</span>». ЦЕ РІЗНЕ?</div>'
add('10-12_4_q',T(250,H4))
add('10-12_4',T(250,H4+'<div style="margin-top:44px;display:flex;flex-direction:column;gap:18px;align-items:flex-start"><span class="plate">ПІСОК 2–5 = ЩЕБІНЬ 2/4</span><span class="plate" style="background:#A6A6A6">ПІСОК 0–5</span></div><div class="body" style="margin-top:36px;font-size:36px">Ні, у нашому прайсі це одна позиція. Зерно від 2 до 5 мм стоїть на межі між піском і щебенем, тому його називають і так, і так. А з піском з відсівів 0–5 не плутайте. У 0–5 є і пил, тому у відлигу він розмокає в кашу. З 2–5 дрібноту відсіяно, доріжка лишається чистою.</div>')+say('Запам\'ятай: нуль — значить з пилом.','left:80px;bottom:290px;width:560px;font-size:30px')+SH(250,'right:50px;bottom:260px'))
ans('10-12_5',5,760,'ЩЕБІНЬ У ВАС <span class="o">ГРАНІТНИЙ?</span>','Так, усі фракції щебеню в нашому прайсі гранітні: від 5–10 до 40–70 мм. Вапняковий щебінь м\'якший: під колесами вантажівок він кришиться. Тому під дорогу для вантажівок і під майданчик техніки беруть граніт: шар не перетворюється на пил після першого сезону.',
    'Граніт — це моє прізвище.','left:40px;bottom:250px','left:290px;bottom:320px')
add('10-12_6',LOGO+T(460,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 6/6')+'<div class="h" style="font-size:128px;margin-top:26px">ЯКЕ ПИТАННЯ РОЗІБРАТИ <span class="o">В СІЧНІ?</span></div><div class="body" style="color:#A6A6A6;font-size:36px;margin-top:30px">Збираємо питання для рубрики на січень.</div>')+say('Пиши, про що розповісти.<br>Найкраще питання розберу першим.','right:80px;bottom:330px;width:560px;font-size:30px')+SH(380,'left:30px;bottom:260px'))
open(D+'/s.html','w',encoding='utf-8').write(CSS+''.join(h for _,h in L)+'</body></html>')
json.dump([i for i,_ in L],open(D+'/ids.json','w'))
print(len(L))
