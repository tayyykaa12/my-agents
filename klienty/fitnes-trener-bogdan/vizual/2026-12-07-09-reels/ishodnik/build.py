# Reels 7–9.12 Богдан. Сценарій: klienty/fitnes-trener-bogdan/scenarii/2026-12-07-09-reels.md
# Двигун: HTML-сцени + setT(t), рендер vid.js (Playwright → ffmpeg). Тривалості кадрів підігнані під озвучку (durs.json).
import os, json
D = os.path.dirname(os.path.abspath(__file__))
DUR = json.load(open(os.path.join(D, 'durs.json')))
RED = '#E1141B'; MUT = '#B3B3B3'; SURF = '#161616'; LINE = '#2E2E2E'

HEAD = '''<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Montserrat:wght@500;600;700&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#000}
#v{position:relative;width:1080px;height:1920px;overflow:hidden;background:#0A0A0A;font-family:Montserrat;color:#fff}
.sc{position:absolute;inset:0;opacity:0;overflow:hidden}
.bgd{position:absolute;inset:0;background:radial-gradient(75% 45% at 100% 100%,#5C0A0D 0,transparent 70%),#0A0A0A}
.bgl{position:absolute;inset:0;background:radial-gradient(75% 45% at 0% 0%,#5C0A0D 0,transparent 70%),#0A0A0A}
.ph{position:absolute;inset:0;background-size:cover;background-position:center top;transform-origin:50% 30%}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,10,0) 38%,rgba(10,10,10,.55) 60%,rgba(10,10,10,.9) 100%)}
.glow{position:absolute;border-radius:50%;background:radial-gradient(circle,#E1141B88 0,#E1141B26 42%,transparent 68%)}
.pl{position:absolute;left:60px;width:880px;background:#161616;border:1px solid #2E2E2E;border-radius:6px;padding:34px 38px;z-index:5}
.H{font:700 92px/1.04 Oswald;text-transform:uppercase}
.M{font:700 72px/1.08 Oswald;text-transform:uppercase}
.L{font:700 60px/1.1 Oswald;text-transform:uppercase}
.X{font:500 38px/1.35 Montserrat;color:#B3B3B3;margin-top:14px}
.r{color:#E1141B}
.w{display:inline-block;opacity:0;margin-right:.22em}
.num{position:absolute;left:60px;top:300px;font:700 190px/1 Oswald;color:#E1141B;z-index:6}
.pin{position:absolute;top:300px;left:60px;width:880px;font:600 38px Montserrat;color:#B3B3B3;background:#161616;border:1px solid #2E2E2E;border-radius:6px;padding:16px 26px;z-index:6;display:flex;align-items:center;gap:16px}
.nick{position:absolute;left:60px;top:1262px;font:600 30px Montserrat;color:#ffffffaa;z-index:6}
.art{position:absolute;z-index:3}
.cut{position:absolute;z-index:2}
.pop,.fall,.slideL,.slideR,.fade{opacity:0}
.strike{position:absolute;height:6px;background:#E1141B;left:0;top:50%;width:0}
</style></head><body><div id="v">'''

