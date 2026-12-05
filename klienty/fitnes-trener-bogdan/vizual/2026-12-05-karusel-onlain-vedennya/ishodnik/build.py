# Карусель Богдана 5.12 «Онлайн-ведення: 4 етапи» (К1) — текст после redaktor, круг 2
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
def acc(t): return re.sub(r'\*(.+?)\*',r'<span class="r">\1</span>',t)
CSS=open(D+'/base.css.txt').read()
EXTRA='''
.tag{font:600 26px Montserrat;color:#B3B3B3;letter-spacing:3px;text-transform:uppercase;margin-bottom:22px}
.body b{font-weight:800}
.cap{font:600 28px Montserrat;color:#B3B3B3;margin-top:22px}
.eh{font:700 30px Montserrat;color:#B3B3B3;letter-spacing:4px;margin-bottom:14px}
.row{display:flex;gap:20px;align-items:stretch;margin-top:20px}
.row>div{flex:1;background:#161616;border:2px solid #2E2E2E;padding:20px 24px;font:600 29px/1.3 Montserrat}
.row .ar{flex:0 0 46px;background:none;border:0;padding:0;font:700 52px/1 Oswald;color:#E1141B;display:flex;align-items:center}
.row small{display:block;font:600 21px Montserrat;color:#B3B3B3;letter-spacing:2px;margin-bottom:6px}
.clock{font:700 170px/1 Oswald;color:#E1141B;letter-spacing:2px}
.ln div{font:500 33px/1.4 Montserrat;padding:22px 0 22px 40px;border-top:2px solid #2E2E2E;position:relative}
.ln div:last-child{border-bottom:2px solid #2E2E2E}
.ln div:before{content:"—";position:absolute;left:0;color:#B3B3B3}
.ln b{font-weight:800}
.chipsx{display:flex;gap:14px;flex-wrap:wrap;margin-top:26px}
.chipsx span{border:2px solid #2E2E2E;background:#161616;padding:12px 20px;font:700 28px Montserrat}
.chipsx span:before{content:"▸ ";color:#E1141B}
'''
CSS=CSS.replace('</style>',EXTRA+'</style>')
S=[];T=8
def K(id,inner,n,bg):
    S.append(f'<div class="s k" id="{id}">{bg}<div class="num">{n:02d} / {T:02d}</div>{inner}<div class="nick">@konoplyanik2.0</div></div>')
