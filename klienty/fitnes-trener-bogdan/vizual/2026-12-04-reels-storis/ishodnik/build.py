# Reels 4.12 Богдан: без озвучки, текст на плашках #161616. Сценарій: scenarii/2026-12-04-reels-storis.md
import os, re, json
D = os.path.dirname(os.path.abspath(__file__))
HEAD = '''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Montserrat:wght@500;600;700&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#000}
#v{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0A0A0A;font-family:Montserrat;color:#fff}
.sc{position:absolute;inset:0;opacity:0;overflow:hidden}
.bg{position:absolute;inset:0;background:radial-gradient(70% 45% at 100% 100%,#5C0A0D 0,transparent 70%),#0A0A0A}
.bgl{position:absolute;inset:0;background:radial-gradient(70% 45% at 0% 0%,#5C0A0D 0,transparent 70%),#0A0A0A}
.glow{position:absolute;border-radius:50%;background:radial-gradient(circle,#E1141B99 0,#E1141B33 40%,transparent 68%)}
.pl{position:absolute;left:60px;right:60px;background:#161616;border:1px solid #2E2E2E;border-radius:6px;padding:40px 44px}
.H{font:700 104px/1.04 Oswald;text-transform:uppercase}
.M{font:700 76px/1.08 Oswald;text-transform:uppercase}
.S{font:600 46px/1.3 Montserrat}
.X{font:500 36px/1.35 Montserrat;color:#B3B3B3}
.r{color:#E1141B}
.w{display:inline-block;opacity:0;filter:blur(12px);transform:scale(.7);margin-right:.22em}
.num{font:700 200px/1 Oswald;color:#E1141B;position:absolute;left:70px;margin-top:90px}
.nick{position:absolute;left:0;right:0;bottom:270px;text-align:center;font:600 30px Montserrat;color:#ffffff99}
.cut{position:absolute}
.ph{position:absolute;inset:0;background-repeat:no-repeat}
.pin{position:absolute;top:290px;left:60px;right:60px;text-align:center;font:600 38px Montserrat;color:#B3B3B3;background:#161616;border:1px solid #2E2E2E;border-radius:6px;padding:18px}
.ic{position:absolute}
</style></head><body><div id="v">'''

def W(txt, cls, at=None, sp=None, style=''):
    out = ''
    for tok in txt.split(' '):
        red = '*' in tok
        out += f'<span class="w{" r" if red else ""}">{tok.replace("*","")}</span>'
    a = f' data-at="{at}"' if at is not None else ''
    s = f' data-sp="{sp}"' if sp is not None else ''
    return f'<div class="{cls} grp"{a}{s} style="{style}">{out}</div>'

