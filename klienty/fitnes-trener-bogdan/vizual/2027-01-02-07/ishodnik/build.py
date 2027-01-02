# Контент 2–7.01: Reels, каруселі, сторіс. Запуск: python3 build.py (з будь-якої папки)
import os,re,json,glob,subprocess,html
from PIL import Image,ImageOps
D=os.path.dirname(os.path.abspath(__file__)); C=os.path.abspath(D+'/../../..'); OUT=os.path.abspath(D+'/..')+'/out'; T=D+'/tmp'
os.makedirs(OUT,exist_ok=True); os.makedirs(T,exist_ok=True)
def photo(n):
    o=f'{T}/f{n}.jpg'
    if not os.path.exists(o): ImageOps.exif_transpose(Image.open(glob.glob(f'{C}/foto/{n}-*.jpg')[0])).convert('RGB').save(o,quality=93)
    return o
def video(n): return glob.glob(f'{C}/foto/video/{n}-*')[0]
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;|>)([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s)
    s=re.sub(r'(\d) (?=[А-Яа-яІіЇїЄєҐґ%])',r'\1&nbsp;',s)
    return s.replace(' —','&nbsp;—').replace('+2 ','+2&nbsp;')
def R(s): return re.sub(r'\*\*(.+?)\*\*',r'<span class="r">\1</span>',NB(s))
CSS='''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@500;700;800&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;background:transparent;font-family:Montserrat;color:#fff}
.p{position:relative;width:1080px;overflow:hidden}.st,.ov{height:1920px}.k{height:1350px;background:#0A0A0A}.st{background:#0A0A0A}
.r{color:#E1141B}.h{font:700 92px/1.1 Oswald;text-transform:uppercase}.a{position:absolute;left:72px;right:72px;z-index:2}
.lab{font:700 28px Montserrat;letter-spacing:.2em;color:#B3B3B3;text-transform:uppercase;margin-bottom:24px}
.tx p{margin-top:24px}.tx{font:500 40px/1.45 Montserrat}
.glow{position:absolute;inset:0;background:radial-gradient(circle at 100% 0,rgba(92,10,13,.85),transparent 55%),radial-gradient(circle at 0 100%,rgba(92,10,13,.65),transparent 50%)}
.img{position:absolute;inset:0;background-size:cover}.sh{position:absolute;left:0;right:0}
.nick{position:absolute;left:72px;bottom:56px;font:500 26px Montserrat;color:#B3B3B3;z-index:3}
.ov .h{font-size:84px;line-height:1.14;text-shadow:0 4px 24px rgba(0,0,0,.9),0 0 4px #000}
.ov .r{background:#0A0A0A;padding:0 14px;color:#FF2229;text-shadow:none}
</style></head><body>'''
def render(pages,transparent=False):
    'pages: list of (id, class, inner, outpath)'
    open(T+'/p.html','w').write(CSS+''.join(f'<div class="p {c}" id="{i}">{x}</div>' for i,c,x,o in pages)+'</body></html>')
    json.dump([[i,o] for i,c,x,o in pages],open(T+'/ids.json','w'))
    open(T+'/r.js','w').write('''const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/p.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
for(const [i,o] of JSON.parse(fs.readFileSync(__dirname+'/ids.json')))await p.locator('#'+i).screenshot({path:o,omitBackground:'''+('true' if transparent else 'false')+'''});await b.close()})()''')
    subprocess.run(['node',T+'/r.js'],check=True)
# ---------- REELS ----------
def ov(text,pos):
    if pos=='top': return f'<div class="sh" style="top:0;height:900px;background:linear-gradient(180deg,rgba(0,0,0,.75),rgba(0,0,0,.4) 60%,transparent)"></div><div class="a h" style="top:230px;right:110px">{R(text)}</div>'
    return f'<div class="sh" style="bottom:0;height:1050px;background:linear-gradient(0deg,rgba(0,0,0,.85),rgba(0,0,0,.55) 55%,transparent)"></div><div class="a h" style="bottom:400px;right:150px">{R(text)}</div>'
# (джерело, тривалість, швидкість/None, зум, центр кропу x, y, текст, позиція)
V=lambda n:('v',n); F=lambda n:('f',n)
REELS={
'reel-02-01':{'segs':[
 (F(39),2.5,None,1.0,.5,.3,'3 «КОРИСНІ» ПЕРЕКУСИ ПО 220–270 **ККАЛ**','bot'),
 (F('07'),3.0,None,1.0,.5,.3,'ГРАНОЛА, 60 Г — ≈**270** ККАЛ. ТАРІЛКА ВІВСЯНКИ НА ВОДІ — ≈150','bot'),
 (F('07'),3.0,None,1.25,.5,.2,'ЦІЛЕ АВОКАДО — ≈**240** ККАЛ. ПОЛОВИНИ ДОСИТЬ','bot'),
 (F('09'),3.0,None,1.0,.5,.3,'СІК, 0,5 Л — ≈**220** ККАЛ. ЯБЛУКО Й ВОДА СИТНІШІ','bot'),
 (F('09'),2.5,None,1.2,.5,.2,'ЗБЕРЕЖІТЬ ПЕРЕД НАСТУПНИМ **ПОХОДОМ** У МАГАЗИН','bot')],
 'cover':(F(39),0,'КОРИСНЕ, А КАЛОРІЙ **БАГАТО**','bot')},
'reel-04-01':{'segs':[
 (V(29),3.0,1,1.0,.5,.5,'ДЕНЬ НА КЕФІРІ. 11:00, А ВИ ВЖЕ ДИВИТЕСЯ НА **ГОДИННИК**','bot'),
 (V(29),2.5,1,1.0,.5,.5,'1,5 Л КЕФІРУ — ЦЕ 600–800 ККАЛ НА **ВЕСЬ ДЕНЬ**','bot'),
 (V(29),2.5,1,1.15,.5,.35,'ЗРАНКУ НА ВАГАХ МІНУС. ЦЕ ПЕРЕВАЖНО **ВОДА**','bot'),
 (F(26),2.5,None,1.0,.5,.5,'ЗВИЧАЙНИЙ ОБІД — І ВОНА **ПОВЕРТАЄТЬСЯ**','bot'),
 (F(26),3.0,None,1.15,.5,.35,'КЕФІР ЗАЛИШТЕ НА **ПЕРЕКУС**, А НЕ ЗАМІСТЬ ОБІДУ','bot'),
 (F(26),2.5,None,1.25,.5,.3,'ПЕРЕШЛІТЬ ТОМУ, ХТО ПЛАНУЄ ДЕНЬ **НА КЕФІРІ**','bot')],
 'cover':(V(29),0.1,'КЕФІРНИЙ ДЕНЬ: ЩО НАСПРАВДІ **ПОКАЖУТЬ** ВАГИ','bot')},
'reel-05-01':{'segs':[
 (F(11),2.5,None,1.0,.5,.5,'СВИНИНА — **НОРМАЛЬНА** ЇЖА ДЛЯ СХУДНЕННЯ','top'),
 (F(11),2.5,None,1.3,.5,.35,"М'ЯСО — **ЧВЕРТЬ** ТАРІЛКИ, ЯК ВАША ДОЛОНЯ",'top'),
 (F(11),2.5,None,1.4,.35,.65,'ЖИР ЛИШАЄМО НА СКОВОРОДІ: У ЛОЖЦІ БЛИЗЬКО **120** ККАЛ','top'),
 (F(11),2.5,None,1.05,.5,.5,'ЩЕ ЧВЕРТЬ — ГРЕЧКА ЧИ КАРТОПЛЯ. **ПОЛОВИНА** — ОВОЧІ','top'),
 (V(35),3.0,1,1.0,.5,.5,'ПІСЛЯ ЇЖІ — 10 ХВИЛИН ПІШКИ. ЛУНА **ЗА**','top'),
 (V(35),3.0,1,1.0,.5,.5,'ЗБЕРЕЖІТЬ І СКЛАДІТЬ ТАК СЬОГОДНІШНЮ **ВЕЧЕРЮ**','top')],
 'cover':(F(11),0,'СВИНИНА Є. ЩО **ПОРЯД**?','top')},
'reel-07-01':{'segs':[
 (V(30),3.0,.9,1.0,.5,.5,'«З ПОНЕДІЛКА ПОЧНУ». А СЬОГОДНІ **ЧЕТВЕР**','top'),
 (V(30),2.5,.9,1.0,.5,.5,'ПОПЕРЕДУ ЩЕ ЧОТИРИ ВЕЧЕРІ **«НАОСТАНОК»**','top'),
 (V(30),2.5,.9,1.0,.5,.5,'МОЖНА РОЗВЕРНУТИСЯ **СЬОГОДНІ**','top'),
 (F(24),4.0,None,1.0,.5,.5,'ОНЛАЙН-ВЕДЕННЯ: ТЕСТ МОБІЛЬНОСТІ, ТРЕНУВАННЯ, РАЦІОН, **ПРАВКИ** ПЛАНУ','bot'),
 (F(24),4.0,None,1.12,.5,.4,'НАПИШІТЬ У DIRECT СЛОВО **«ФОРМА»**','bot')],
 'cover':(V(30),6.9,'«З ПОНЕДІЛКА ПОЧНУ». СЬОГОДНІ **ЧЕТВЕР**','top')},
}
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def reels(only=None):
    for name,r in REELS.items():
        if only and name!=only: continue
        render([(f'o{i}','ov',ov(s[6],s[7]),f'{T}/o{i}.png') for i,s in enumerate(r['segs'])],True)
        parts=[];pos={}
        for i,((kind,n),dur,sp,z,cx,cy,_,_) in enumerate(r['segs']):
            W=int(1080*z)//2*2;H=int(1920*z)//2*2
            crop=f'scale={W}:{H}:force_original_aspect_ratio=increase,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy}'
            if kind=='v':
                st=pos.get(n,0);pos[n]=st+dur*sp
                inp=['-ss',str(st),'-i',video(n)]
                base=f'[0:v]setpts=(PTS-STARTPTS)/{sp},{crop},fps=30,tpad=stop_mode=clone:stop_duration=3,setsar=1[b]'
            else:
                fr=int(dur*30)
                inp=['-i',photo(n)]
                base=(f'[0:v]{crop},scale=2160:3840,zoompan=z=\'1+0.06*on/{fr}\':x=\'iw/2-iw/zoom/2\':y=\'ih/2-ih/zoom/2\':d={fr}:s=1080x1920:fps=30,setsar=1[b]')
            p=f'{T}/seg{i}.mp4'
            ff(*inp,'-i',f'{T}/o{i}.png','-filter_complex',base+';[b][1:v]overlay=0:0,format=yuv420p[v]','-map','[v]','-an','-t',str(dur),'-c:v','libx264','-crf','23','-preset','medium',p)
            parts.append(p)
        open(T+'/l.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
        ff('-f','concat','-safe','0','-i',T+'/l.txt','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','copy','-c:a','aac','-movflags','+faststart',f'{OUT}/{name}.mp4')
        (kind,n),t,text,p=r['cover']
        if kind=='v': ff('-ss',str(t),'-i',video(n),'-frames:v','1','-vf','scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920',T+'/cv.jpg')
        else: ImageOps.fit(Image.open(photo(n)),(1080,1920)).save(T+'/cv.jpg',quality=93)
        render([('c','ov',f'<div class="img" style="background-image:url(cv.jpg)"></div>'+ov(text,p),f'{OUT}/{name}-oblozhka.png')])
# ---------- КАРУСЕЛІ ----------
def carousel(md,name,photo_n,bgpos):
    s=open(f'{C}/teksty/{md}',encoding='utf-8').read(); pages=[]
    blocks=re.findall(r'### Слайд (\d+)\n(.*?)(?=\n### |\n## )',s,re.S)
    for n,b in blocks:
        n=int(n); g=dict(re.findall(r'- \*\*(\S+?):\*\* (.*)',b))
        h=g['Заголовок'];a=g['Акцент'];assert a in h,(h,a)
        h=NB(h.replace(a,f'**{a}**'));h=re.sub(r'\*\*(.+?)\*\*',r'<span class="r">\1</span>',h)
        photo(photo_n)
        if n==1:
            x=f'''<div class="img" style="background-image:url(f{photo_n}.jpg);background-position:{bgpos};bottom:auto;height:900px"></div>
<div class="sh" style="top:0;height:1350px;background:linear-gradient(180deg,transparent 40%,rgba(10,10,10,.92) 58%,#0A0A0A 66%)"></div>
<div class="a" style="bottom:130px"><div class="lab">{g['Надзаголовок']}</div><div class="h" style="font-size:92px">{h}</div><div style="font:600 32px/1.4 Montserrat;color:#B3B3B3;margin-top:26px;margin-right:200px">{NB(g['Текст'])}</div></div>
<div style="position:absolute;right:72px;bottom:52px;border:2px solid #fff;border-radius:40px;padding:12px 26px;font:700 24px Montserrat;z-index:3">ГОРТАЙТЕ →</div>'''
        else:
            if n==7:
                items=g['Текст'].split(' / ')
                body=''.join(f'<p style="border-left:6px solid #E1141B;padding-left:24px">{NB(t)}</p>' for t in items[:-1])+f'<p style="font-weight:700;margin-top:44px">{NB(items[-1])}</p>'
            else:
                t=NB(g['Текст']).replace('Заміна','<b>Заміна').replace('<b>Заміна:','<b>Заміна:</b>').replace('Заміна без плити:','Заміна без плити:</b>')
                body=f'<p>{t}</p>'
            x=f'''<div class="glow"></div><div style="position:absolute;left:72px;right:72px;top:44px;height:6px;background:#2E2E2E"><div style="height:100%;width:{n/7*100:.0f}%;background:#E1141B"></div></div>
<div class="a" style="top:170px"><div class="lab">{n} / 7 · {g['Надзаголовок']}</div><div class="h" style="font-size:80px">{h}</div><div class="tx" style="margin-top:20px">{body}</div></div>'''
        pages.append((f'k{n}','k',x+'<div class="nick">@konoplyanik2.0</div>',f'{OUT}/{name}-{n}.png'))
    assert len(pages)==7; render(pages)
# ---------- СТОРІС ----------
def story1(n,title,text,bgpos='50% 0',dim=1):
    photo(n)
    return (f'<div class="img" style="background-image:url(f{n}.jpg);background-position:{bgpos};bottom:auto;height:1200px;filter:brightness({dim})"></div>'
     '<div class="sh" style="top:0;height:1920px;background:linear-gradient(180deg,transparent 34%,rgba(10,10,10,.92) 52%,#0A0A0A 62%)"></div>'
     f'<div class="a" style="top:880px"><div class="h" style="font-size:88px">{R(title)}</div><div class="tx" style="margin-top:28px">{NB(text)}</div></div><div class="nick">@konoplyanik2.0</div>')
def story(title,body,top=240):
    ps=''
    for t in body:
        box=' style="border:3px solid #A50E14;padding:22px 26px"' if t.startswith('!') else ''
        ps+=f'<p{box}>{NB(t.lstrip("!"))}</p>'
    return f'<div class="glow"></div><div class="a" style="top:{top}px"><div class="h">{R(title)}</div><div class="tx" style="margin-top:30px">{ps}</div></div><div class="nick">@konoplyanik2.0</div>'
S={
's-02-01':[story1(43,'**ВОДА** ЧИ ЖИР?','Перед святами ваги показували одне, сьогодні на 2 кг більше. Їли смачно, лягали пізно. Що додалося?'),
 story('НАЙБІЛЬШЕ — **ВОДИ**',['✅ Підказки, які видно без аналізів:','— плюс з’явився за кілька днів, а не за пару місяців;','— каблучка сидить тісніше, від шкарпеток лишається слід;','— напередодні були соління, ковбаса, торт або пізня вечеря.','!Набряки не минають за тиждень — покажіться лікарю. Набрякла тільки одна нога — зверніться того ж дня.']),
 story('НАСТУПНЕ ЗВАЖУВАННЯ — **9 СІЧНЯ**',['До суботи їжте як у звичайні дні. Потім на ваги зранку, після туалету, до сніданку.','Одна цифра ще нічого не вирішує: її міняють сіль, недоспана ніч, а в жінок і цикл. Тому порівнюйте тиждень із тижнем.','Зробіть скрін, щоб не забути дату.'])],
's-03-01':[story1(33,bgpos='50% 100%',title='ЯКА ПОРАДА ПРО ЇЖУ ВАС **ЗАПЛУТАЛА**?',text='«Не їжте після шостої». «Хліб — зло». «Худнуть тільки на гречці». Одна суперечить іншій, а вечерю готувати сьогодні.'),
 story('ЗАПИТАТИ МОЖНА **ПРОСТО**',['✅ Наприклад:','— чим замінити м’ясо, якщо не хочеться його щодня;','— що робити вдома з однією парою гантелей;','— як їсти, коли немає світла;','— чому після тренування болить не там, де працювали.','!❌ Ліки й діагнози тут не розбираю, з цим до лікаря.']),
 story('ВАШЕ **ПИТАННЯ**',['Одного речення досить. Відповіді будуть у сторіс 6 січня, без імен.'],top=380)],
's-04-01':[story1(34,bgpos='50% 100%',title='ДОБРИЙ СНІДАНОК МОЖЕ БУТИ **НУДНИМ**',text='Перший понеділок року. Без соку із селери й голодування до обіду. Звичайна їжа, яку можна зібрати хвилин за десять.'),
 story('БІЛОК + СИТНЕ + **ОВОЧ АБО ФРУКТ**',['✅ Три варіанти:','— омлет із 2 яєць із сиром, скибка хліба, огірок;','— 150 г кисломолочного сиру зі сметаною, хліб, яблуко;','— якщо немає світла: 200 г грецького йогурту, 3 ложки вівсяних пластівців, банан.','У кожному приблизно 20–28 г білка, тож до обіду не так тягне перекусити.']),
 story('А ЯК **У ВАС** СЬОГОДНІ?',['Якщо за годину після сніданку ви знову голодні, завтра додайте яйце або сир. Кава сама по собі сніданком не рахується.','Посуньте слайдер: наскільки ситним був ваш ранок?'],top=380)],
's-05-01':[story1(42,'ЗА ВІКНОМ ВЕЧІР. **ЩО** НА ВЕЧЕРЮ?','Оберіть найближче. На наступному кадрі скажу, що до цього додати.',dim=.6),
 story('НІЧОГО НЕ ЗАБИРАЄМО. **ДОДАЄМО**',['— <b>м’ясо або риба:</b> миска овочів, хоч би й квашеної капусти;','— <b>макарони, картопля:</b> яйця, шматок курки або риби;','— <b>бутерброди:</b> зверху яйце чи сир, поруч помідор;','— <b>ще не знаєте:</b> яєчня із замороженими овочами, 10 хвилин.','!Немає світла — твердий сир, хліб, огірок і яблуко.']),
 story('**СКІЛЬКИ** ЧОГО КЛАСТИ',['Пропорції без кухонних ваг — у сьогоднішньому Reels. Натисніть і подивіться перед вечерею.'])],
's-06-01':[story1(44,'**3** ПИТАННЯ ПРО ВЕЧІР: ХЛІБ, 20:00 І ГОЛОД ПЕРЕД СНОМ','Відповіді короткі. Але спершу вгадайте.'),
 story('ХЛІБ — **МОЖНА**. О 20:00 — ТЕЖ',['У двох скибках хліба близько 150 ккал, у великому яблуці — близько 100.','А в жмені горіхів — майже 200. Вони корисні, просто під розмову непомітно зникають три жмені.','О 20:00 теж вечеряємо. Якщо ви вдома тільки о сьомій, це звичайна вечеря, а не зрив.']),
 story('А ЯКЩО ГОЛОД О **22:00**?',['Поїсти. Склянка кефіру, варене яйце або кілька ложок сиру з ягодами. Якщо ніч минає в коридорі чи в укритті, перекус опівночі не робить день зіпсованим.','А коли так щовечора, перевірте обід: чи було в ньому щось, крім супу й кави.','Перешліть людині, з якою зазвичай вечеряєте.'])],
's-07-01':[story1(18,'«СПЕРШУ ТРОХИ СХУДНУ, ПОТІМ НАПИШУ **ТРЕНЕРУ**»','Це як прибирати в квартирі перед приходом клінінгу. Мило, але необов’язково.'),
 story('ПОЧИНАЄМО З ТОГО, ЩО Є **ЗАРАЗ**',['✅ В онлайн-ведення входять:','— тест мобільності й перекосів;','— тренування під вашу ціль;','— раціон без голоду;','— зворотний зв’язок і правки плану.','!❌ Не буде кефірних днів і обіцянок «мінус стільки-то до весни». Тест не є діагностикою.']),
 story('ОДНЕ СЛОВО: **«ФОРМА»**',['Надішліть його у відповідь на цю сторіс, воно прийде мені в Direct. Розпитаю про вашу ціль, а тоді розкажу про умови й вартість. Вона індивідуальна.'])],
}
def stories():
    render([(f's{k}{i}'.replace('-',''),'st',x,f'{OUT}/{k}-{i+1}.png') for k,v in S.items() for i,x in enumerate(v)])
import sys
if 'reel1' in sys.argv: reels('reel-02-01'); sys.exit()
if 'stories' in sys.argv: stories(); sys.exit()
reels(); carousel('2027-01-03-karusel-C1-istoriya.md','k-03-01',10,'50% 20%'); carousel('2027-01-06-karusel-C3-vecherya.md','k-06-01',47,'50% 15%'); stories()

