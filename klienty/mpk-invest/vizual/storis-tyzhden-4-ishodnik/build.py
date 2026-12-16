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
# ---------- 10.12 Запитай Щебіньчика (версия 4.1, 16.12: без 2–5, графит без фото)
SG='style="display:block"'
S5,S3,S7='#5A5A5A','#A6A6A6','#2E2E2E'
CUT=f'<svg viewBox="0 0 920 440" width="920" height="440" {SG} fill="none" stroke-linecap="round" stroke-linejoin="round">'\
 f'<path d="M40 130H880" stroke="{S5}" stroke-width="4"/>'\
 + ''.join(f'<path d="M{x} {y}h{w}" stroke="{S5}" stroke-width="3" opacity=".6"/>' for x,y,w in [(90,170,60),(110,215,40),(80,260,70),(500,175,60),(540,225,50),(620,270,70),(720,190,50),(760,240,60),(130,305,50),(560,315,40)])\
 + f'<path d="M40 360H880" stroke="{S5}" stroke-width="3" stroke-dasharray="18 14"/>'\
 f'<text x="880" y="400" fill="{S3}" font-family="Montserrat" font-weight="500" font-size="26" text-anchor="end">МЕЖА ПРОМЕРЗАННЯ</text>'\
 f'<rect x="300" y="70" width="56" height="250" stroke="{S5}" stroke-width="3" stroke-dasharray="10 10"/>'\
 + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{S5}"/>' for x,y in [(310,300),(326,308),(343,298),(318,314),(338,312),(305,288),(348,286)])\
 + f'<rect x="300" y="20" width="56" height="250" fill="{S7}" stroke="{S3}" stroke-width="4"/>'\
 f'<path d="M386 250V40M362 64l24-26 24 26" stroke="{S3}" stroke-width="6"/></svg>'
POST=f'<svg viewBox="0 0 360 400" width="300" height="333" {SG} fill="none" stroke-linejoin="round">'\
 f'<path d="M0 80H360" stroke="{S5}" stroke-width="4"/>'\
 f'<path d="M110 80 L90 380 H270 L250 80" fill="{S7}" stroke="{S5}" stroke-width="3"/>'\
 + ''.join(f'<path d="M{100-(y-80)//15} {y}H{260+(y-80)//15}" stroke="{S5}" stroke-width="2"/>' for y in (170,250,330))\
 + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{S3}" opacity=".75"/>' for x,y,r in [(122,125,8),(140,150,9),(118,200,8),(138,225,9),(115,280,8),(140,300,9),(222,125,8),(240,155,9),(218,205,8),(244,230,9),(225,285,8),(248,305,9),(130,355,9),(160,345,8),(185,360,9),(210,348,8),(235,358,9)])\
 + f'<path d="M0 290H360" stroke="{S5}" stroke-width="3" stroke-dasharray="14 10"/>'\
 f'<rect x="160" y="10" width="40" height="315" fill="{S7}" stroke="{S3}" stroke-width="4"/></svg>'