JS = '''</div><script>
window.END=__END__;const cl=x=>Math.max(0,Math.min(1,x)),eo=x=>1-Math.pow(1-cl(x),3),eb=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
function setT(t){document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.a,b=+s.dataset.b,d=b-a,lt=t-a;
 const last=b>=END-0.001;const on=t>=a-0.001&&(t<b||last&&t<=END);const fi=a==0?1:cl((lt+0.001)/0.22),fo=last?1:1-cl((t-(b-0.18))/0.18);
 s.style.opacity=on?Math.min(fi,fo):0;if(!on)return;const mv=last?Math.min(lt,d-0.5):lt; // last 0.5s still
 s.querySelectorAll('.grp').forEach(g=>{const ws=g.querySelectorAll('.w');const at=+g.dataset.at;const sp=Math.min(1.0,0.11*ws.length+0.15);
  ws.forEach((w,k)=>{const p=eo((mv-at-(ws.length>1?k*sp/ws.length:0))/0.32);w.style.opacity=p;w.style.filter=`blur(${(1-p)*12}px)`;w.style.transform=`scale(${0.75+0.25*p})`;});
  const o=g.dataset.out;if(o!==undefined){const q=cl((mv-(+o))/0.25);g.style.opacity=1-q;g.style.filter=`blur(${q*10}px)`;}});
 s.querySelectorAll('.num').forEach(n=>{const p=eb(mv/0.45);n.style.transform=`translateX(${(1-p)*-320}px)`;n.style.opacity=cl(p*2);});
 s.querySelectorAll('.ph').forEach(p=>{const z=+(p.dataset.z||0.04);const up=p.dataset.up;let ty=0,op=1;if(up!==undefined){const q=eo((mv-(+up))/0.6);ty=-q*700;op=1-q;}p.style.transform=`translateY(${ty}px) scale(${1+z*mv/d})`;p.style.opacity=op;});
 s.querySelectorAll('.fall').forEach(f=>{const p=eb((mv-(+f.dataset.dl))/0.8);f.style.transform=`translateY(${(1-p)*-1100}px) rotate(${(1-p)*(+f.dataset.r||20)}deg)`;f.style.opacity=mv>=+f.dataset.dl?1:0;});
 s.querySelectorAll('.pop').forEach(f=>{const p=eb((mv-(+f.dataset.dl))/0.45);f.style.transform=`scale(${Math.max(0,p)})`;f.style.opacity=cl(p*3);});
 s.querySelectorAll('.fade').forEach(f=>{const p=eo((mv-(+f.dataset.dl))/0.4);f.style.opacity=p;const o=f.dataset.out;if(o!==undefined)f.style.opacity=p*(1-cl((mv-(+o))/0.3));});
 s.querySelectorAll('.slideR').forEach(f=>{const p=eo((mv-(+f.dataset.dl||0))/0.55);f.style.transform=`translateX(${(1-p)*260}px)`;f.style.opacity=p;});
 s.querySelectorAll('.slideL').forEach(f=>{const p=eo((mv-(+f.dataset.dl||0))/0.55);f.style.transform=`translateX(${(1-p)*-260}px)`;f.style.opacity=p;});
 s.querySelectorAll('.strike').forEach(f=>{f.style.width=(100*eo((mv-(+f.dataset.dl))/0.35))+'%';});
 s.querySelectorAll('.cnt').forEach(c=>{const p=eo((mv-(+c.dataset.dl))/(+c.dataset.du));c.textContent=(c.dataset.pre||'')+Math.round((+c.dataset.to)*p)+(c.dataset.suf||'');});
 s.querySelectorAll('.bar').forEach(c=>{const p=eo((mv-(+c.dataset.dl))/(+c.dataset.du));c.style.height=((+c.dataset.h)*p)+'px';});
 s.querySelectorAll('.tilt').forEach(c=>{const p=Math.sin(Math.min(mv,d-0.5)*3)*(+c.dataset.a);c.style.transform=`rotate(${p}deg)`;});
 s.querySelectorAll('.hop').forEach(c=>{const x=mv-(+c.dataset.dl);const y=x>0&&x<0.8?-Math.abs(Math.sin(x*Math.PI*2.5))*40*(1-x/0.8):0;c.style.transform=`translateY(${y}px)`;});
 s.querySelectorAll('.ring').forEach(c=>{const p=cl((mv-(+c.dataset.dl))/(+c.dataset.du));c.setAttribute('stroke-dashoffset',String(565*(1-p)));});
 s.querySelectorAll('.tick').forEach(c=>{const st=+c.dataset.dl,du=+c.dataset.du,n=+c.dataset.n;const k=Math.min(n,Math.max(1,Math.ceil((mv-st)/du*n)));c.textContent=mv<st?'':(c.dataset.list?c.dataset.list.split(',')[k-1]:String(k));});
});}
setT(0);</script></body></html>'''

def W(txt, cls, at, out=None, style=''):
    o = ''.join(f'<span class="w{" r" if "*" in tok else ""}">{tok.replace("*","")}</span>' for tok in txt.split(' '))
    oa = f' data-out="{out}"' if out is not None else ''
    return f'<div class="{cls} grp" data-at="{at}"{oa} style="{style}">{o}</div>'

def plate(inner, top, extra=''):
    return f'<div class="pl" style="top:{top}px;{extra}">{inner}</div>'

def build(name, scenes, durs):
    st = [0]
    for d in durs[:-1]: st.append(round(st[-1] + d, 3))
    end = round(sum(durs), 3)
    body = ''
    for i, html in enumerate(scenes):
        a, b = st[i], round(st[i] + durs[i], 3)
        nick = '<div class="nick">@konoplyanik2.0</div>' if i in (0, len(scenes) - 1) else ''
        body += f'<div class="sc" data-a="{a}" data-b="{b}">{html}{nick}</div>'
    open(os.path.join(D, name + '.html'), 'w', encoding='utf-8').write(HEAD + body + JS.replace('__END__', str(end)))
    json.dump(st, open(os.path.join(D, name + '.starts.json'), 'w'))
    print(name, end)

def cover(img, z=0.05, up=None):
    u = f' data-up="{up}"' if up is not None else ''
    return f'<div class="ph" data-z="{z}"{u} style="background-image:url(img/{img})"></div><div class="shade"></div>'

def cut(img, x, y, h, cls='slideR', dl=0, extra=''):
    return f'<div class="glow" style="left:{x-180}px;top:{y+80}px;width:{h*0.9}px;height:{h*0.9}px"></div><img class="cut {cls}" data-dl="{dl}" src="img/{img}" style="left:{x}px;top:{y}px;height:{h}px;{extra}">'

def art(svg, x, y, cls='pop', dl=0.2, extra=''):
    return f'<div class="art {cls}" data-dl="{dl}" style="left:{x}px;top:{y}px;{extra}">{svg}</div>'

def num(n, top=300): return f'<div class="num" style="top:{top}px">{n}</div>'
def pin(txt, icon=''):
    return f'<div class="pin">{icon}<span>{txt}</span></div>'

# ---------------- іконки ----------------
def svg(w, h, body, vb=None):
    vb = vb or f'0 0 {w} {h}'
    return f'<svg width="{w}" height="{h}" viewBox="{vb}" fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'

