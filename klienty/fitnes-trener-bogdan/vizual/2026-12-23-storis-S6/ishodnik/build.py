# Сторис S6 23.12: тексты из scenarii/2026-12-23-reels-R8-storis-S6.md
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
CSS=open(D+'/base.css.txt').read().replace('display=block','display=block&family=Marck+Script').replace('</style>','''
.big{font:700 88px/1.04 Oswald;text-transform:uppercase}
.tx{font:500 34px/1.45 Montserrat}
.sig{position:absolute;right:90px;bottom:330px;font:400 64px 'Marck Script';transform:rotate(-6deg);z-index:5}
</style>''')
def NB(s):
    for _ in range(3): s=re.sub(r"(^| |&nbsp;)([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s)
    return re.sub(r' (\S+)$',r'&nbsp;\1',s).replace(' —','&nbsp;—')
S=[]
def P(id,inner,bg=''): S.append(f'<div class="s st" id="{id}">{bg}{inner}<div class="nick" style="top:1672px;bottom:auto">@konoplyanik2.0</div></div>')
t1="Сьогодні я розписав, за що ти платиш в онлайн‑веденні і чого там не буде. Але як це виглядає з твоїм графіком, коліном, яке болить, чи залом раз на тиждень, у слайдах не розкажеш. <span style='white-space:nowrap'>Сама карусель&nbsp;— тут.</span>"
ov=f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 0% 0%,rgba(92,10,13,.85) 0,transparent 55%)"></div><div class="wrap" style="top:250px"><div class="big">У 6 СЛАЙДІВ<br>ВЛІЗЛО <span class="r">НЕ ВСЕ</span></div></div><div class="wrap" style="top:1390px"><div class="tx">{NB(t1)}</div></div><div style="position:absolute;left:836px;top:860px;font:700 80px Oswald;color:#E1141B">◀</div>'
P('s1',ov+'<img src="c3k1.png" style="position:absolute;left:220px;top:520px;width:600px;height:750px;box-shadow:0 20px 60px #000">')
P('s1o',ov+'<div style="position:absolute;left:220px;top:520px;width:600px;height:750px;border:4px dashed #5A5A5A;border-radius:12px;display:flex;align-items:center;justify-content:center;font:600 30px Montserrat;color:#999;text-align:center">місце під репост<br>карусели C3</div>')
t2="На найчастіші питання відповім у сторіс 26 грудня. Відповіді покажу без ніків, тож питай як є."
P('s2',f'<div class="wrap" style="top:300px"><div class="big">ПИТАЙ ПРО ВЕДЕННЯ.<br>ВІДПОВІМ У <span class="r">СУБОТУ</span></div></div><div class="box" style="top:700px;height:400px">місце під стикер «Питання»<br>«Що у веденні тобі незрозуміло?»</div><div class="wrap" style="top:1140px"><div class="tx" style="color:#B3B3B3">{NB(t2)}</div></div><div class="sig">— Богдан</div>','<div style="position:absolute;inset:0;background:radial-gradient(circle at 100% 100%,rgba(92,10,13,.85) 0,transparent 55%)"></div>')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([['s1',False],['s1o',False],['s2',True]],open(D+'/ids.json','w'));print(len(S))