def build(name, scenes, durs, nick_first_last=True):
    st = [0]
    for d in durs[:-1]: st.append(round(st[-1] + d, 3))
    end = round(sum(durs), 3)
    body = ''
    for i, (html, fx) in enumerate(scenes):
        a, b = st[i], st[i] + durs[i]
        nick = '<div class="nick">@konoplyanik2.0</div>' if i in (0, len(scenes) - 1) else ''
        body += f'<div class="sc" id="s{i}" data-a="{a}" data-b="{b}" data-fx="{fx}">{html}{nick}</div>'
    js = '''</div><script>
window.END=__END__;const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),eb=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const FX={
 fall:(s,t,d)=>{s.querySelectorAll('.fall').forEach(f=>{const dl=+f.dataset.dl,y0=+f.dataset.y;const p=eb((t-dl)/0.9);f.style.transform=`translateY(${(1-p)*-1400}px) rotate(${(1-p)*f.dataset.r}deg)`;f.style.opacity=t>=dl?1:0;});},
 glass:(s,t,d)=>{const w=s.querySelector('.water');if(w)w.setAttribute('height',String(250*eo((t-0.6)/1.8)));w&&w.setAttribute('y',String(330-250*eo((t-0.6)/1.8)));s.querySelectorAll('.drop').forEach((e,k)=>{e.style.opacity=cl((t-0.4-k*0.12)/0.3)});},
 drops:(s,t,d)=>{s.querySelectorAll('.drop').forEach((e,k)=>{const p=eb((t-0.5-k*0.1)/0.5);e.style.opacity=cl(p);e.style.transform=`scale(${p})`});const c=s.querySelector('.cnt');if(c)c.textContent='ДО '+Math.round(400*eo((t-0.8)/2.0))+' Г';},
 gut:(s,t,d)=>{const b=s.querySelector('.blob');if(b){const p=cl(t/d);b.setAttribute('cx',String(150+p*560));}s.querySelectorAll('.leaf').forEach((e,k)=>{e.style.opacity=cl((t-1.0-k*0.7)/0.25)});},
 days:(s,t,d)=>{s.querySelectorAll('.leaf').forEach((e,k)=>{e.style.opacity=cl((t-0.2-k*0.5)/0.2)});const n=s.querySelector('.needle');if(n)n.style.transform=`rotate(${28-28*eo((t-1.0)/1.2)}deg)`;},
 save:(s,t,d)=>{const c=s.querySelector('.cutR');if(c)c.style.transform=`translateX(${(1-eo(t/0.5))*200}px)`;},
 cover:(s,t,d)=>{const c=s.querySelector('.cutC');if(c)c.style.transform=`translateY(${(1-eo(t/0.6))*120}px) scale(${1+0.03*t/d})`;FX.fall(s,t,d);},
 snow:(s,t,d)=>{const p=s.querySelector('.ph');if(p)p.style.transform=`scale(${1+0.04*t/d})`;s.querySelectorAll('.fl').forEach(f=>{const sp=+f.dataset.sp;let y=(+f.dataset.y+t*sp)%2000-60;f.style.transform=`translate(${Math.sin(t*1.3+ +f.dataset.y)*14}px,${y}px)`;});},
 bubble:(s,t,d)=>{const p=s.querySelector('.ph');if(p)p.style.transform=`rotate(${-2*eo(t/1.2)}deg) scale(1.03)`;const b=s.querySelector('.bub');if(b){const q=eb((t-0.3)/0.5);b.style.transform=`scale(${q})`;b.style.opacity=cl(q*2);}},
 route:(s,t,d)=>{s.querySelectorAll('.paw').forEach((e,k)=>{e.style.opacity=cl((t-0.2-k*0.12)/0.15)});const c=s.querySelector('.cnt');if(c){c.textContent=t<1.6?String(Math.round(1000*eo((t-0.2)/1.4))):(t<2.2?'1000 × 7':'+7000');}
   const l=s.querySelector('.luna');if(l){const q=eb((t-2.2)/0.45);l.style.transform=`translateY(${(1-q)*260}px)`;l.style.opacity=cl(q*3);}const h=s.querySelector('.heart');if(h){const q=eb((t-2.5)/0.4);h.style.transform=`scale(${q})`;h.style.opacity=cl(q*3);}},
 ask:(s,t,d)=>{const p=s.querySelector('.ph');if(p)p.style.transform=`scale(${1+0.02*t/d})`;const b=s.querySelector('.bub');if(b){const q=eb((t-0.5)/0.4);b.style.transform=`scale(${q}) rotate(${-8+8*cl(q)}deg)`;b.style.opacity=cl(q*3);}},
};
function setT(t){document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.a,b=+s.dataset.b,d=b-a,lt=t-a;
 const last=b>=END-0.001;const on=t>=a-0.001&&(t<b||last&&t<=END);const fi=a==0?1:cl((lt+0.001)/0.2),fo=last?1:1-cl((t-(b-0.15))/0.15);s.style.opacity=on?Math.min(fi,fo):0;if(!on)return;
 const gs=[...s.querySelectorAll('.grp')];let base=0.15;
 gs.forEach(g=>{const ws=g.querySelectorAll('.w');const at=g.dataset.at!==undefined?+g.dataset.at:base;const sp=g.dataset.sp!==undefined?+g.dataset.sp:Math.min(1.2,0.12*ws.length+0.2);
  ws.forEach((w,k)=>{const p=eo((lt-at-(ws.length>1?k*sp/ws.length:0))/0.3);w.style.opacity=p;w.style.filter=`blur(${(1-p)*12}px)`;w.style.transform=`scale(${0.7+0.3*p})`;});
  if(g.dataset.at===undefined)base+=sp*0.8;});
 const n=s.querySelector('.num');if(n){const p=eb(lt/0.45);n.style.transform=`translateX(${(1-p)*-300}px)`;n.style.opacity=cl(p*2);}
 const f=FX[s.dataset.fx];if(f)f(s,lt,d);});}
setT(0);</script></body></html>'''
    open(os.path.join(D, name + '.html'), 'w', encoding='utf-8').write(HEAD + body + js.replace('__END__', str(end)))
    print(name, end)

