# Сторис mpk-invest 17.12 «Бетон у мороз»: прозрачные слои текста (Playwright) + фон (ffmpeg, compose.py)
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
.ico .c svg{width:52px;height:52px;stroke:#FFFFFF;fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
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
# ---------- 17.12 Бетон у мороз
MIX='<svg viewBox="0 0 52 52"><g transform="rotate(-25 26 20)"><path d="M12 12h22l6 8-6 8H12z"/><ellipse cx="12" cy="20" rx="3" ry="8"/></g><path d="M24 30l-6 14M28 30l8 14M14 44h26"/><circle cx="40" cy="44" r="3"/></svg>'
SNOW='<svg viewBox="0 0 52 52"><path d="M26 4v44M7 15l38 22M7 37l38-22"/><path d="M20 8l6 6 6-6M20 44l6-6 6 6"/></svg>'
ICE='<svg viewBox="0 0 52 52"><path d="M8 34 16 14l20-4 10 18-10 14H18z"/><path d="M24 18l6-2M22 23l3-1"/></svg>'
SHV='<svg viewBox="0 0 52 52"><path d="M26 4v26"/><path d="M18 30h16l-2 12a6 6 0 0 1-12 0z"/><path d="M21 4h10"/></svg>'
def ico(svg,txt): return f'<div class="ico"><div class="c">{svg}</div><div style="border-left:3px solid #2E2E2E;padding-left:26px" class="body">{txt}</div></div>'
add('17-12_1','<div style="position:absolute;left:0;right:0;top:0;height:620px;background:linear-gradient(180deg,rgba(28,28,28,.95),rgba(28,28,28,.85) 50%,rgba(28,28,28,0))"></div>'+EDGE(800)+'<img class="logo" src="logo.png" style="top:280px"><div class="tag" style="top:318px">ЗИМА</div>'+B(300,lab('БЕТОН У МОРОЗ · 1/5')+'<div class="h" style="font-size:100px;margin-top:24px">ГОЛОВНА ПОМИЛКА ЗИМОВОГО ЗАМІСУ: ЩЕБІНЬ <span class="o">РАЗОМ ЗІ СНІГОМ</span></div><div class="body" style="margin-top:30px;font-size:40px">Чи можна місити бетон, коли купа щебеню під снігом? Розбираємо на прикладі фундаменту під гараж.</div>'))
add('17-12_2',T(250,f'<div class="ico" style="margin-top:0"><div class="c">{MIX}</div></div><div style="margin-top:30px">'+lab('БЕТОН У МОРОЗ · 2/5')+'</div><div class="h" style="font-size:100px;margin-top:22px">СНІГ У ЩЕБЕНІ РОЗТАНЕ В БАРАБАНІ. <span class="o">ЦЕ ПРОБЛЕМА?</span></div><div class="body" style="margin-top:30px;font-size:36px">Фундамент під гараж, грудень. Щебінь 5–20 завезли ще до морозів, купа стоїть на ділянці просто неба. Зранку на ній сніг, частина каміння змерзлася. Робітник набирає лопатою як є: у бетонозмішувачі, мовляв, усе розмішається.</div>')+B(290,'<div class="body" style="color:#A6A6A6;font-size:34px">Відповідь — на наступній сторис.</div>'))
add('17-12_3',EDGE(768)+'<div class="tag">ЛІТНІЙ КАДР</div>'+T(800,lab('БЕТОН У МОРОЗ · 3/5')+'<div class="h" style="font-size:92px;margin-top:20px">ТАК. СНІГ — ЦЕ ВОДА <span class="o">ПОЗА РЕЦЕПТОМ</span></div><div class="body" style="margin-top:24px;font-size:33px;line-height:1.4">Рецепт бетону задає, скільки води йде на цемент. Сніг і лід зі щебеню тануть уже в барабані, і води стає більше, ніж у рецепті: цементу поклали стільки ж, а бетон виходить слабшим. Змерзла грудка, яку не розбили, тане вже в залитому фундаменті гаража й лишає в ньому порожнину. На кадрі — сухий гранітний щебінь: кожне зерно окремо, нічого білого між камінням. Таким він має йти в заміс.</div>'))
add('17-12_4',T(260,lab('БЕТОН У МОРОЗ · 4/5')+'<div class="h" style="font-size:108px;margin-top:24px">ДО ПЕРШОЇ ЛОПАТИ: <span class="o">3&nbsp;ПЕРЕВІРКИ</span> ЩЕБЕНЮ</div><div style="margin-top:20px"></div>'
 +ico(SNOW,'<b style="color:#fff">1. Сніг.</b> Білі прошарки між камінням&nbsp;— лопата вбік.')
 +ico(ICE,'<b style="color:#fff">2. Лід.</b> Камінь блищить, ніби скляний,&nbsp;— це крижана плівка, теж убік. Сухий граніт матовий.')
 +ico(SHV,'<b style="color:#fff">3. Грудки.</b> Стукніть лопатою: грудка, що не розсипалася,&nbsp;— убік.')
 +'<div class="body" style="margin-top:44px;font-size:36px">На гаражі купу зранку оглядає прораб, а кожну лопату — той, хто стоїть біля бетонозмішувача. <b style="color:#fff">Усе відкладене в цей заміс не йде.</b></div>'))
add('17-12_5','<img class="logo" src="logo.png" style="top:280px">'+T(510,lab('БЕТОН У МОРОЗ · 5/5')+'<div class="h" style="font-size:118px;margin-top:26px"><span class="o">ПЕРЕШЛІТЬ</span> ТОМУ, ХТО МІСИТЬ БЕТОН НА ВАШОМУ ОБ\'ЄКТІ</div><div class="body" style="margin-top:30px;font-size:40px">Прорабу, бригадиру або сусіду, який цієї зими заливає фундамент сам.</div>')+say('Сніг хай лишається на купі.<br>У барабан — тільки я.','left:80px;bottom:330px;width:540px;font-weight:500;border-left-color:#5A5A5A')+SH(340,'right:40px;bottom:250px'))
open(D+'/s.html','w',encoding='utf-8').write(CSS+''.join(h for _,h in L)+'</body></html>')
json.dump([i for i,_ in L],open(D+'/ids.json','w'))
print(len(L))