LOGO10='<img class="logo" src="logo.png" style="top:260px">'
def say10(t,css): return say(t,'font-weight:500;'+css)
add('10-12_1',LOGO10+T(480,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 1/6')+'<div class="h" style="font-size:116px;margin-top:26px">ВОРОТА ВЗИМКУ <span class="o">НЕ ЗАЧИНЯЮТЬСЯ:</span> ПЕТЛІ ЧИ СТОВП?</div><div class="body" style="margin-top:30px;font-size:42px">Три зимові питання. Відповідає Щебіньчик.</div>')+say10('Не хапайся за ключ.<br>Спершу вгадай, хто винен.','left:80px;bottom:330px;width:560px')+SH(340,'right:40px;bottom:250px'))
add('10-12_2',T(250,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 2/6')+'<div class="h" style="font-size:120px;margin-top:26px">ВОРОТА ЧІПЛЯЮТЬ. <span class="o">ХТО ВИНЕН?</span></div>')+B(430,'<div class="body" style="color:#A6A6A6;font-size:34px">Відповідь — на наступній сторис.</div>',400)+say10('Вгадуй чесно, я не ображуся.','left:80px;bottom:300px;width:520px')+SH(260,'right:40px;bottom:270px'))
add('10-12_3',T(250,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 3/6')+'<div class="h" style="font-size:104px;margin-top:20px">ВІДПОВІДЬ: <span class="o">СТОВП</span></div><div style="margin-top:30px">'+CUT+'</div><div class="body" style="margin-top:26px;font-size:34px">Лід під стулкою скололи, петлі змастили, а засувка не попадає в гніздо, і стулки стали на різній висоті. Це стовп: мороз його підняв. Глинистий ґрунт навколо нього тримає воду. Вода замерзає й розширюється, і мерзлий ґрунт тягне стовп угору. Навесні земля відтане, а стовп на місце не сяде: під нього вже осипався ґрунт. Тому ворота гаража чи двору ОСББ з кожною зимою чіпляють сильніше.</div>')+say10('Бачиш? Петлі тут ні до чого.','left:330px;bottom:300px;font-size:30px')+SH(220,'left:60px;bottom:250px'))
H4=lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 4/6')+'<div class="h" style="font-size:96px;margin-top:20px">ЧИМ <span class="o">ОБСИПАТИ</span> СТОВП, ЩОБ НЕ ПІДНІМАЛО?</div>'
add('10-12_4_q',T(250,H4))
add('10-12_4',T(250,H4+'<div style="margin-top:30px;display:flex;gap:40px;align-items:center">'+POST+'<span class="plate">ЩЕБІНЬ 20–40</span></div><div class="body" style="margin-top:24px;font-size:33px">Гранітним щебенем 20–40. Навесні стовп перевстановлюють у ширшу яму, глибшу, ніж промерзає земля. На дно сиплять щебінь, навколо стовпа теж щебінь, шарами, і кожен шар трамбують. Щебінь сам не пучиться: замерзлий, він не розширюється і не тягне стовп угору, як мокра глина. Викопану глину назад не сиплять. Так ставлять стовпчики огорожі, стовп хвіртки, легкі ворота. Під важкі ворота низ бетонують, а пазуху вище засипають щебенем.</div>')+say10('Глину — геть, мене — в яму!','right:300px;bottom:290px;font-size:30px')+SH(200,'right:60px;bottom:250px'))
add('10-12_5',T(250,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 5/6')+'<div class="h" style="font-size:110px;margin-top:20px">ЩЕБІНЬ У ВАС <span class="o">ГРАНІТНИЙ?</span></div><div style="margin-top:40px"><span class="plate">ГРАНІТ · 5–10 … 40–70</span></div><div class="body" style="margin-top:40px;font-size:36px">Так, усі фракції щебеню в нашому прайсі гранітні: від 5–10 до 40–70 мм. Для обсипки стовпа це важливо. Вапняковий щебінь м\'якший, більше вбирає воду й гірше переносить мороз: у мокрій ямі він з роками кришиться, і дрібнота знову тримає вологу біля стовпа. Граніт щільний, мороз його не розколює, і через роки навколо стовпа те саме зерно.</div>')+say10('Граніт — це моє прізвище.','left:330px;bottom:320px')+SH(230,'left:60px;bottom:250px'))
add('10-12_6',LOGO10+T(460,lab('ЗАПИТАЙ ЩЕБІНЬЧИКА · 6/6')+'<div class="h" style="font-size:118px;margin-top:26px">ЯКЕ ПИТАННЯ РОЗІБРАТИ <span class="o">В СІЧНІ?</span></div>')+B(480,'<div class="body" style="color:#A6A6A6;font-size:34px">Збираємо питання для рубрики на січень.</div>',80).replace('left:80px','left:420px')+say10('Пиши, про що розповісти.<br>Найкраще питання розберу першим.','right:80px;bottom:270px;width:560px;font-size:30px')+SH(320,'left:40px;bottom:250px'))
open(D+'/s.html','w',encoding='utf-8').write(CSS+''.join(h for _,h in L)+'</body></html>')
json.dump([i for i,_ in L],open(D+'/ids.json','w'))
print(len(L))