# ---------- графіка ----------
ROLL = '<svg viewBox="0 0 100 100" width="{w}"><circle cx="50" cy="50" r="46" fill="#1d1d1d" stroke="#2E2E2E" stroke-width="3"/><circle cx="50" cy="50" r="33" fill="#f3efe6"/><circle cx="50" cy="50" r="15" fill="#e8743b"/><circle cx="44" cy="46" r="5" fill="#9bc46b"/></svg>'
PIZZA = '<svg viewBox="0 0 100 100" width="{w}"><path d="M50 95 L8 12 Q50 -6 92 12 Z" fill="#f2c14e" stroke="#c98a2b" stroke-width="5" stroke-linejoin="round"/><path d="M14 16 Q50 2 86 16" fill="none" stroke="#c98a2b" stroke-width="9" stroke-linecap="round"/><circle cx="40" cy="34" r="8" fill="#E1141B"/><circle cx="60" cy="52" r="8" fill="#E1141B"/><circle cx="48" cy="70" r="6" fill="#E1141B"/></svg>'
def fall(svg, x, y, dl, r, w):
    return f'<div class="fall ic" data-dl="{dl}" data-y="{y}" data-r="{r}" style="left:{x}px;top:{y}px">{svg.format(w=w)}</div>'

# ---------- REELS 1: +1 кг ----------
cut04 = 'img/04.png'
r1 = []
r1.append(('<div class="bg"></div><div class="glow" style="left:40px;top:220px;width:1000px;height:1000px"></div>'
  f'<img class="cut cutC" src="{cut04}" style="left:-10px;top:180px;width:1120px">'
  + fall(ROLL, 60, 330, 0.0, 200, 150) + fall(PIZZA, 860, 300, 0.15, -160, 170) + fall(ROLL, 880, 760, 0.3, 120, 120) + fall(PIZZA, 40, 820, 0.45, 140, 140)
  + '<div class="pl" style="top:1200px">' + W('*+1 КГ* ПІСЛЯ СУШІ ЧИ ПІЦИ?', 'H', at=0.2, sp=1.0) + W('ЗВІДКИ ВІН І КОЛИ ЗНИКНЕ', 'M', at=2.0, sp=1.0, style='margin-top:22px;color:#fff') + '</div>', 'cover'))