BOOK = svg(110, 140, f'<path d="M15 8h80v124l-40-28-40 28z" stroke="#fff" stroke-width="8"/>')
PLANE = svg(130, 120, '<path d="M8 58 122 8 92 112 62 72z M62 72 122 8" stroke="#fff" stroke-width="8"/>')
CHAT = svg(150, 130, '<path d="M14 14h122v78H62l-32 26V92H14z" stroke="#fff" stroke-width="8"/>')
CHECK = svg(54, 54, '<path d="M8 28l14 14 26-30" stroke="#fff" stroke-width="7"/>')
CROSSI = svg(54, 54, '<path d="M10 10l34 34M44 10 10 44" stroke="#fff" stroke-width="7"/>')
PINI = svg(44, 54, '<circle cx="22" cy="18" r="12" stroke="#B3B3B3" stroke-width="5"/><path d="M22 30v20" stroke="#B3B3B3" stroke-width="5"/>')
PAW = svg(120, 120, '<circle cx="60" cy="60" r="54" stroke="#fff" stroke-width="6"/><ellipse cx="60" cy="74" rx="20" ry="16" fill="#fff"/><circle cx="36" cy="48" r="8" fill="#fff"/><circle cx="52" cy="36" r="8" fill="#fff"/><circle cx="70" cy="36" r="8" fill="#fff"/><circle cx="85" cy="48" r="8" fill="#fff"/>')
HEART = svg(90, 80, f'<path d="M45 74S6 50 6 26C6 12 17 4 28 4c8 0 14 5 17 11 3-6 9-11 17-11 11 0 22 8 22 22 0 24-39 48-39 48z" stroke="{RED}" stroke-width="6"/>')
DOTS = svg(110, 40, '<circle cx="20" cy="20" r="9" fill="#fff"/><circle cx="55" cy="20" r="9" fill="#fff"/><circle cx="90" cy="20" r="9" fill="#fff"/>')

def plate_svg(kind, w=330):
    base = f'<ellipse cx="165" cy="150" rx="155" ry="60" fill="#1d1d1d" stroke="{LINE}" stroke-width="4"/><ellipse cx="165" cy="140" rx="120" ry="42" fill="#f1ede4"/>'
    if kind == 'grechka':
        dots = ''.join(f'<ellipse cx="{95+ (i*37)%120}" cy="{128+ (i*13)%26}" rx="9" ry="6" fill="#8a5a2b"/>' for i in range(14))
        meat = '<path d="M185 118q40-10 60 8q-6 26-46 26q-24-6-14-34z" fill="#e9c9a2" stroke="#c9a27a" stroke-width="4"/>'
        body = dots + meat
    else:
        body = ''.join(f'<path d="M{x} {y} q30 -34 60 0 q-30 16 -60 0z" fill="#f6e7c8" stroke="#d8c39a" stroke-width="4"/>' for x, y in [(90, 140), (140, 126), (190, 144), (120, 156), (170, 160)])
    return svg(w, int(w * 200 / 330), base + body, '0 0 330 200')

def scale_svg(lbl):
    return svg(240, 150, f'<rect x="10" y="40" width="220" height="100" rx="14" stroke="#fff" stroke-width="6"/><rect x="60" y="62" width="120" height="50" rx="6" fill="#161616" stroke="{LINE}" stroke-width="4"/><text x="120" y="99" font-family="Oswald" font-weight="700" font-size="36" fill="#fff" text-anchor="middle">{lbl}</text><path d="M40 40V20h160v20" stroke="#fff" stroke-width="6"/>')

def stick(pose, w=300, col='#fff', extra=''):
    # прості лінійні фігури для вправ
    P = {
     'door': '<rect x="20" y="20" width="18" height="360" fill="#3a3a3a"/><circle cx="150" cy="70" r="28" stroke="C" stroke-width="10"/><path d="M150 98v130M150 228l-40 140M150 228l50 140M150 125l-60 0l-20 -40" stroke="C" stroke-width="10"/><path d="M150 125l-80 -2" stroke="C" stroke-width="10"/>',
     'wall': '<rect x="250" y="10" width="18" height="380" fill="#3a3a3a"/><circle cx="150" cy="110" r="28" stroke="C" stroke-width="10"/><path d="M150 138v120M150 258l-30 120M150 258l30 120M150 160l60 -40l30 -80M150 160l50 -20l40 -70" stroke="C" stroke-width="10"/>',
     'y': '<circle cx="230" cy="120" r="28" stroke="C" stroke-width="10"/><path d="M205 135L90 210M90 210l10 170M90 210l40 160M190 150l70 -110M175 160l90 -60" stroke="C" stroke-width="10"/>',
    }[pose].replace('C', col)
    return svg(w, int(w * 400 / 300), P + extra, '0 0 300 400')

def squat(bad=True, col='#fff'):
    return _squat(bad,col).replace('width="320" height="420"','width="440" height="578"')
def _squat(bad=True, col='#fff'):
    # силует збоку на підйомі
    if bad:
        b = f'<circle cx="250" cy="250" r="26" stroke="{col}" stroke-width="10"/><path d="M228 262L120 230M120 230l60 70l-30 90M150 390h40M200 262l20 50" stroke="{col}" stroke-width="10"/><path d="M110 190v-50M95 160l15-20 15 20" stroke="{RED}" stroke-width="8"/>'
    else:
        b = f'<circle cx="200" cy="120" r="26" stroke="{col}" stroke-width="10"/><path d="M195 146L150 250M150 250l40 60l-30 80M150 390h40M185 170l40 50" stroke="{col}" stroke-width="10"/><path d="M196 140 152 250" stroke="#B3B3B3" stroke-width="3" stroke-dasharray="8 8"/>'
    return svg(320, 420, b, '0 0 320 420')