G='<div class="glow"></div>'; SL=G+'<div class="slash"></div><div class="slash2"></div>'
def body(t,fs=36,mt=26): return f'<div class="body" style="font-size:{fs}px;margin-top:{mt}px">{t}</div>'
def mid(eh,h,inner,hs=92): return f'<div class="wrap mid" style="padding-right:{0}px">'+(f'<div class="eh">{eh}</div>' if eh else '')+f'<h2 style="font-size:{hs}px">{acc(h)}</h2>{inner}</div>'
# фигурки для слайда 2
def fig(hl):
    c='#B3B3B3';r='#E1141B'
    neck=r if hl else c; sh=r if hl else c
    tilt='rotate(-6 100 120)' if hl else ''
    return f'''<svg width="210" height="330" viewBox="0 0 200 320" fill="none" stroke-width="10" stroke-linecap="round">
<circle cx="100" cy="42" r="30" stroke="{c}"/><line x1="100" y1="74" x2="100" y2="104" stroke="{neck}" stroke-width="14"/>
<g transform="{tilt}"><line x1="40" y1="112" x2="160" y2="112" stroke="{c}"/><circle cx="{40 if hl else 40}" cy="112" r="{16 if hl else 0}" fill="{sh}" stroke="none"/></g>
<line x1="100" y1="112" x2="100" y2="210" stroke="{c}"/><line x1="40" y1="112" x2="26" y2="205" stroke="{c}"/><line x1="160" y1="112" x2="174" y2="205" stroke="{c}"/>
<line x1="100" y1="210" x2="68" y2="310" stroke="{c}"/><line x1="100" y1="210" x2="132" y2="310" stroke="{c}"/></svg>'''
# 1 обложка: фото 10, лицо крупно
K('k1','<div class="ph" style="background-image:url(10.jpg);background-size:300% auto;background-position:-1050px -60px"></div><div class="gb"></div><div class="wrap" style="bottom:150px"><div class="tag">▸ ОНЛАЙН-ВЕДЕННЯ</div><h1 style="font-size:104px;line-height:1.02">4 ЕТАПИ ВЕДЕННЯ. ПЕРШИЙ — ДО ТВОГО ПЕРШОГО <span class="r">ПІДХОДУ</span></h1><div class="cap" style="font-size:27px;color:#fff">тестування → тренування → харчування → зворотний зв\'язок</div></div><div class="pill">ГОРТАЙ →</div>',1,'')
# 2
K('k2',mid('','ДВІ ЖІНКИ, ОДНА *ПРОГРАМА*','<div style="display:flex;gap:40px;margin-top:34px;align-items:flex-end">'+fig(False)+fig(True)+'<div class="cap" style="margin:0 0 10px;font-size:26px;line-height:1.4">та сама програма,<br>інша шия<br>й інше плече</div></div>'+body('Ви з колегою взяли один марафон: 20 хвилин зранку, однакові вправи. У неї все йде, а тобі після планки тягне шию, і на п\'ятий день ти «пропускаєш». Ти не лінивіша. Програма не знала, що монітор у тебе стоїть збоку, а сумку носиш на правому плечі.',36,34)),2,G)
# 3
K('k3',mid('ЕТАП 1','*ТЕСТУВАННЯ*','<div class="chipsx"><span>мобільність</span><span>перекоси</span><span>затиснуті м\'язи</span></div>'+body('Спершу я дивлюся, як ти рухаєшся. Чи піднімаються прямі руки вгору без прогину в попереку. Чи однаково згинається стегно праворуч і ліворуч. Які м\'язи затиснуті після сидячого дня. Та сама сумка на правому плечі тут проявиться: праве плече нижче й гірше йде вгору. <b>Тест потрібен, щоб перше тренування стартувало з того, що твоє тіло вже вміє.</b>',35,34),110),3,G)
# 4
def tr(a,b): return f'<div class="row"><div><small>ТЕСТ ПОКАЗАВ</small>{a}</div><div class="ar">→</div><div><small>У ПРОГРАМІ</small>{b}</div></div>'
K('k4',mid('ЕТАП 2','ТРЕНУВАННЯ ПІД *ТЕСТ*',body('Програму складаю за результатами тесту. Руки не йдуть угору без прогину: жим гантелей над головою почекає, спершу повертаємо плечам амплітуду. Праве стегно рухається гірше за ліве: додаються вправи на одну ногу, щоб сильніша сторона не тягнула все за двох. Те, що відклали, не зникає. Вправа повертається в план, коли тіло до неї готове.',35,30)+'<div style="margin-top:26px">'+tr('руки вгору з прогином','спершу амплітуда плечей, жим потім')+tr('праве стегно гірше за ліве','вправи на одну ногу')+'</div>'),4,G)
# 5
K('k5',mid('ЕТАП 3','ХАРЧУВАННЯ БЕЗ *ГОЛОДУ*','<div class="clock" style="margin-top:24px">15:40</div>'+body('15:40, офіс. На обід був салат «щоб схуднути», а тепер у тебе в руці друга цукерка зі столу колеги. Увечері — бутерброди стоячи біля відчиненого холодильника. Голод на дієті тримається тиждень-два, потім тіло своє забирає, і з відсотками. Тому харчування у веденні будується без голоду й без дієт: хліб, картопля і шоколад лишаються. <b>Спершу добиваємося, щоб від обіду до вечері ти не думала про їжу.</b>',33,20)),5,G)
# 6
K('k6',mid('ЕТАП 4','ЗВОРОТНИЙ *ЗВ\'ЯЗОК*',body('Середа. Після понеділкових випадів неприємно тягне коліно, а в п\'ятницю відрядження, і залу не буде. Сама з програмою ти або терпиш, або кидаєш на тиждень. У веденні ти пишеш мені, і план змінюється: замість випадів сідничний місток, на п\'ятницю 20 хвилин у номері без інвентарю.',35,30)+'<div style="margin-top:24px">'+tr('<small style="color:#E1141B">БУЛО</small>випади, зал у п\'ятницю','<small style="color:#E1141B">СТАЛО</small>сідничний місток, 20 хв у номері').replace('<small>ТЕСТ ПОКАЗАВ</small>','').replace('<small>У ПРОГРАМІ</small>','')+'</div>'+body('<b>Одна незручна п\'ятниця більше не означає почати все спочатку.</b>',35,26)),6,G)
# 7
K('k7',mid('','ЧОГО ВЕДЕННЯ НЕ *ЗАМІНЮЄ*','<div class="ln" style="margin-top:40px"><div><b>Лікаря.</b> Гострий біль, біль уночі, оніміння в нозі — спершу до лікаря, потім тренування.</div><div><b>Лікування й діагностику:</b> тест підбирає вправи і хвороб не шукає.</div><div><b>Обіцянку «мінус 7 кг за місяць».</b> На вагу впливає і те, як ти спиш та скільки нервуєш на роботі, тому дат я не ставлю.</div></div>',96),7,G)
# 8 призыв, фото 28 справа
K('k8','<div class="ph" style="background-image:url(28.jpg);background-size:1820px auto;background-position:-600px -300px;left:380px"></div><div style="position:absolute;inset:0;background:linear-gradient(90deg,#0A0A0A 40%,rgba(10,10,10,.75) 55%,rgba(10,10,10,0) 75%)"></div><div style="position:absolute;inset:0;background:linear-gradient(0deg,#0A0A0A 36%,rgba(10,10,10,.6) 46%,rgba(10,10,10,0) 60%)"></div><div class="wrap" style="top:170px;right:400px"><h2 style="font-size:104px">НАПИШИ «<span class="r">СТАРТ</span>» У DIRECT</h2></div><div class="wrap" style="bottom:140px">'+body('Онлайн-ведення — це тренування й харчування, зібрані під твоє тіло після тесту, і людина, якій можна написати, коли щось пішло не так.',36,0)+body('Вартість залежить від твоєї цілі та складності роботи — розповім у Direct.',32,24).replace('class="body"','class="body muted"')+body('Якщо відгукується, напиши слово «<b class="r">СТАРТ</b>», і я розповім детальніше.',36,24)+'</div>',8,'')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[f'k{i}',False] for i in range(1,9)],open(D+'/ids.json','w'))