GLASS = '''<svg class="ic" viewBox="0 0 300 360" width="300" style="left:700px;top:560px"><defs><clipPath id="gc"><path d="M40 40 L260 40 L235 340 L65 340 Z"/></clipPath></defs>
<rect class="water" x="0" y="330" width="300" height="0" fill="#3b8fd8" opacity=".85" clip-path="url(#gc)"/><path d="M40 40 L260 40 L235 340 L65 340 Z" fill="none" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>
<line x1="245" y1="90" x2="275" y2="90" stroke="#B3B3B3" stroke-width="5"/><text x="150" y="25" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="34" fill="#B3B3B3">0,5 Л</text></svg>'''
SPOONS = '''<svg class="ic" viewBox="-70 0 470 300" width="520" style="left:90px;top:620px"><g fill="#3a1d10" stroke="#fff" stroke-width="7"><ellipse cx="110" cy="110" rx="80" ry="48"/><ellipse cx="270" cy="180" rx="80" ry="48"/></g><g stroke="#fff" stroke-width="16" stroke-linecap="round"><line x1="40" y1="70" x2="-60" y2="10"/><line x1="200" y1="140" x2="120" y2="70"/></g>
<text x="200" y="285" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="34" fill="#B3B3B3">2 СТ. ЛОЖКИ</text></svg>'''
r1.append(('<div class="bgl"></div><div class="num" style="top:300px">1</div>' + SPOONS + GLASS +
  f'<img class="cut" src="{cut04}" style="left:-60px;top:1560px;width:380px;opacity:.9">'
  + '<div class="pl" style="top:1000px">' + W('2 ЛОЖКИ СОЄВОГО ≈ 5&nbsp;Г&nbsp;СОЛІ', 'M', at=0.3, sp=0.9) + W('→ ДО *0,5 Л* ВОДИ', 'H', at=1.3, sp=0.6, style='margin-top:16px') + '</div>', 'glass'))
drops = ''.join(f'<svg class="ic drop" viewBox="0 0 40 56" width="54" style="left:{560+ (k%3)*80}px;top:{560+(k//3)*90}px;opacity:0"><path d="M20 2 C20 2 2 26 2 36 a18 18 0 0 0 36 0 C38 26 20 2 20 2Z" fill="#3b8fd8"/></svg>' for k in range(9))
RICE = '<svg class="ic" viewBox="0 0 200 160" width="330" style="left:160px;top:570px"><path d="M10 70 H190 Q180 150 100 150 Q20 150 10 70Z" fill="#fff"/><g fill="#f3efe6" stroke="#ccc" stroke-width="2">' + ''.join(f'<ellipse cx="{30+k*18}" cy="{60-abs(k-4.5)*4}" rx="10" ry="6"/>' for k in range(9)) + '</g></svg>'
r1.append(('<div class="bg"></div><div class="num" style="top:300px">2</div><div class="pin">ДО 0,5 Л + ДО 400 Г + …</div>' + RICE + drops +
  '<div class="ic" style="left:330px;top:840px;font:700 120px/1 Oswald"><span class="cnt">ДО 0 Г</span></div>'
  + '<div class="pl" style="top:1030px">' + W('РИС → ГЛІКОГЕН:', 'M', at=0.2, sp=0.5) + W('1 Г ГЛІКОГЕНУ ≈ 3 Г ВОДИ.', 'S', at=0.9, sp=0.8, style='margin-top:14px;font-size:52px') + W('ЦЕ ДО *400 Г* ВОДИ', 'H', at=1.9, sp=0.7, style='margin-top:14px') + '</div>', 'drops'))
GUT = '<svg class="ic" viewBox="0 0 860 300" width="860" style="left:110px;top:560px"><path d="M60 80 H780 Q820 80 820 120 V140 Q820 180 780 180 H120 Q80 180 80 220 Q80 260 120 260 H700" fill="none" stroke="#5C0A0D" stroke-width="60" stroke-linecap="round"/><path d="M60 80 H780 Q820 80 820 120 V140 Q820 180 780 180 H120 Q80 180 80 220 Q80 260 120 260 H700" fill="none" stroke="#2E2E2E" stroke-width="4" stroke-dasharray="14 12"/><circle class="blob" cx="150" cy="80" r="26" fill="#c98a2b"/></svg>'
def leaf(x, y, txt, k):
    return f'<div class="ic leaf" style="left:{x}px;top:{y}px;opacity:0;width:150px;height:170px;background:#fff;border-radius:6px;color:#0A0A0A;text-align:center;font:700 90px/1 Oswald;padding-top:52px;border-top:26px solid #E1141B">{txt}</div>'
