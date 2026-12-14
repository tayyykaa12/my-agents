import json,re,html,os
from PIL import Image
B='/home/user/my-agents/klienty/fitnes-trener-bogdan/'
V=B+'vizual/'
sc=open(B+'scenarii/2026-12-14-16-R2-R4-S2-S4.md').read()
def cap(n):
    m=re.search(r'## 6\. Подпись к Reels '+n+r'.*?\n((?:>.*\n)+)',sc)
    return '\n'.join(l[2:] if l.startswith('> ') else l[1:] for l in m.group(1).rstrip('\n').split('\n'))
c2=open(B+'teksty/2026-12-15-karusel-C2-individualno.md').read()
c2cap=re.search(r'## Подпись к карусели\n\n(.*?)\n\n### ',c2,re.S).group(1)
files={}
def prev(src,name):
    im=Image.open(src).convert('RGB');im.thumbnail((540,960));im.save('p/'+name,quality=82)
    files['p/'+name]=os.path.abspath('p/'+name)
def full(src):
    k='full/'+os.path.basename(src);files[k]=src;return k
ci=[0]
def capblock(t):
    ci[0]+=1;i=ci[0]
    return f'<div class="cap" id="c{i}">{html.escape(t)}</div><button class="copy" data-i="{i}">Копіювати підпис</button>'
def fig(img,label,fulls):
    pn=os.path.basename(img).rsplit('.',1)[0]+'.jpg';prev(img,pn)
    btns=''.join(f'<button class="sv" data-f="{full(f)}">{t}</button>' for t,f in fulls)
    return f'<figure><img src="p/{pn}" alt="{html.escape(label)}" loading="lazy"><figcaption>{label}<br>{btns}</figcaption></figure>'
def vfig(mp4,poster,label):
    k=full(mp4);pn=os.path.basename(poster).rsplit('.',1)[0]+'.jpg';prev(poster,pn)
    return f'<figure><video src="{k}" poster="p/{pn}" controls playsinline preload="none"></video><figcaption>{label}<br><button class="sv" data-f="{k}">Зберегти MP4</button></figcaption></figure>'
def zipb(name,lst): return f'<button class="sv zip" data-f="{name}" data-list="{",".join(lst)}">Зберегти все (ZIP)</button>'
def reel(n,d,mp4,lbl,note):
    cv=f'{V}{d}/{n.lower()}-oblozhka.png'
    s=f'<section><h2>Reels {n}</h2><div class="note">{note}</div><div class="strip">'+vfig(f'{V}{d}/{mp4}',cv,'Відео 1080×1920, без голосу')+fig(cv,'Обкладинка 1080×1920',[('Зберегти PNG',cv)])+'</div>'+capblock(cap(n))+'</section>'
    return s
def stories(code,d,items,note):
    s=f'<section><h2>Сторіс {code}</h2><div class="note">{note}</div><div class="strip">';lst=[]
    for i,(png,lbl,mp4) in enumerate(items):
        p=f'{V}{d}/{png}';fl=[('PNG',p)];lst.append('full/'+png)
        if mp4: fl.append(('MP4',f'{V}{d}/{mp4}'));lst.append('full/'+mp4)
        s+=fig(p,f'{i+1}/{len(items)} · {lbl}',fl)
    return s+'</div>'+zipb(f'storis-{code.lower()}.zip',lst)+'</section>'
