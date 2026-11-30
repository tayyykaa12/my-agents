# Сторис недели 3 mpk-invest: прозрачные слои текста (Playwright) + фон (ffmpeg)
import json,os
D=os.path.dirname(os.path.abspath(__file__))
CSS='''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@500;600;800&family=Bad+Script&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:Montserrat}
.gt{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(28,28,28,.92),rgba(28,28,28,.6) 55%,transparent)}
.gb{position:absolute;left:0;right:0;bottom:0;height:1150px;background:linear-gradient(0deg,#1C1C1C 0%,rgba(28,28,28,.93) 45%,transparent)}
.full{position:absolute;inset:0;background:#1C1C1C}
.flat{position:absolute;inset:0;background:radial-gradient(120% 70% at 85% 0%,#2a2a2a 0%,#1C1C1C 55%,#151515 100%)}
.logo{position:absolute;left:80px;top:230px;width:240px}
.h{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:1.02}
.o{color:#F28C1E}
.label{font-weight:600;font-size:28px;letter-spacing:.22em;text-transform:uppercase;color:#A6A6A6}
.body{font-weight:500;font-size:46px;line-height:1.38;color:#E4E4E2}
.plate{display:inline-block;background:#E4E4E2;color:#1C1C1C;font-family:Oswald;font-weight:700;font-size:58px;padding:18px 30px;line-height:1.2}
.ph{font-weight:800;font-size:68px;line-height:1.35}
.site{font-weight:800;font-size:56px;color:#F28C1E;margin-top:20px}
.script{font-family:'Bad Script';font-size:64px;color:#E4E4E2}
</style></head><body>'''
L=[]  # (id, html)
def T(top,html): return f'<div style="position:absolute;left:80px;right:80px;top:{top}px">{html}</div>'
def B(bottom,html): return f'<div style="position:absolute;left:80px;right:80px;bottom:{bottom}px">{html}</div>'
LOGO='<img class="logo" src="logo.png">'
def lab(t): return f'<div class="label">{t}</div>'
def add(i,inner): L.append((i,f'<div class="s" id="{i}">{inner}</div>'))
# ---------- 1.12 Точна вага (версия А)
add('01-12_1','<div class="gt" style="height:600px"></div><div class="gb" style="height:1400px"></div>'+LOGO+B(330,lab('ТОЧНА ВАГА · 1/6')+'<div class="h" style="font-size:128px;margin-top:26px">ТОННУ ЩЕБЕНЮ НА ОКО НЕ ВИЗНАЧИШ. ПОКАЗУЄМО ЗА <span class="o">3 КРОКИ.</span></div>'))
add('01-12_2','<div class="gt"></div>'+T(250,lab('ТОЧНА ВАГА · 2/6')+'<div class="h" style="font-size:118px;margin-top:26px">КРОК 1. МАШИНА ЗАЇЖДЖАЄ <span class="o">НА ВАГИ.</span></div><div class="body" style="margin-top:30px">Щебінь продаємо в тоннах, тому все починається тут.</div>'))
add('01-12_3','<div class="gt"></div>'+T(250,lab('ТОЧНА ВАГА · 3/6')+'<div class="h" style="font-size:118px;margin-top:26px">КРОК 2. ТАБЛО ПОКАЗУЄ <span class="o">ВАГУ.</span></div><div class="body" style="margin-top:30px">Кадр з наших ваг.</div>'))
add('01-12_4','<div class="gt"></div>'+T(250,lab('ТОЧНА ВАГА · 4/6')+'<div class="h" style="font-size:118px;margin-top:26px">КРОК 3. ПІСЛЯ ВАГ — <span class="o">ДОКУМЕНТИ.</span></div><div class="body" style="margin-top:30px">Кадр з нашого офісу.</div>'))
add('01-12_5','<div class="gt" style="height:700px"></div><div class="gb"></div>'+B(360,lab('ТОЧНА ВАГА · 5/6')+'<div class="h" style="font-size:136px;margin-top:26px">ВАГИ. ТАБЛО. ДОКУМЕНТИ.</div><div class="body o" style="margin-top:30px;font-weight:800;color:#F28C1E">Гарантія точної ваги.</div>'))
add('01-12_6','<div class="flat"></div>'+LOGO+T(620,lab('ТОЧНА ВАГА · 6/6')+'<div class="h" style="font-size:150px;margin-top:26px">ЗАМОВТЕ <span class="o">ДОСТАВКУ</span></div><div style="height:60px"></div><div class="ph">050 010 66 25</div><div class="ph">050 444 45 21</div><div class="site">mpc-invest.com.ua</div>')+'<img src="shch.png" style="position:absolute;right:40px;bottom:120px;width:460px">')
# ---------- 3.12 День менеджера (вопрос → через 2 с ответ: слой _q и полный)
def qa(i,n,q,ans,bottom=False):
    head=lab(f'ДЕНЬ МЕНЕДЖЕРА · {n}/7')+f'<div class="h" style="font-size:120px;margin-top:26px">{q}</div>'
    base='<div class="gt" style="height:1100px;background:linear-gradient(180deg,rgba(28,28,28,.94),rgba(28,28,28,.75) 60%,transparent)"></div>'
    if bottom: base+='<div class="gb" style="height:900px"></div>'
    add(i+'_q',base+T(250,head))
    add(i,base+T(250,head+ans))