def goblet(far=True):
    return _goblet(far).replace('width="320" height="420"','width="440" height="578"')
def _goblet(far=True):
    if far:
        b = f'<circle cx="170" cy="110" r="26" stroke="#fff" stroke-width="10"/><path d="M170 136L140 250M140 250l50 60l-30 80M160 390h40M162 170l90 20" stroke="#fff" stroke-width="10"/><rect x="248" y="170" width="44" height="44" rx="6" fill="#B3B3B3"/><path d="M270 214 140 250" stroke="#B3B3B3" stroke-width="3" stroke-dasharray="10 10"/><path d="M120 280v-50M105 250l15-20 15 20" stroke="{RED}" stroke-width="8"/>'
    else:
        b = '<circle cx="170" cy="110" r="26" stroke="#fff" stroke-width="10"/><path d="M170 136L150 250M150 250l50 60l-30 80M170 390h40M165 170l30 30" stroke="#fff" stroke-width="10"/><rect x="190" y="175" width="44" height="44" rx="6" fill="#B3B3B3"/>'
    return svg(320, 420, b, '0 0 320 420')

def flow():
    items = [svg(120, 120, '<circle cx="60" cy="26" r="14" stroke="#fff" stroke-width="7"/><path d="M60 40v44M60 84l-18 30M60 84l18 30M60 52l-30-30M60 52l30-30" stroke="#fff" stroke-width="7"/>'),
             svg(120, 120, '<rect x="10" y="44" width="16" height="32" fill="#fff"/><rect x="94" y="44" width="16" height="32" fill="#fff"/><rect x="26" y="34" width="12" height="52" fill="#fff"/><rect x="82" y="34" width="12" height="52" fill="#fff"/><path d="M38 60h44" stroke="#fff" stroke-width="8"/>'),
             svg(120, 120, '<ellipse cx="60" cy="72" rx="52" ry="22" stroke="#fff" stroke-width="7"/><ellipse cx="60" cy="66" rx="34" ry="12" stroke="#fff" stroke-width="5"/>'),
             svg(120, 120, '<path d="M12 18h96v64H52l-26 22V82H12z" stroke="#fff" stroke-width="7"/>')]
    out = ''
    for i, it in enumerate(items):
        out += f'<div class="art pop" data-dl="{0.3+i*0.6}" style="left:{70+i*240}px;top:1340px">{it}</div>'
        if i < 3: out += f'<div class="art fade" data-dl="{0.6+i*0.6}" style="left:{205+i*240}px;top:1370px;font:700 60px Oswald;color:{RED}">→</div>'
    return out

# ======================= REELS 1 =======================
d = DUR['r1']
s1 = [
 cover('cov08.jpg') + art(plate_svg('grechka', 300), 60, 1380, 'fall', 0.3) + art(plate_svg('vareniki', 300), 700, 1380, 'fall', 0.6, '') +
   plate(W('ГРЕЧКА З КУРКОЮ ЧИ ВАРЕНИКИ?', 'M', 0.2) + W('СКІЛЬКИ *БІЛКА* В 300 Г', 'M', 1.8, style='margin-top:10px'), 860),
 '<div class="bgd"></div>' + art(plate_svg('grechka', 520), 280, 1300, 'slideL', 0) +
   '<div class="art fade" data-dl="0.2" style="left:60px;top:300px;font:600 40px Montserrat;color:#B3B3B3">180 Г ГРЕЧКИ + 120 Г ФІЛЕ</div>' +
   f'<div class="art" style="left:60px;top:420px;font:700 300px/1 Oswald;color:{RED}"><span class="cnt" data-dl="0.4" data-du="1.5" data-to="41" data-pre="≈ " data-suf=" Г"></span></div>' +
   plate(W('180 Г ГРЕЧКИ + 120 Г ФІЛЕ', 'L', 0.2) + W('≈ *41 Г* БІЛКА', 'M', 1.0), 860),
 '<div class="bgl"></div>' + art(plate_svg('vareniki', 520), 280, 1300, 'slideR', 0) +
   '<div class="art" style="left:60px;top:300px;font:600 36px Montserrat;color:#B3B3B3;border:1px solid #2E2E2E;background:#161616;padding:10px 18px;border-radius:6px">гречка з філе: 41 Г</div>' +
   f'<div class="art" style="left:60px;top:420px;font:700 300px/1 Oswald;color:{RED}"><span class="cnt" data-dl="0.4" data-du="2.0" data-to="15" data-pre="≈ " data-suf=" Г"></span></div>' +
   plate(W('300 Г ВАРЕНИКІВ З КАРТОПЛЕЮ', 'L', 0.2) + W('≈ *15 Г* БІЛКА', 'M', 1.0), 860),
 '<div class="bgd"></div>' +
   art(scale_svg('300 Г'), 150, 300, 'pop', 0.1) + art(scale_svg('300 Г'), 690, 300, 'pop', 0.2) +
   art(plate_svg('grechka', 330), 105, 470, 'pop', 0.25) + art(plate_svg('vareniki', 330), 645, 470, 'pop', 0.35) +
   f'<div class="art" style="left:170px;top:700px;width:200px;height:300px;display:flex;align-items:flex-end"><div class="bar" data-dl="0.5" data-du="1.0" data-h="300" style="width:200px;background:#fff;height:0"></div></div>' +
   f'<div class="art" style="left:710px;top:700px;width:200px;height:300px;display:flex;align-items:flex-end"><div class="bar" data-dl="0.5" data-du="1.4" data-h="110" style="width:200px;background:{RED};height:0"></div></div>' +
   f'<div class="art fade" data-dl="1.0" style="left:170px;top:1010px;width:200px;text-align:center;font:700 64px Oswald">41 Г</div><div class="art fade" data-dl="1.5" style="left:710px;top:1010px;width:200px;text-align:center;font:700 64px Oswald;color:{RED}">15 Г</div>' +
   plate(W('БІЛЬШ НІЖ *УДВІЧІ* МЕНШЕ БІЛКА', 'M', 1.6), 1110, 'padding:26px 38px'),
 '<div class="bgd"></div>' + cut('17.png', 520, 300, 1500) + art(BOOK, 90, 700, 'pop', 0.3) + plate(W('*ЗБЕРЕЖИ*', 'H', 0.1), 880, 'width:500px'),
]
build('r1-grechka-vareniky', s1, d)

