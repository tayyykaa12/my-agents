import os,json
D=os.path.dirname(os.path.abspath(__file__))
CSS='''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#333}
.s{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0A0A0A;color:#fff;font-family:Montserrat;margin:10px}
.glow{position:absolute;inset:0;background:radial-gradient(circle at 100% 0%,#5C0A0Dcc 0,transparent 55%),radial-gradient(circle at 0% 100%,#5C0A0D99 0,transparent 50%)}
.h{font:700 132px/1 Oswald;text-transform:uppercase}.r{color:#E1141B}
.blk{background:#161616;border-left:12px solid #E1141B;padding:40px 44px;margin-top:36px}
.blk .t{font:700 64px/1 Oswald;text-transform:uppercase;margin-bottom:18px}
.blk .b{font:500 40px/1.42 Montserrat}
.sm{font:500 30px/1.4 Montserrat;color:#B3B3B3}
.nick{position:absolute;left:80px;bottom:120px;font:600 28px Montserrat;color:#B3B3B3}
.w{position:absolute;left:80px;right:80px}
</style></head><body>'''
S=[]
def add(i,inner): S.append(f'<div class="s" id="{i}"><div class="glow"></div>{inner}<div class="nick">@konoplyanik2.0</div></div>')
add('s1','<img src="16.png" style="position:absolute;right:-120px;top:120px;width:900px;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent)"><div class="w" style="top:250px"><div class="h">СПИНА.<br>КОЛІНА.<br><span class="r">ШИЯ.</span></div></div><div class="w sm" style="top:1500px">На кожну відповідь — порада в наступних сторис →</div>')
add('s2','<div class="w" style="top:260px"><div class="blk"><div class="t r">СПИНА</div><div class="b">Не чекай, поки «відпустить». Ходьба 20–30 хв щодня і вправи, які не болять: сідничний місток, «пташка-собака». Детально — у сьогоднішньому Reels.</div></div><div class="blk"><div class="t">ШИЯ</div><div class="b">Підніми екран на рівень очей. Раз на годину — 10 разів «підборіддя назад», по 3 с.</div></div></div>')
add('s3','<div class="w" style="top:220px"><div class="blk"><div class="t r">КОЛІНА</div><div class="b">Присідай до лави: таз назад, коліна дивляться туди ж, куди носки. Глибину додавай, коли немає болю.</div></div><div class="blk"><div class="t">НІЧОГО НЕ БОЛИТЬ</div><div class="b">Найкращий момент поставити техніку. Почни з 3 тестів мобільності з Reels від 1 грудня.</div></div><div class="sm" style="margin-top:36px">Гострий біль, оніміння чи біль після травми — спершу до лікаря.</div><div class="h" style="font-size:64px;margin-top:60px">ЩЕ НЕ ОБРАЛА? <span class="r">ПРОГОЛОСУЙ</span> НА ПЕРШІЙ СТОРИС</div></div>')
open(D+'/s.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