add('03-12_1','<div class="gt" style="height:600px"></div><div class="gb" style="height:1500px"></div>'+LOGO+B(330,lab('ДЕНЬ МЕНЕДЖЕРА · 1/7')+'<div class="h" style="font-size:128px;margin-top:26px"><span class="o">5 ПИТАНЬ</span> НАШОМУ МЕНЕДЖЕРУ. ВІДПОВІСТЕ РАНІШЕ ЗА НЬОГО?</div>'))
qa('03-12_2',2,'“ЯКІ <span class="o">ФРАКЦІЇ</span> У ВАС Є?”','<div style="margin-top:40px"><span class="plate">ГРАНІТНИЙ ЩЕБІНЬ:<br>5-10, 5-20, 10-20, 20-40, 40-70 ММ</span></div><div class="body" style="margin-top:30px">Ще ЩПС і пісок: з відсівів та річковий.</div>')
qa('03-12_3',3,'“А ЩО ТАКЕ <span class="o">ЩПС</span>?”','<div class="body" style="margin-top:34px;font-size:52px">Щебенево-піщана суміш. У нас — 0-40 і 0-70 мм.</div>')
qa('03-12_4',4,'“А ЯКЩО ПОТРІБНО ЗОВСІМ ТРОХИ?”','<div class="body" style="margin-top:34px;font-size:52px">Об\'єми: <span class="o" style="font-weight:800">від мішка</span> до самоскида.</div>',bottom=True)
qa('03-12_5',5,'“А ВАГА БУДЕ <span class="o">ТОЧНА</span>?”','<div class="body" style="margin-top:34px;font-size:52px">Для цього на базі стоять автоваги. Показали їх у вівторок.</div>')
qa('03-12_6',6,'“КОЛИ ПРИВЕЗЕТЕ?”','<div class="body" style="margin-top:34px;font-size:52px">Привеземо <span class="o" style="font-weight:800">вчасно</span>, щоб майстри не чекали.</div>')
add('03-12_7','<div class="flat"></div>'+LOGO+T(560,lab('ДЕНЬ МЕНЕДЖЕРА · 7/7')+'<div class="h" style="font-size:140px;margin-top:26px">ВАШЕ ПИТАННЯ МОЖЕ БУТИ <span class="o">НАСТУПНИМ.</span></div>')+B(330,'<div class="body" style="color:#A6A6A6;font-size:40px">Відповіді — у сторис наступного тижня.</div>'))
# ---------- 6.12 День ЗСУ
add('06-12_1','<div class="full"></div>'+T(700,lab('6 ГРУДНЯ')+'<div class="h" style="font-size:132px;margin-top:30px">ДЯКУЄМО ЗБРОЙНИМ СИЛАМ УКРАЇНИ.</div><div class="body" style="margin-top:40px">За кожен ранок, у який Чернігів працює.</div>')+B(300,'<div class="script" style="text-align:right">Команда МПК Інвест</div>'))
open(D+'/s.html','w',encoding='utf-8').write(CSS+''.join(h for _,h in L)+'</body></html>')
json.dump([i for i,_ in L],open(D+'/ids.json','w'))
print(len(L))
