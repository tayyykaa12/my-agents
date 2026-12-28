# Карусель 10 mpk-invest: квіз «5 питань», 1080x1350. Текст: teksty/2026-12-04-karusel-10-kviz.md
import json, os
D = os.path.dirname(os.path.abspath(__file__))
CSS = '''<!doctype html><html lang="uk"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@500;600;700;800&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{background:#444}
.s{position:relative;width:1080px;height:1350px;overflow:hidden;margin-bottom:20px;background:#1C1C1C;color:#fff;font-family:Montserrat}
.ph{position:absolute;inset:0;background-size:cover;background-position:center;filter:grayscale(.92) brightness(.6) contrast(1.08)}
.gr{position:absolute;inset:0;background:linear-gradient(180deg,rgba(28,28,28,.5) 0%,rgba(28,28,28,.15) 30%,rgba(28,28,28,.7) 55%,#1C1C1C 82%)}
.top{position:absolute;left:0;right:0;top:0;height:560px;background-size:cover;background-position:center;filter:grayscale(.9) brightness(.62) contrast(1.08)}
.topgr{position:absolute;left:0;right:0;top:0;height:562px;background:linear-gradient(180deg,rgba(28,28,28,.35) 0%,rgba(28,28,28,0) 40%,#1C1C1C 100%)}
.flat{position:absolute;inset:0;background:radial-gradient(120% 80% at 85% 0%,#272727 0%,#1C1C1C 60%,#171717 100%)}
.h{font-family:Oswald;font-weight:700;text-transform:uppercase;line-height:1.04}
.o{color:#F28C1E}
.label{font-weight:700;font-size:24px;letter-spacing:.22em;text-transform:uppercase;color:#A6A6A6}
.logo{position:absolute;left:72px;top:64px;width:200px}
.prog{position:absolute;left:72px;right:72px;top:72px;display:flex;gap:10px}
.prog i{flex:1;height:8px;background:#3A3A3A;border-radius:4px}.prog i.on{background:#F28C1E}
.opt{display:flex;gap:30px;align-items:center;background:#2E2E2E;border:2px solid #3E3E3E;border-radius:18px;padding:36px 36px;margin-top:28px}
.opt b{flex:none;width:84px;height:84px;border-radius:14px;background:#1C1C1C;border:3px solid #F28C1E;color:#F28C1E;font:700 50px/78px Oswald;text-align:center}
.opt span{font-weight:600;font-size:40px;line-height:1.3}
.hint{position:absolute;left:72px;bottom:72px;font-weight:600;font-size:26px;color:#A6A6A6}
.letter{display:inline-block;background:#F28C1E;color:#1C1C1C;padding:0 20px;margin-right:18px}
.body{font-weight:500;font-size:33px;line-height:1.45;color:#E4E4E2}
.body p+p{margin-top:18px}
.credit{position:absolute;right:22px;top:528px;font-size:15px;color:rgba(255,255,255,.5)}
.arrow{position:absolute;right:72px;bottom:72px;width:92px;height:92px;border:2px solid #5A5A5A;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:42px}
.key{display:flex;gap:14px;margin-top:34px}
.key span{background:#E4E4E2;color:#1C1C1C;font:700 36px Oswald;padding:8px 20px}
</style></head><body>'''
S = []; IDS = []
def add(i, html): IDS.append(f'k10_{i}'); S.append(f'<div class="s" id="k10_{i}">{html}</div>')
def prog(n): return '<div class="prog">' + ''.join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(5)) + '</div>'

add(1, '<div class="ph" style="background-image:url(img/zyma-06.jpg)"></div><div class="gr"></div><img class="logo" src="logo.png">'
  '<div style="position:absolute;left:72px;right:72px;bottom:150px"><div class="label">5 питань · рівень: прораб</div>'
  '<div class="h" style="font-size:128px;margin-top:26px">НАСКІЛЬКИ ДОБРЕ ВИ ЗНАЄТЕСЯ <span class="o">НА ЩЕБЕНІ?</span></div>'
  '<div class="body" style="margin-top:30px;color:#C9C9C7">Після кожного питання — відповідь з поясненням. Рахуйте правильні. Гортайте →</div></div><div class="arrow">→</div>')