r1.append(('<div class="bgl"></div><div class="num" style="top:300px">3</div><div class="pin">ДО 0,5 Л + ДО 400 Г + ЗАЛИШОК</div>' + GUT + leaf(380, 860, '1', 0) + leaf(560, 860, '2', 1)
  + '<div class="pl" style="top:1110px">' + W('ЗАЛИШОК ВЕЧЕРІ В КИШКІВНИКУ', 'M', at=0.2, sp=0.9) + W('ВИХОДИТЬ ЗА *1–2&nbsp;ДНІ*', 'M', at=1.2, sp=0.7, style='margin-top:16px;font-size:92px') + '</div>', 'gut'))
SCALE = '<svg class="ic" viewBox="0 0 300 300" width="300" style="left:700px;top:600px"><rect x="10" y="10" width="280" height="280" rx="40" fill="#1d1d1d" stroke="#fff" stroke-width="8"/><path d="M60 150 A90 90 0 0 1 240 150" fill="none" stroke="#B3B3B3" stroke-width="8"/><g class="needle" style="transform-origin:150px 150px"><line x1="150" y1="150" x2="150" y2="70" stroke="#E1141B" stroke-width="10" stroke-linecap="round"/></g><circle cx="150" cy="150" r="12" fill="#fff"/></svg>'
r1.append(('<div class="bg"></div>' + leaf(120, 640, '1', 0) + leaf(300, 640, '2', 1) + leaf(480, 640, '3', 2) + SCALE
  + '<div class="pl" style="top:1040px">' + W('2–3 ЗВИЧАЙНІ ДНІ', 'H', at=0.2, sp=0.6) + W('— І ВАГА *ПОВЕРТАЄТЬСЯ*', 'M', at=0.9, sp=0.7, style='margin-top:16px') + '</div>', 'days'))
BOOK = '<svg viewBox="0 0 40 52" width="90" style="display:block;margin-top:28px"><path d="M4 4 H36 V48 L20 36 L4 48Z" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg>'
r1.append(('<div class="bg"></div><div class="glow" style="left:380px;top:500px;width:900px;height:900px"></div>'
  f'<img class="cut cutR" src="{cut04}" style="left:470px;top:560px;width:700px">'
  + '<div class="pl" style="left:60px;right:auto;top:820px;width:520px">' + W('*ЗБЕРЕЖИ*', 'H', at=0.1, sp=0.3) + BOOK + '</div>', 'save'))
build('r1', r1, [4.5, 3.5, 4.0, 3.5, 3.0, 1.5])

# ---------- REELS 2: Луна ----------
flakes = ''.join(f'<div class="fl ic" data-y="{(k*137)%1900}" data-sp="{90+(k*37)%120}" style="left:{(k*97)%1080}px;top:0;width:{6+k%4*3}px;height:{6+k%4*3}px;border-radius:50%;background:#fff;opacity:{0.2+(k%3)*0.1}"></div>' for k in range(70))
r2 = []
r2.append(('<div class="ph" style="background-image:url(img/31.jpg);background-size:auto 2100px;background-position:8% 0;filter:brightness(.88)"></div>' + flakes
  + '<div class="pl" style="top:1170px">' + W('−5, СНІГ.', 'H', at=0.2, sp=0.4) + W('ТИ: «ЗАВТРА».', 'H', at=1.0, sp=0.4, style='margin-top:8px') + W('ЛУНА: «*ЗАРАЗ*»', 'H', at=1.8, sp=0.4, style='margin-top:8px') + '</div>', 'snow'))
r2.append(('<div class="ph" style="background-image:url(img/13.jpg);background-size:200% auto;background-position:62% 30%;transform-origin:60% 40%"></div>'
  + '<div class="bub ic" style="left:110px;top:330px;transform-origin:70% 100%;opacity:0"><div class="pl" style="position:relative;left:0;right:0;width:860px">' + W('«А ТИ ВЧОРА *ГУЛЯЛА*?»', 'H', at=0.5, sp=0.6) + '</div>'
  '<svg width="80" height="60" style="position:absolute;left:600px;bottom:-56px"><path d="M0 0 H80 L40 58Z" fill="#161616" stroke="#2E2E2E"/></svg></div>', 'bubble'))
