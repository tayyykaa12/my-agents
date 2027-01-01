# Сторис S14 1.01: новорічний фон, как в сторис 31.12
import json,os
D=os.path.dirname(os.path.abspath(__file__))
HEAD='''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@500;700&family=Marck+Script&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px}
.v{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0A0A0A;color:#fff;font-family:Montserrat}
.v canvas{position:absolute;inset:0}.z{position:absolute;z-index:2;left:72px;right:72px}
.lab{font:700 28px Montserrat;letter-spacing:.25em;color:#B3B3B3}
.h{font:700 104px/1.04 Oswald;margin-top:22px}.r{color:#E1141B}
.t{font:500 40px/1.45 Montserrat}.t p+p{margin-top:24px}
.sig{font:64px 'Marck Script';position:absolute;left:72px;top:1720px;z-index:2;transform:rotate(-5deg)}
.box{position:absolute;z-index:3;left:160px;right:160px;border:4px dashed #B3B3B3;border-radius:30px;display:flex;align-items:center;justify-content:center;font:700 34px Montserrat;color:#B3B3B3;text-align:center;padding:30px}
</style></head><body>'''
BG='''<script>document.querySelectorAll('canvas').forEach((c,k)=>{const g=c.getContext('2d');let s=11+k;const R=()=>((s=s*16807%2147483647)/2147483647);
for(const [x,y,r,a] of [[1000,200,1000,.9],[80,1850,900,.75]]){const gr=g.createRadialGradient(x,y,0,x,y,r);gr.addColorStop(0,`rgba(92,10,13,${a})`);gr.addColorStop(1,'rgba(92,10,13,0)');g.fillStyle=gr;g.fillRect(0,0,1080,1920)}
for(let i=0;i<34;i++){const x=R()*1080,y=R()<.5?R()*260:1580+R()*340,rad=14+R()*44,red=R()<.45,col=red?'225,20,27':'255,214,170';const b=g.createRadialGradient(x,y,0,x,y,rad);b.addColorStop(0,`rgba(${col},${.22+R()*.22})`);b.addColorStop(1,`rgba(${col},0)`);g.fillStyle=b;g.beginPath();g.arc(x,y,rad,0,7);g.fill()}
function br(x0,y0,a,len){const x1=x0+Math.cos(a)*len,y1=y0+Math.sin(a)*len;g.strokeStyle='rgb(18,44,30)';g.lineWidth=8;g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke();
for(let t=.06;t<1;t+=.045){const px=x0+(x1-x0)*t,py=y0+(y1-y0)*t,l=(1-t)*len*.23+12;for(const sg of[-1,1]){const aa=a+sg*(.75+R()*.2);g.strokeStyle=`rgb(${24+R()*16|0},${66+R()*30|0},${44+R()*18|0})`;g.lineWidth=3;g.beginPath();g.moveTo(px,py);g.lineTo(px+Math.cos(aa)*l,py+Math.sin(aa)*l);g.stroke()}}}
br(1180,-40,2.5,380);br(1160,-60,2.1,300);br(-120,2000,-.75,380);br(-90,1990,-1.1,280);
const Y=x=>120+Math.sin(x/160)*20+(x/1080)*20;g.strokeStyle='rgb(70,70,70)';g.lineWidth=3;g.beginPath();for(let x=-20;x<=1100;x+=8)g.lineTo(x,Y(x));g.stroke();
for(let x=30;x<1080;x+=80){const y=Y(x),col=(x/80|0)%2?'225,20,27':'255,236,210';const b=g.createRadialGradient(x,y+16,0,x,y+16,44);b.addColorStop(0,`rgba(${col},.85)`);b.addColorStop(1,`rgba(${col},0)`);g.fillStyle=b;g.beginPath();g.arc(x,y+16,44,0,7);g.fill();g.fillStyle=`rgb(${col})`;g.beginPath();g.ellipse(x,y+16,8,12,0,0,7);g.fill()}
for(let i=0;i<220;i++){const x=R()*1080,y=R()*1920;if(y>220&&y<1700&&R()<.85)continue;g.fillStyle=`rgba(255,255,255,${.25+R()*.5})`;g.beginPath();g.arc(x,y,1+R()*3,0,7);g.fill()}});</script>'''
def v(i,inner): return f'<div class="v" id="s{i}"><canvas width="1080" height="1920"></canvas>{inner}</div>'
S=[
v(1,'''<div class="z" style="top:260px"><div class="lab">1 СІЧНЯ</div><div class="h" style="font-size:124px">ЩО ЗАЛИШИЛОСЯ<br>НА <span class="r">СТОЛІ</span>?</div></div>
<div class="z t" style="top:780px"><p>Ранок 1&nbsp;січня. Відчиняєте холодильник, а&nbsp;там пів&nbsp;миски олів’є, холодець і&nbsp;шматок торта.</p><p>Позначте, чого у&nbsp;вас найбільше, а&nbsp;на&nbsp;наступній сторіс скажу, як вписати це в&nbsp;звичайний день <span class="r">↓</span></p></div>
<div class="box" style="top:1230px;height:440px">тут стікер «Опитування»<br><br>«Чого у вас найбільше?»<br>Салати / М’ясо, холодець /<br>Торт, цукерки /<br>Нічого не лишилося</div>'''),
v(2,'''<div class="z" style="top:240px"><div class="lab">ЗАЛИШКИ СТОЛУ</div><div class="h">ДОЇДАТИ —<br><span class="r">МОЖНА</span></div></div>
<div class="z t" style="top:580px"><p>✅ Як вписати залишки у&nbsp;звичайний день:</p><p>— <b>салати:</b> незаправлені заправте на&nbsp;обід, одну порцію. Заправлені ще&nbsp;вчора до&nbsp;обіду вже не&nbsp;зберігаються;</p><p>— <b>м’ясо, холодець:</b> якщо одразу прибрали в&nbsp;холодильник, це готовий білок до&nbsp;обіду чи&nbsp;вечері;</p><p>— <b>торт і&nbsp;цукерки:</b> шматок після обіду, коли ви вже ситі, а&nbsp;не&nbsp;ввечері перед телевізором;</p><p>— <b>нічого не&nbsp;лишилося:</b> снідайте як&nbsp;завжди.</p><p style="border:3px solid #A50E14;padding:22px 26px">Усе, що простояло на&nbsp;столі понад 2&nbsp;години, краще викинути.</p></div>'''),
v(3,'''<div class="z" style="top:260px;right:480px"><div class="lab">1–2 СІЧНЯ</div><div class="h">КАРАТИ<br>СЕБЕ<br>НЕ <span class="r">ТРЕБА</span></div></div>
<div style="position:absolute;z-index:2;right:64px;top:270px;background:#fff;padding:16px 16px 74px;transform:rotate(3deg);box-shadow:0 30px 70px rgba(0,0,0,.7)"><img src="40.jpg" style="display:block;width:390px;height:440px;object-fit:cover"><div style="position:absolute;left:0;right:0;bottom:14px;text-align:center;font:42px 'Marck Script';color:#222">так теж можна</div></div>
<div class="z t" style="top:870px"><p>❌ Що 1–2&nbsp;січня тільки заважає:</p><p>— не&nbsp;снідати, щоб «відпрацювати» вчорашнє;<br>— розвантажувальний день на&nbsp;самій воді чи&nbsp;кефірі;<br>— година кардіо через провину.</p><p>Сьогодні звичайні сніданок, обід і&nbsp;вечеря. Є&nbsp;сили — прогуляйтеся 30–40&nbsp;хвилин удень. А&nbsp;якщо вночі була тривога, краще доспати.</p></div><div class="sig">Богдан</div>'''),
v(4,'''<div class="z" style="top:270px"><div class="lab">НОВИЙ ПОСТ</div><div class="h">4 ПРАВИЛА<br>НА <span class="r">1 СІЧНЯ</span></div></div>
<div class="box" style="top:620px;height:700px">тут репост каруселі<br>«Свята не треба відпрацьовувати»</div>
<div class="z t" style="top:1390px"><p>І&nbsp;чому ваги зранку показують плюс, хоча це не&nbsp;жир. Натисніть на&nbsp;пост і&nbsp;погортайте.</p></div><div class="sig">Богдан</div>''')]
open(D+'/p.html','w',encoding='utf-8').write(HEAD+''.join(S)+BG+'</body></html>')
json.dump([['s1',True],['s2',False],['s3',False],['s4',True]],open(D+'/ids.json','w'))