# ======================= REELS 2 =======================
d = DUR['r2']
LUNA = '<div class="art hop" data-dl="{dl}" style="left:740px;top:1110px;z-index:4"><div class="tilt" data-a="{a}"><img src="img/13luna.png" style="height:230px"></div></div><div class="art" style="left:680px;top:1300px;width:330px;height:40px;background:#5C0A0D;border-radius:20px;z-index:3"></div>'
s2 = [
 f'<div class="ph" data-z="0.04" data-up="2.0" style="background-image:url(img/cov12.jpg);background-position:center -80px"></div><div class="shade"></div>' +
   '<div class="bgd fade" data-dl="2.0" style="z-index:0"></div>' + '<div class="fade" data-dl="2.1" style="position:absolute;inset:0">' + LUNA.format(dl=2.3, a=0) + '</div>' +
   art(PAW, 780, 960, 'pop', 2.7) +
   plate(W('ЛУНА ЗАЙНЯЛА *КИЛИМОК*', 'M', 0.2, out=2.0) + W('ПЛЕЧАМ ПІСЛЯ НОУТБУКА ВІН НЕ *ПОТРІБЕН*', 'M', 2.1, style='position:absolute;left:38px;right:38px;top:34px'), 600, 'min-height:250px'),
 '<div class="bgd"></div>' + num('1') + art(stick('door', 420), 520, 280, 'slideR', 0.2) + LUNA.format(dl=1.0, a=6) +
   plate(W('ОДВІРОК · 30 С НА БІК', 'M', 0.4) + W('крок уперед', 'X', 1.2), 760, 'width:620px'),
 '<div class="bgl"></div>' + num('2') + art(stick('wall', 420), 520, 280, 'slideR', 0.2) +
   f'<div class="art" style="left:250px;top:330px;font:700 150px Oswald;color:{RED}"><span class="tick" data-dl="0.4" data-du="2.6" data-n="8"></span></div>' +
   LUNA.format(dl=0.2, a=5) + art(DOTS, 800, 1060, 'pop', 0.6) +
   plate(W('КОВЗАННЯ ПО СТІНІ · 8 РАЗІВ', 'M', 0.4) + W('плечі вниз', 'X', 1.2), 760, 'width:620px'),
 '<div class="bgd"></div>' + num('3') + art(stick('y', 420), 520, 280, 'slideR', 0.2) +
   f'<svg class="art" style="left:250px;top:330px" width="170" height="170" viewBox="0 0 200 200"><circle cx="100" cy="100" r="90" stroke="#2E2E2E" stroke-width="14" fill="none"/><circle class="ring" data-dl="1.0" data-du="2.0" cx="100" cy="100" r="90" stroke="{RED}" stroke-width="14" fill="none" stroke-dasharray="565" stroke-dashoffset="565" transform="rotate(-90 100 100)"/></svg>' +
   LUNA.format(dl=1.2, a=0) + art(HEART, 820, 1020, 'pop', 1.4) +
   plate(W('НАХИЛ, РУКИ В «Y» · 10 РАЗІВ', 'M', 0.4) + W('спина рівна', 'X', 1.2), 760, 'width:620px'),
 '<div class="bgd"></div>' + cut('28.png', 470, 330, 1250) + LUNA.format(dl=99, a=0) + art(BOOK, 90, 640, 'pop', 0.3) + plate(W('*ЗБЕРЕЖИ*', 'H', 0.1), 820, 'width:480px'),
]
build('r2-luna-plechi', s2, d)