paws = ''.join(f'<svg class="paw ic" viewBox="0 0 40 40" width="44" style="left:{250+k*62}px;top:{690+(k%2)*40}px;opacity:0"><circle cx="20" cy="26" r="10" fill="#B3B3B3"/><circle cx="9" cy="12" r="5" fill="#B3B3B3"/><circle cx="20" cy="7" r="5" fill="#B3B3B3"/><circle cx="31" cy="12" r="5" fill="#B3B3B3"/></svg>' for k in range(9))
HOUSE = '<svg class="ic" viewBox="0 0 100 100" width="170" style="left:60px;top:600px"><path d="M10 50 L50 12 L90 50 V92 H10Z" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><rect x="40" y="62" width="20" height="30" fill="#fff"/></svg>'
SHOP = '<svg class="ic" viewBox="0 0 100 100" width="170" style="left:850px;top:600px"><rect x="10" y="40" width="80" height="52" fill="none" stroke="#fff" stroke-width="6"/><path d="M5 40 L15 14 H85 L95 40Z" fill="none" stroke="#fff" stroke-width="6" stroke-linejoin="round"/><rect x="40" y="62" width="20" height="30" fill="#fff"/></svg>'
HEART = '<svg class="heart ic" viewBox="0 0 60 54" width="110" style="left:850px;top:790px;opacity:0;transform-origin:50% 100%"><path d="M30 50 C10 36 3 26 3 16 A13 13 0 0 1 30 10 A13 13 0 0 1 57 16 C57 26 50 36 30 50Z" fill="none" stroke="#E1141B" stroke-width="5"/></svg>'
LUNA = '<div class="luna ic" style="left:780px;top:880px;width:250px;height:250px;border-radius:50%;border:5px solid #fff;background:url(img/13.jpg) -400px -547px/1100px auto no-repeat;opacity:0"></div>'
r2.append(('<div class="bg"></div>' + HOUSE + SHOP + paws + '<div class="ic" style="left:0;right:0;top:340px;text-align:center;font:700 150px/1 Oswald"><span class="cnt">0</span></div>'
  + '<div class="ic" style="left:0;right:0;top:500px;text-align:center;font:600 40px Montserrat;color:#B3B3B3">кроків</div>' + LUNA + HEART
  + '<div class="pl" style="top:1170px">' + W('10 ХВИЛИН ПІШКИ — БЛИЗЬКО 1000 КРОКІВ.', 'M', at=0.2, sp=1.2) + W('ЩОДНЯ — *+7000* ЗА ТИЖДЕНЬ', 'M', at=1.9, sp=0.8, style='margin-top:16px') + '</div>', 'route'))
CMT = '<svg viewBox="0 0 52 48" width="80" style="display:block;margin-top:24px"><path d="M6 6 H46 V34 H22 L10 44 V34 H6Z" fill="none" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg>'
r2.append(('<div class="ph" style="background-image:url(img/12.jpg);background-size:260% auto;background-position:54% 28%"></div><div class="ph" style="background:linear-gradient(90deg,#0A0A0Acc 0,#0A0A0A00 60%)"></div>'
  + '<div class="bub ic" style="left:560px;top:860px;opacity:0;transform-origin:30% 100%"><div style="width:130px;height:130px;border-radius:50%;background:#161616;border:2px solid #2E2E2E;font:700 96px/126px Oswald;text-align:center">?</div></div>'
  + '<div class="pl" style="left:60px;right:auto;top:1100px;width:560px">' + W('ВЧОРАШНІ *КРОКИ* — В КОМЕНТАРІ', 'M', at=0.2, sp=0.8) + CMT + '</div>', 'ask'))
build('r2', r2, [3.0, 2.5, 4.0, 2.5])
