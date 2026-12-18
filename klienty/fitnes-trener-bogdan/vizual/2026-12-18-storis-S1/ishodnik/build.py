# Сторис S1 18.12 (квиз к C2): тексты из scenarii/2026-12-18-reels-R1-storis-S1.md
import json,re,os,sys
D=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,D+'/../../2026-12-18-karusel-C2-frukty/ishodnik')
CSS=open(D+'/base.css.txt').read().replace('</style>','''
.big{font:700 96px/1.02 Oswald;text-transform:uppercase}
.tx{font:500 36px/1.42 Montserrat}
.v{font:600 54px Oswald;text-align:center}
</style>''')
NB=lambda s: re.sub(r"(^| )([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',re.sub(r"(^| )([А-Яа-яІіЇїЄєҐґ']{1,2}) ",r'\1\2&nbsp;',s))
SC=open(D+'/../../../scenarii/2026-12-18-reels-R1-storis-S1.md',encoding='utf-8').read()
rows={int(m.group(1)):m.group(2) for m in re.finditer(r'^\| (\d) \| (.*)$',SC[SC.index('# СТОРИС S1'):],re.M)}
q=lambda s: re.findall(r'«([^»]{40,})»',s)
def st(c,ico):  # stroke color icons
    s=f'stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return {'m':f'<circle cx="100" cy="110" r="72" {s}/><path d="M100 38 Q112 14 140 18 Q126 40 100 38 Z" fill="{"#E1141B" if c=="#fff" else c}"/>',
     'g':f'<circle cx="100" cy="112" r="70" {s}/><path d="M80 46 L84 26 L94 40 L100 22 L106 40 L116 26 L120 46" {s}/>',
     'a':f'<path d="M100 60 C70 40 25 60 30 115 C36 170 80 190 100 176 C120 190 164 170 170 115 C175 60 130 40 100 60 Z" {s}/><path d="M100 60 Q98 36 110 20" {s}/>'}[ico]
S=[]
def P(id,inner,bg=''): S.append(f'<div class="s st" id="{id}">{bg}{inner}<div class="nick" style="bottom:70px">@konoplyanik2.0</div></div>')
t1=q(rows[1])[0]
P('s1',f'<div class="ph" style="height:1060px;background-image:url(42.jpg);background-size:1080px auto;background-position:center 0"></div><div style="position:absolute;left:0;right:0;top:560px;height:500px;background:linear-gradient(180deg,rgba(10,10,10,0),#0A0A0A 85%)"></div><div style="position:absolute;inset:0;background:radial-gradient(circle at 100% 0%,rgba(92,10,13,.6) 0,rgba(92,10,13,.3) 25%,transparent 55%)"></div><div class="wrap" style="top:760px"><div class="big">ДЕ БІЛЬШЕ<br>ВІТАМІНУ <span class="r">C</span>?</div><div class="tx" style="margin-top:28px">{NB(t1)}</div></div>')
t2=q(rows[2])[0]
ic=lambda k,c,v,vc: f'<div style="text-align:center"><div class="v" style="color:{vc}">{v}</div><svg width="{220 if c=="#fff" else 170}" height="{220 if c=="#fff" else 170}" viewBox="0 0 200 200">{st(c,k)}</svg></div>'
P('s2',f'<div class="wrap" style="top:300px"><div class="big">ПРАВИЛЬНО —<br><span class="r">МАНДАРИН</span></div><div style="display:flex;justify-content:space-around;align-items:flex-end;margin-top:50px">{ic("m","#fff","≈27","#E1141B")}{ic("g","#6E6E6E","≈10","#B3B3B3")}{ic("a","#6E6E6E","≈5","#B3B3B3")}</div><div style="text-align:center;margin-top:18px;font:500 28px Montserrat;color:#B3B3B3">мг вітаміну C на 100 г</div><div class="tx" style="margin-top:46px">{NB(t2)}</div></div>','<div style="position:absolute;inset:0;background:radial-gradient(circle at 0% 100%,rgba(92,10,13,.8) 0,transparent 55%)"></div>')
t3=q(rows[3])[-1]
ov=f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 0% 0%,rgba(92,10,13,.85) 0,transparent 55%)"></div><div class="wrap" style="top:250px"><div class="big" style="font-size:84px">ВСІ 6 ФРУКТІВ —<br>У <span class="r">КАРУСЕЛІ</span></div></div><div class="wrap" style="top:1390px"><div class="tx" style="font-size:34px">{NB(t3)}</div></div><div style="position:absolute;right:60px;top:900px;font:700 72px Oswald;color:#E1141B">▸</div>'
P('s3',ov+'<img src="c2k1.png" style="position:absolute;left:180px;top:510px;width:680px;height:850px;box-shadow:0 20px 60px #000">')
P('s3o',ov.replace('<div style="position:absolute;inset:0;background:radial','<div style="position:absolute;inset:0;background:radial',1)+'<div style="position:absolute;left:180px;top:510px;width:680px;height:850px;background:#fff" class="hole"></div>')
open(D+'/p.html','w',encoding='utf-8').write(CSS+''.join(S)+'</body></html>')
json.dump([[x,False] for x in ['s1','s2','s3','s3o']],open(D+'/ids.json','w'));print(len(S))