Q = [
 ('У ПРАЙСІ НАПИСАНО «ЩЕБІНЬ 16/32». ЦЕ ЯКА ФРАКЦІЯ?', ['10–20 мм', '20–40 мм', 'Нова фракція 16–32 мм, старого аналога немає']),
 ('ЩО ОЗНАЧАЄ <span style="white-space:nowrap">«ЩПС 0–40»?</span>', ['Щебенево-піщана суміш: зерна від найдрібніших до 40 мм', 'Щебінь до 40 мм, просіяний від піску й пилу', 'Щебінь 20–40, який змішують з відсівом прямо на об\'єкті']),
 ('ЧИМ ВІДСІВ ВІДРІЗНЯЄТЬСЯ ВІД РІЧКОВОГО ПІСКУ?', ['Відсів краще йде в штукатурку, бо зерно рівніше', 'Це відходи після щебеню, на будові його не використовують', 'Зерна гострі й кутасті, а в річкового — обкатані водою']),
 ('ЧОМУ МИ ПРОДАЄМО ЩЕБІНЬ І ПІСОК У ТОННАХ, А НЕ В КУБАХ?', ['Так тільки зі щебенем, пісок однаково рахують у кубах', 'Вагу видно на вагах, а об\'єм у кузові змінюється в дорозі', 'Бо тонна щебеню і куб щебеню — одне й те саме']),
 ('МАЙДАНЧИК 5×8 М, ШАР 15&nbsp;СМ. СКІЛЬКИ ВАЖИТЬ ТАКИЙ ШАР ЩЕБЕНЮ?', ['6 т', '84 т', '8,4 т']),
]
A = [
 ('Б', 'ЦЕ 20–40', 'img5357.jpg', 'ТРАВЕНЬ', ['Нове позначення рахують за ситами європейського стандарту: 4, 8, 16, 31,5, 63 мм. Менша цифра — нижня межа зерна, більша — верхня.', 'Тому звичний 20–40 тепер пишуть як 16/31,5 або 16/32, а 5–20 — як 4/16 чи 5/16. Якщо в проєкті стоїть 20–40, а в рахунку 16/32, це той самий щебінь: у нашому прайсі це одна позиція.']),
 ('А', 'ЩЕБЕНЕВО-ПІЩАНА СУМІШ', 'doroga-katok-snig.jpg', 'Фото: Ryan Ancill / Unsplash', ['«0» на початку означає, що в суміші є все: від піщинки до зерна 40 мм.', 'У чистому 20–40 між зернами лишаються порожнини, вода проходить крізь шар, і його кладуть у дренаж. У ЩПС ці порожнини заповнені дрібнішим зерном, тож під катком шар лягає щільно. Тому з ЩПС роблять основу під заїзд до двору, стоянку чи майданчик під контейнер.']),
 ('В', 'ГОСТРІ ЗЕРНА', 'plytka.jpg', 'Фото: Brett Jordan / Unsplash', ['Відсів — найдрібніше, що лишається, коли граніт дроблять на щебінь. Зерна в ньому кутасті, з гострими гранями від дробарки, і в шарі вони зчіплюються між собою. Річковий пісок вода обкатала до круглого зерна: він сипкий, тому саме він, а не відсів, іде в кладковий розчин і штукатурку.', 'Під тротуарною плиткою різниця видна найкраще: на відсіві плитка тримає рівень, а річковий пісок під навантаженням розповзається, і біля бордюру з\'являються ями.']),
 ('Б', 'ВАГА НЕ «ОСІДАЄ»', 'zyma-08.jpg', '', ['Поки самоскид їде по ґрунтовці, щебінь у кузові трясеться і щільнішає: на базі був «з горою», на об\'єкті вже рівно з бортом.', 'Куби в кузові точно не поміряєш, а вагу показують автомобільні ваги, і дорога її не змінює. Тому, коли приймаєте машину, звіряйте тонни в документі, а не висоту гірки.']),
 ('В', '8,4 ТОННИ', 'katok.jpg', 'Фото: Daniel Begel / Unsplash', ['Спершу об\'єм: 5 × 8 = 40 м², 15 см — це 0,15 м, разом 6 м³. «84 т» виходить, коли 15 см записали як 1,5 м — кома з\'їхала на один знак.', '«6 т» — друга пастка: куб гранітного щебеню важить не тонну, а близько 1,4 т. Тож 6 м³ × 1,4 = 8,4 т — стільки ляже в шар. Після катка шар осяде, тому на майданчик щебінь замовляють із запасом.']),
]
n = 2
for k, ((q, opts), (let, ttl, img, cr, paras)) in enumerate(zip(Q, A), 1):
    fs = 92 if len(q) < 60 else 80
    add(n, '<div class="flat"></div>' + prog(k) +
        f'<div style="position:absolute;left:72px;right:72px;top:150px"><div class="label">Питання {k} з 5</div>'
        f'<div class="h" style="font-size:{fs}px;margin-top:24px">{q}</div>'
        f'<div style="margin-top:56px">' + ''.join(f'<div class="opt"><b>{l}</b><span>{o}</span></div>' for l, o in zip('АБВ', opts)) +
        '</div></div><div class="hint">Відповідь — на наступному слайді →</div>')
    n += 1
    tfs = 92 if len(ttl) < 14 else 80
    add(n, f'<div class="top" style="background-image:url(img/{img})"></div><div class="topgr"></div>' +
        (f'<div class="credit">{cr}</div>' if cr else '') + prog(k) +
        f'<div style="position:absolute;left:72px;right:72px;top:470px"><div class="label">Відповідь {k} з 5</div>'
        f'<div class="h" style="font-size:{tfs}px;margin-top:22px"><span class="letter">{let}</span>{ttl}</div>'
        f'<div class="body" style="margin-top:36px">' + ''.join(f'<p>{p}</p>' for p in paras) + '</div></div>')
    n += 1

add(12, '<div class="ph" style="background-image:url(img/zyma-01.jpg);filter:grayscale(.95) brightness(.32)"></div><div class="gr"></div><img class="logo" src="logo.png">'
  '<div style="position:absolute;left:72px;right:72px;bottom:150px"><div class="h" style="font-size:118px">СКІЛЬКИ <span class="o">ПРАВИЛЬНИХ?</span> НАПИШІТЬ У КОМЕНТАРЯХ</div>'
  '<div class="body" style="margin-top:30px">Цифрою від 0 до 5. І яке питання змусило засумніватися.</div>'
  '<div class="label" style="margin-top:46px">Ключ</div><div class="key"><span>1 — Б</span><span>2 — А</span><span>3 — В</span><span>4 — Б</span><span>5 — В</span></div></div>')

open(os.path.join(D, 'k.html'), 'w', encoding='utf-8').write(CSS + ''.join(S) + '</body></html>')
json.dump(IDS, open(os.path.join(D, 'ids.json'), 'w'))
print(len(IDS), 'slides')