out=[]
out.append('<h3 class="day">Нд, 14.12</h3>')
out.append(reel('R2','2026-12-14-reels-r2','r2-odna-programa-bez-golosu.mp4','','Одна програма — три жінки. 16 с, анімація без озвучки: музику додати в Instagram. Призив «ФОРМА». Продажний: у день масованої атаки переносимо.'))
out.append(stories('S2','2026-12-14-storis-s2',[('s2-1.png','Голод і зриви','s2-1.mp4'),('s2-2.png','Немає часу','s2-2.mp4'),('s2-3.png','Недосип і тривоги','s2-3.mp4'),('s2-4.png','Не знаю, з чого почати · слайдер','s2-4.mp4')],'Відповіді на опитування S1. <b>Чернетка: перед виходом погодити з Богданом.</b> Тексту багато, тому кожна сторіс є і як MP4 на 10 с. На 4-й у вільне місце по центру поставити стікер-слайдер «Наскільки знайомо?» 😅.'))
out.append('<h3 class="day">Пн, 15.12</h3>')
out.append(reel('R3','2026-12-15-reels-r3','r3-135-bez-golosu.mp4','','135 кг — це був я. 14 с, без озвучки. Призив «ФОРМА». Продажний: у день масованої атаки переносимо.'))
c2s=[f'{V}2026-12-15-karusel-C2-individualno/c2-individualno-slajd-{i}.png' for i in range(1,8)]
s='<section><h2>Карусель C2 · «Перевір тренера 5 питаннями»</h2><div class="note">7 слайдів 1080×1350. Прийнята редактором після 2 кіл правок.</div><div class="strip">'
for i,p in enumerate(c2s): s+=fig(p,f'{i+1}/7',[('Зберегти',p)])
s+='</div>'+zipb('karusel-c2.zip',['full/'+os.path.basename(p) for p in c2s])+capblock(c2cap)+'</section>';out.append(s)
out.append(stories('S3','2026-12-15-storis-s3',[('s3-1.png','Вікторина',None),('s3-2.png','Правильно — В','s3-2.mp4'),('s3-3-nakladka-na-repost.png','Накладка на репост R3 (прозорий фон)',None)],'Виходить <b>після R3</b>. На 1-й — стікер «Вікторина» в порожнє місце по центру: «Що з цього — ознака, що програма не під тебе?» А «Болять м\'язи на 2-й день» / Б «Вага стоїть 5 днів» / <b>В «Половина тренувань не влазить у тиждень» ✔</b> / Г «Після тренування дуже хочеться їсти». 3-я: поширити R3 у сторіс і додати цю PNG як фото-стікер на весь екран, плашка ляже зверху.'))
out.append('<h3 class="day">Вт, 16.12</h3>')
out.append(reel('R4','2026-12-16-reels-r4','r4-900-kkal-bez-golosu.mp4','','900 ккал — це голод. 14 с, без озвучки. Призив «збережи», без продажу: можна і в день атаки.'))
out.append(stories('S4','2026-12-16-storis-s4',[('s4-1.png','Беру на онлайн-ведення',None),('s4-2.png','✅ Тобі підійде','s4-2.mp4'),('s4-3.png','📍 Що входить','s4-3.mp4'),('s4-4.png','❌ Чого не робить','s4-4.mp4'),('s4-5.png','−30% · стікер «Питання»',None)],'Пряма продаж. <b>Не публікувати, поки не готова автовідповідь на «ФОРМА» з −30% і не призначено, хто відповідає.</b> На 5-й під текстом стікер «Питання»: «Що хочеш знати про ведення?». У день масованої атаки переносимо.'))
tpl=open('../cl/index.html').read()
head=tpl[:tpl.index('<div class="wrap">')]
script=tpl[tpl.index('<script src='):]
head=re.sub(r'<title>.*?</title>','<title>Богдан: 14–16 грудня</title>',head)
head=re.sub(r'<meta name="claude:search" content=".*?">','<meta name="claude:search" content="Галерея контенту фітнес-тренера на три дні: анімовані Reels без озвучки з обкладинками, карусель, серії сторіс, підписи з кнопкою копіювання, збереження оригіналів і ZIP.">',head)
head=head.replace('</style>','.day{font:700 30px Oswald,sans-serif;text-transform:uppercase;margin:34px 0 12px;color:var(--acc)}.strip video{width:100%;display:block;border-radius:8px;aspect-ratio:9/16;background:#000}figcaption .sv{margin:6px 6px 0 0}.note b{color:var(--fg)}</style>')
body='<div class="wrap"><h1>Богдан · 14–16 грудня</h1><p class="lead">3 анімовані Reels без озвучки, карусель і 3 серії сторіс за контент-планом продажів. «Зберегти» віддає оригінал: відео MP4 1080×1920, слайди PNG. Стікери (слайдер, вікторина, «Питання») і музику додаєте в Instagram.</p>'+''.join(out)+'</div>\n'
open('index.html','w').write(head+body+script)
json.dump(files,open('files.json','w'),ensure_ascii=False,indent=0)
print(len(files), sum(os.path.getsize(v) for v in files.values())/1e6)
