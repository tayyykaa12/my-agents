# Сторис S13 30.12: тексты из scenarii/2026-12-30-reels-R18-storis-S13.md (v1.1)
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
CSS=open(D+'/base.css.txt').read().replace('display=block','display=block&family=Marck+Script').replace('</style>','''
.big{font:700 84px/1.06 Oswald;text-transform:uppercase}
.tx{font:500 37px/1.45 Montserrat}.tx p{margin-top:24px}.tx p:first-child{margin-top:0}
.sub{font:700 28px Montserrat;color:#B3B3B3;letter-spacing:3px;margin-top:26px}
.sig{position:absolute;right:90px;font:400 64px 'Marck Script';transform:rotate(-6deg);z-index:5}
.cta{font:700 38px/1.4 Montserrat}.cta b{font:700 54px Oswald;color:#E1141B}
</style>''')
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;)([А-Яа-яІіЇїЄєҐґ'\"]{1,2}) ",r'\1\2&nbsp;',s)
    s=s.replace('−30%','<span style="white-space:nowrap">−30%</span>')
    return re.sub(r' (\S+)$',r'&nbsp;\1',s).replace(' —','&nbsp;—')
S=[]
def P(id,inner,bg=''): S.append(f'<div class="s st" id="{id}">{bg}{inner}<div class="nick" style="top:1672px;bottom:auto">@konoplyanik2.0</div></div>')
hz=lambda pos:f'<div style="position:absolute;inset:0;background:radial-gradient(circle at {pos},rgba(92,10,13,.9) 0,transparent 58%)"></div>'
# 1
t1=['«ФОРМА» в Direct — це питання, а не запис і не оплата.','📍 Крок 1. Я відповідаю на твої питання. І сам розпитую про тебе: яка ціль, з чим доводиться боротися, чи щось болить. Без цього я не зрозумію, яка робота тобі потрібна.']
ph='<div style="position:absolute;left:560px;top:400px;width:520px;height:560px;background:radial-gradient(circle,rgba(225,20,27,.45) 0,transparent 65%)"></div><img src="c05.png" style="position:absolute;left:600px;top:260px;width:450px;filter:brightness(.78) contrast(1.18) saturate(.8) sepia(.12);-webkit-mask-image:linear-gradient(180deg,#000 62%,transparent 96%)">'
body1=f'''{hz("100% 0%")}{ph}<div class="wrap" style="top:250px;right:470px"><div class="big" style="font-size:74px">БОЇШСЯ, ЩО ПІСЛЯ «ФОРМА» ПОЧНУТЬ <span class="r">ТИСНУТИ</span>?</div><div class="sub">3 КРОКИ, ЯКІ БУДУТЬ НАСПРАВДІ <span class="r">▾</span></div></div>
<div class="wrap" style="top:930px"><div class="tx">{''.join(f"<p>{NB(x)}</p>" for x in t1)}</div></div>'''
P('s1',body1+'<div class="box" style="top:1420px;height:210px">місце під стикер «Слайдер-реакція»<br>«Наскільки ніяково писати тренеру першою?» 🙈</div>')
def tag(svg): return f'<svg width="300" height="300" viewBox="0 0 200 200" style="position:absolute;left:390px;top:250px">{svg}</svg>'
price='<path d="M20 64 L120 64 L186 110 L120 156 L20 156 Z" fill="#161616" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><circle cx="42" cy="110" r="9" fill="none" stroke="#fff" stroke-width="5"/><path d="M36 102 Q10 70 30 30" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><text x="112" y="122" fill="#E1141B" font-family="Oswald" font-weight="700" font-size="32" text-anchor="middle">−30%</text>'
t2=['📍 Ціна ведення залежить від твоєї цілі й складності роботи. Тому я не пишу одну цифру для всіх у сторіс, а називаю твою в переписці, коли вже розумію, що саме тобі потрібно.','Зараз на онлайн-ведення діє −30%. Кількість місць обмежена.']
P('s2',f'{hz("0% 100%")}{tag(price)}<div class="wrap" style="top:600px"><div class="big">КРОК 2. ВАРТІСТЬ —<br>ПІД ТВОЮ <span class="r">ЦІЛЬ</span></div></div><div class="wrap" style="top:860px"><div class="tx">{"".join(f"<p>{NB(x)}</p>" for x in t2)}</div></div>')
test='<path d="M30 30 V180" stroke="#6E6E6E" stroke-width="6"/><circle cx="80" cy="52" r="14" fill="none" stroke="#fff" stroke-width="6"/><path d="M76 68 L70 112 L112 116 L114 172 M72 80 L110 90 M70 112 L44 150 L46 172" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M112 116 H180 M70 112 H180" stroke="#E1141B" stroke-width="4" stroke-dasharray="8 8"/>'
t3=["📍 Якщо вирішиш почати, спершу тестування: мобільність, перекоси, затиснуті м'язи. Під нього я будую тренування і харчування.","❌ Тестування — не медична діагностика: воно показує, з яких вправ починати саме тобі.","❌ Таймера «знижка згорить за годину» не буде."]
P('s3',f'{hz("100% 100%")}{tag(test)}<div class="wrap" style="top:580px"><div class="big">КРОК 3. СТАРТ<br>З <span class="r">ТЕСТУВАННЯ</span></div></div><div class="wrap" style="top:840px"><div class="tx">{"".join(f"<p>{NB(x)}</p>" for x in t3)}</div><div class="cta" style="margin-top:44px">Якщо відгукується, напиши в Direct слово «<b>ФОРМА</b>», і я розповім детальніше.</div></div><div class="sig" style="top:1560px">— Богдан</div>')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([['s1',True],['s2',False],['s3',False]],open(D+'/ids.json','w'));print(len(S))