# ======================= REELS 3 =======================
d = DUR['r3']
MAT = svg(420, 220, '<rect x="20" y="150" width="380" height="40" rx="20" fill="#5C0A0D"/><path d="M90 150q0-40 40-40h40v40zM230 150q0-40 40-40h40v40z" stroke="#fff" stroke-width="7"/>')
CARDS = svg(380, 260, ''.join(f'<rect x="{40+i*30}" y="{30+i*30}" width="230" height="150" rx="10" fill="#161616" stroke="#fff" stroke-width="5"/>' for i in range(3)) + '<path d="M20 240 360 20" stroke="#fff" stroke-width="6"/>')
TWO = svg(420, 300, ''.join(f'<circle cx="{x}" cy="60" r="30" stroke="#B3B3B3" stroke-width="9"/><path d="M{x} 90v110M{x-60} 120h120M{x} 200l-35 90M{x} 200l35 90" stroke="#B3B3B3" stroke-width="9"/>' for x in (100, 320)) + ''.join(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{RED}"/>' for cx, cy in ((260, 120), (320, 200), (350, 290))))
CAL = svg(220, 220, f'<rect x="14" y="30" width="192" height="176" rx="14" stroke="#fff" stroke-width="8"/><path d="M14 74h192M60 14v32M160 14v32" stroke="#fff" stroke-width="8"/><text x="110" y="170" font-family="Oswald" font-weight="700" font-size="80" fill="#fff" text-anchor="middle">14</text>')
MED = svg(220, 220, '<path d="M80 14h60v66h66v60h-66v66H80v-66H14V80h66z" stroke="#fff" stroke-width="8"/>')
s3 = [
 cover('cov03.jpg') + plate(W('КОМУ ОНЛАЙН-ВЕДЕННЯ ПІДІЙДЕ, А КОМУ — *НІ*', 'H', 0.2), 770),
 '<div class="bgd"></div>' + pin('ПІДІЙДЕ, ЯКЩО:', CHECK) + art(MAT, 330, 1300, 'pop', 0.5) + plate(W('ПОЧИНАЄШ З *НУЛЯ*', 'H', 0.3), 700),
 '<div class="bgd"></div>' + pin('ПІДІЙДЕ, ЯКЩО:', CHECK) + art(CARDS, 350, 1280, 'pop', 0.3) + plate(W('ВТОМИЛАСЯ ВІД *ДІЄТ*', 'H', 0.2), 700),
 '<div class="bgd"></div>' + pin('ПІДІЙДЕ, ЯКЩО:', CHECK) + art(TWO, 330, 1300, 'pop', 0.3) + plate(W('ХОЧЕШ ТРЕНУВАННЯ ПІД *СВОЄ* ТІЛО', 'H', 0.2) + W('а не загальну програму', 'X', 1.6), 600),
 '<div class="bgl"></div>' + pin('ЯК ПРОХОДИТЬ:', PINI) + flow() + plate(W('ТЕСТ → ТРЕНУВАННЯ → ЇЖА БЕЗ ГОЛОДУ → *ЗВ\'ЯЗОК*', 'M', 0.3), 600),
 '<div class="bgd"></div>' + pin('НЕ ПІДІЙДЕ, ЯКЩО:', CROSSI) + art(CAL, 230, 1320, 'pop', 0.4) + art(MED, 640, 1320, 'pop', 1.6) +
   plate(W('ЧЕКАЄШ РЕЗУЛЬТАТ ЗА *2 ТИЖНІ*', 'M', 0.3), 560) + plate(W('ПОТРІБНЕ ЛІКУВАННЯ', 'M', 1.5), 880),
 '<div class="bgd"></div>' + cut('28.png', 470, 360, 1200) +
   plate(W('Вартість залежить від твоєї цілі та складності роботи', 'X', 0.2, style='margin-top:0'), 330, 'width:600px') +
   art(PLANE, 90, 1080, 'pop', 1.2) +
   plate(W('«*СТАРТ*» У DIRECT', 'H', 0.8), 640, 'width:600px'),
]
build('r3-komu-pidiyde', s3, d)

# ======================= REELS 4 =======================
d = DUR['r4']
PHONE = svg(140, 90, '<rect x="6" y="6" width="128" height="78" rx="14" stroke="#B3B3B3" stroke-width="6"/>')
KB = svg(110, 120, '<path d="M35 40a25 25 0 1 1 40 0" stroke="#B3B3B3" stroke-width="8"/><circle cx="55" cy="78" r="36" fill="#B3B3B3"/>')
BOT = svg(70, 150, '<rect x="10" y="30" width="50" height="114" rx="12" stroke="#B3B3B3" stroke-width="6"/><rect x="24" y="8" width="22" height="22" rx="4" fill="#B3B3B3"/>')
s4 = [
 cover('cov07.jpg') + art(PHONE, 800, 880, 'pop', 1.9) + plate(W('БОЛИТЬ ПОПЕРЕК ПІСЛЯ ПРИСІДАНЬ?', 'M', 0.2) + W('2 ПОМИЛКИ, ЯКІ ВИДНО *ЗБОКУ*', 'M', 1.8, style='margin-top:12px'), 810),
 '<div class="bgd"></div>' + pin('ВИГЛЯД ЗБОКУ') + num('1', 420) + art(squat(True), 520, 420, 'slideR', 0.3) +
   plate(W('ТАЗ ВСТАЄ *ПЕРШИМ*', 'M', 0.4) + W('→ нахил', 'X', 1.2), 1020, 'width:520px'),
 '<div class="bgd"></div>' + pin('ВИГЛЯД ЗБОКУ') + art(squat(False), 520, 420, 'slideR', 0.1) + plate(W('ГРУДИ Й ТАЗ — *РАЗОМ*', 'M', 0.3), 1020, 'width:520px'),
 '<div class="bgl"></div>' + pin('ВИГЛЯД ЗБОКУ') + num('2', 420) + art(goblet(True), 520, 420, 'slideR', 0.3) +
   plate(W('ГАНТЕЛЬ ВІДХОДИТЬ ВІД *ГРУДЕЙ*', 'M', 0.4) + W('довший важіль', 'X', 1.4), 1020, 'width:520px'),
 '<div class="bgl"></div>' + pin('ВИГЛЯД ЗБОКУ') + art(goblet(False), 520, 420, 'slideR', 0.1) + art(KB, 120, 1330, 'pop', 0.8) + art(BOT, 280, 1310, 'pop', 1.0) +
   plate(W('ПРИТИСНИ ДО *ГРУДИНИ*', 'M', 0.3), 1020, 'width:520px'),
 '<div class="bgd" style="background:#0A0A0A"></div>' + plate(W('ГОСТРИЙ БІЛЬ — ДО *ЛІКАРЯ*', 'H', 0.3), 700),
 '<div class="bgd"></div>' + cut('20.png', 540, 300, 1550) + art(BOOK, 90, 700, 'pop', 0.3) + plate(W('*ЗБЕРЕЖИ*', 'H', 0.1), 880, 'width:480px'),
]
build('r4-poperek-prysid', s4, d)

# ======================= REELS 5 =======================
d = DUR['r5']
EGG = svg(150, 190, '<path d="M75 10C30 10 10 90 10 120a65 65 0 0 0 130 0C140 90 120 10 75 10z" fill="#f4ead8" stroke="#d9c7a6" stroke-width="5"/>')
CHEESE = svg(230, 170, f'<rect x="10" y="30" width="210" height="130" rx="14" fill="#f3f3f3" stroke="#cfcfcf" stroke-width="5"/><rect x="10" y="30" width="210" height="40" rx="14" fill="#2f6fb5"/><text x="115" y="125" font-family="Oswald" font-weight="700" font-size="44" fill="#2f6fb5" text-anchor="middle">100 Г</text>')
def card(letter, txt, small='', x=60, y=600, dl=0.3, cls='slideL'):
    sm = f'<div class="X" style="margin-top:4px">{small}</div>' if small else ''
    return f'<div class="pl {cls}" data-dl="{dl}" style="top:{y}px;left:{x}px;width:700px;padding:24px 34px"><div class="M"><span class="r">{letter}</span> — {txt}</div>{sm}</div>'
s5 = [
 cover('cov15.jpg') + art(EGG, 60, 330, 'fall', 0.3, 'z-index:4') + art(CHEESE, 800, 360, 'fall', 0.55, 'z-index:4') +
   plate(W('ЯЙЦЕ ЧИ 100 Г СИРУ?', 'H', 0.2) + W('ДЕ *БІЛКА* БІЛЬШЕ?', 'H', 1.2), 780),
 '<div class="bgd"></div>' + pin('ДЕ БІЛКА БІЛЬШЕ?') + plate(W('*ЗУПИНИ* Й ВГАДАЙ', 'M', 0.1), 420, 'width:700px') +
   card('А', '1 ЯЙЦЕ', '', y=640, dl=0.5) + card('Б', '100 Г СИРУ', 'кисломолочного', y=820, dl=0.8) + card('В', 'ПОРІВНУ', '', y=1060, dl=1.1) +
   f'<svg class="art" style="left:800px;top:640px" width="200" height="200" viewBox="0 0 200 200"><circle cx="100" cy="100" r="90" stroke="#2E2E2E" stroke-width="14" fill="none"/><circle class="ring" data-dl="1.2" data-du="1.9" cx="100" cy="100" r="90" stroke="{RED}" stroke-width="14" fill="none" stroke-dasharray="565" stroke-dashoffset="565" transform="rotate(-90 100 100)"/></svg>' +
   f'<div class="art" style="left:800px;top:680px;width:200px;text-align:center;font:700 100px Oswald"><span class="tick" data-dl="1.2" data-du="1.9" data-n="3" data-list="3,2,1"></span></div>',
 '<div class="bgd"></div>' + art(CHEESE, 425, 330, 'pop', 0.1) +
   f'<div class="art" style="left:60px;top:560px;font:700 220px/1 Oswald;color:{RED}"><span class="cnt" data-dl="0.3" data-du="1.2" data-to="17" data-suf=" Г"></span></div>' +
   plate(W('КИСЛОМОЛОЧНИЙ СИР 5%: *17 Г*', 'M', 0.3) + W('ЯЙЦЕ: 6–7 Г', 'M', 1.2, style='color:#B3B3B3;margin-top:10px'), 860),
 '<div class="bgd"></div>' + art(CHEESE, 60, 360, 'pop', 0.1) + art(EGG.replace('150', '110', 1), 330, 380, 'slideR', 0.3) + art(EGG.replace('150', '110', 1), 470, 380, 'slideR', 0.5) + art(EGG.replace('150', '110', 1), 610, 380, 'slideR', 0.7) +
   cut('33.png', 430, 1200, 700, 'slideR', 0.2) + art(BOOK, 820, 620, 'pop', 1.2) +
   plate(W('100 Г СИРУ ≈ 3 ЯЙЦЯ', 'M', 0.3) + W('*ЗБЕРЕЖИ*', 'H', 1.0, style='margin-top:10px'), 820, 'width:700px'),
]
build('r5-kviz-yaytse-syr', s5, d)

# ======================= REELS 6 =======================
d = DUR['r6']
def pinS(txt, dl=0.5):
    return f'<div class="pin"><span style="position:relative">{txt}<span class="strike" data-dl="{dl}"></span></span></div>'
CARROT = svg(260, 220, '<path d="M40 190 190 60l30 30L80 210z" fill="#e8743b"/><path d="M190 60l30-40M200 70l40-10M195 62l10-50" stroke="#7cb342" stroke-width="10"/>')
DROP = lambda fill: svg(140, 190, f'<path d="M70 10C40 60 14 96 14 126a56 56 0 0 0 112 0C126 96 100 60 70 10z" stroke="#f2c14e" stroke-width="8" fill="{fill}"/>')
DAYS = ''.join(f'<div class="art pop" data-dl="{0.3+i*0.25}" style="left:{70+i*190}px;top:1330px;width:170px;height:170px;background:#161616;border:2px solid {RED if i==4 else LINE};border-radius:8px;display:flex;flex-direction:column;align-items:center;justify-content:center;font:700 44px Oswald">{dn}{svg(100,60,"<ellipse cx=\'50\' cy=\'34\' rx=\'44\' ry=\'18\' stroke=\'#fff\' stroke-width=\'5\'/>")}</div>' for i, dn in enumerate(['ПН', 'ВТ', 'СР', 'ЧТ', 'ПТ']))
SUNMOON = svg(900, 260, f'<circle cx="110" cy="80" r="44" stroke="#f2c14e" stroke-width="8"/><ellipse cx="160" cy="200" rx="90" ry="34" stroke="#fff" stroke-width="7"/><path d="M380 160h140M490 130l30 30-30 30" stroke="{RED}" stroke-width="10"/><path d="M700 40a50 50 0 1 0 50 70a40 40 0 1 1-50-70z" stroke="#fff" stroke-width="8"/><rect x="640" y="150" width="200" height="90" rx="10" stroke="#fff" stroke-width="7"/>' + ''.join(f'<circle cx="{680+i*55}" cy="195" r="18" fill="#c98a2b"/>' for i in range(3)))
FISH = svg(170, 110, '<path d="M20 55q50-50 110 0q-60 50-110 0zM130 55l35-30v60z" stroke="#fff" stroke-width="7"/>')
LEG = svg(150, 150, '<path d="M30 120q-20-60 40-80q50-20 60 30q-10 40-50 40z" stroke="#fff" stroke-width="7"/><path d="M40 115l-20 25" stroke="#fff" stroke-width="7"/>')
PLATEOK = svg(200, 150, '<ellipse cx="100" cy="100" rx="90" ry="36" stroke="#fff" stroke-width="7"/><path d="M60 50l25 25 50-55" stroke="#fff" stroke-width="9"/>')
COMM = svg(160, 140, '<path d="M14 14h132v88H64l-34 28v-28H14z" stroke="#fff" stroke-width="8"/>')
s6 = [
 cover('cov06.jpg') + plate(W('«ГРЕЧКА, ГРУДКА, НУЛЬ ЖИРУ»', 'M', 0.2) + W('3 РЕЧІ, ЯКІ ТУТ НЕ *ПРАЦЮЮТЬ*', 'M', 2.2, style='margin-top:12px'), 810),
 '<div class="bgd"></div>' + pinS('0 г жиру', 0.5) + num('1', 420) + art(CARROT, 140, 1320, 'pop', 0.5) + art(DROP('none'), 560, 1310, 'pop', 0.8) +
   plate(W('НУЛЬ ЖИРУ: A, D, E, K ЗАСВОЮЮТЬСЯ *ПОГАНО*', 'M', 0.4), 660),
 '<div class="bgl"></div>' + pinS('щодня те саме', 0.5) + num('2', 420) + DAYS + plate(W('ОДНЕ МЕНЮ ЩОДНЯ — ДО ПЕРШОГО *ЗРИВУ*', 'M', 0.4), 660),
 '<div class="bgd"></div>' + pinS('мала порція', 0.5) + num('3', 420) + art(SUNMOON, 90, 1300, 'pop', 0.5) + plate(W('МАЛА ПОРЦІЯ ВДЕНЬ — *ПЕЧИВО* ВВЕЧЕРІ', 'M', 0.4), 660),
 '<div class="bgl"></div>' + pin('ПРАЦЮЄ:', CHECK) + art(DROP('#f2c14e'), 90, 1320, 'pop', 0.3) + art(FISH, 290, 1340, 'pop', 0.9) + art(EGG.replace('150', '100', 1), 490, 1320, 'pop', 1.1) + art(LEG, 620, 1330, 'pop', 1.3) + art(PLATEOK, 800, 1340, 'pop', 1.6) +
   plate(W('ОЛІЯ, РІЗНИЙ БІЛОК, ПОРЦІЯ ДО *СИТОСТІ*', 'M', 0.4), 660),
 '<div class="bgd"></div>' + cut('18.png', 560, 420, 1150) + art(COMM, 90, 1010, 'pop', 0.8) +
   ''.join(f'<div class="art pop" data-dl="{1.0+i*0.2}" style="left:{280+i*110}px;top:1040px;width:90px;height:90px;border-radius:50%;border:4px solid #fff;font:700 52px/82px Oswald;text-align:center">{i+1}</div>' for i in range(3)) +
   plate(W('ЩО ПРО ТЕБЕ? *НОМЕР* У КОМЕНТАРІ', 'M', 0.2), 600, 'width:560px'),
]
build('r6-grechka-grudka', s6, d)
