#!/usr/bin/env python3
"""Страница-галерея с кнопками «Зберегти» (правило 13 CLAUDE.md).

usage: python3 instrumenty/galereya.py config.json OUT_DIR

config.json:
{
  "title": "Богдан · 1–3.12",            # <title>, 2–4 слова
  "h1": "Контент Богдана · 1–3 грудня",
  "lead": "необязательный текст",
  "theme": "bogdan" | "mpk",
  "sections": [
    {"when": "Вт 1.12 · 18:30", "title": "Карусель «...»", "note": "необязательно",
     "zip": "bogdan-karusel-1-12",        # имя архива без .zip (необязательно)
     "caption": "подпись к посту (необязательно, кнопка «Копіювати»)",
     "items": [{"src": "/abs/path/slajd-1.png", "label": "Слайд 1", "note": "необязательно"}]}
  ]
}
Картинки: превью JPG ≤1080 px + оригинал. Видео: превью 720p + оригинал (MP4; >14 МБ пережимается crf 24).
После запуска публикуй OUT_DIR/index.html через Artifact с capabilities {"downloads": true}
и files = все файлы из OUT_DIR/files.json (не больше 64 МБ за публикацию; если больше — частями).
"""
import json, os, sys, shutil, subprocess, html
from PIL import Image

cfg = json.load(open(sys.argv[1], encoding='utf-8')); OUT = sys.argv[2]
for d in ('p', 'full'):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
E = html.escape
THEMES = {
    'bogdan': dict(acc='#c8121a', accd='#ff4a50', bg='#f6f4f3', bgd='#0a0a0a', card='#fff', cardd='#161616'),
    'mpk': dict(acc='#c9690a', accd='#F28C1E', bg='#f3f2f0', bgd='#121212', card='#fff', cardd='#1C1C1C'),
}
T = THEMES.get(cfg.get('theme', 'bogdan'), THEMES['bogdan'])
files = []
VID = ('.mp4', '.mov', '.webm')


def slug(s):
    return ''.join(ch if ch.isalnum() or ch in '-_' else '-' for ch in s)


def prep(src, base):
    ext = os.path.splitext(src)[1].lower()
    if ext in VID:
        full = f'full/{base}.mp4'; prev = f'p/{base}.mp4'
        if ext == '.mp4' and os.path.getsize(src) < 14e6:
            shutil.copy(src, os.path.join(OUT, full))
        else:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-c:v', 'libx264', '-crf', '24', '-preset', 'slow',
                            '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', os.path.join(OUT, full)], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'scale=-2:1280', '-c:v', 'libx264', '-crf', '27',
                        '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', os.path.join(OUT, prev)], check=True)
        kind = 'v'
    else:
        full = f'full/{base}{ext}'; prev = f'p/{base}.jpg'
        shutil.copy(src, os.path.join(OUT, full))
        im = Image.open(src).convert('RGB'); im.thumbnail((1080, 1920)); im.save(os.path.join(OUT, prev), quality=86)
        kind = 'i'
    files.extend([full, prev])
    return kind, full, prev


secs = ''
for si, s in enumerate(cfg['sections']):
    figs = []; lst = []
    for ii, it in enumerate(s['items']):
        base = slug(f"{s.get('zip', 's%d' % si)}-{ii + 1:02d}")
        kind, full, prev = prep(it['src'], base); lst.append(full)
        media = (f'<video src="{prev}" controls muted playsinline preload="metadata"></video>' if kind == 'v'
                 else f'<img src="{prev}" alt="{E(it.get("label", ""))}" loading="lazy">')
        note = f' · {E(it["note"])}' if it.get('note') else ''
        figs.append(f'<figure>{media}<figcaption>{E(it.get("label", ""))}{note} '
                    f'<button class="sv" data-f="{full}">Зберегти</button></figcaption></figure>')
    z = s.get('zip')
    zipb = (f'<button class="sv zip" data-f="zip/{z}.zip" data-list="{",".join(lst)}">Зберегти все (ZIP)</button>'
            if z and len(lst) > 1 else '')
    cap = ''
    if s.get('caption'):
        cap = (f'<div class="cap" id="c{si}">{E(s["caption"])}</div>'
               f'<button class="copy" data-i="{si}">Копіювати підпис</button>')
    note = f'<div class="note">{E(s["note"])}</div>' if s.get('note') else ''
    secs += (f'<section><div class="when">{E(s.get("when", ""))}</div><h2>{E(s["title"])}</h2>{note}'
             f'<div class="strip">{"".join(figs)}</div>{zipb}{cap}</section>')

page = f'''<title>{E(cfg["title"])}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@400;500;600;700&display=swap">
<style>
:root{{--bg:{T["bg"]};--card:{T["card"]};--fg:#161616;--muted:#5f5f5f;--line:#dedcd8;--acc:{T["acc"]};--accfg:#fff}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--bg:{T["bgd"]};--card:{T["cardd"]};--fg:#f2f2f2;--muted:#A6A6A6;--line:#2E2E2E;--acc:{T["accd"]};--accfg:#111;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:{T["bgd"]};--card:{T["cardd"]};--fg:#f2f2f2;--muted:#A6A6A6;--line:#2E2E2E;--acc:{T["accd"]};--accfg:#111;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font-family:Montserrat,system-ui,sans-serif;margin:0;padding:28px 16px 60px}}
.wrap{{max-width:1100px;margin:0 auto}}
h1{{font-family:Oswald,sans-serif;text-transform:uppercase;font-size:clamp(28px,6vw,44px);margin:0;text-wrap:balance}}
.lead{{color:var(--muted);line-height:1.5;margin:.6em 0 1.6em}}
section{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px;margin-bottom:22px;min-width:0}}
.when{{font-weight:700;color:var(--acc);font-size:14px;letter-spacing:.06em;text-transform:uppercase}}
h2{{font-family:Oswald,sans-serif;font-size:26px;margin:.25em 0 .5em}}
.note{{border-left:4px solid var(--acc);padding:10px 14px;margin:8px 0 14px;font-size:14px;line-height:1.5}}
.strip{{display:flex;gap:10px;overflow-x:auto;padding-bottom:8px;scroll-snap-type:x mandatory}}
.strip figure{{margin:0;flex:0 0 min(280px,76vw);scroll-snap-align:start}}
.strip img,.strip video{{width:100%;display:block;border-radius:8px;background:#000}}
figcaption{{font-size:12px;color:var(--muted);margin-top:6px;line-height:1.5}}
.cap{{white-space:pre-wrap;font-size:14px;line-height:1.55;background:var(--bg);border-radius:10px;padding:14px;margin-top:12px;overflow-wrap:anywhere}}
.copy,.sv.zip{{font:600 14px Montserrat,sans-serif;background:var(--acc);color:var(--accfg);border:0;border-radius:999px;padding:9px 16px;cursor:pointer;margin:10px 10px 0 0}}
.sv{{font:600 12px Montserrat,sans-serif;background:transparent;color:var(--acc);border:1.5px solid var(--acc);border-radius:999px;padding:5px 12px;cursor:pointer;margin-left:6px}}
.sv[disabled]{{opacity:.5;cursor:wait}}
.sv:focus-visible,.copy:focus-visible{{outline:3px solid var(--fg);outline-offset:2px}}
</style>
<div class="wrap"><h1>{E(cfg.get("h1", cfg["title"]))}</h1>
<p class="lead">{E(cfg.get("lead", ""))} Кнопки «Зберегти» скачують оригінали в повній якості, «Зберегти все» — архівом ZIP.</p>
{secs}</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<script>
document.addEventListener('click',async e=>{{const b=e.target.closest('.copy');if(!b)return;const el=document.getElementById('c'+b.dataset.i);
try{{await navigator.clipboard.writeText(el.innerText);b.textContent='Скопійовано'}}catch(err){{const r=document.createRange();r.selectNodeContents(el);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Виділено — Ctrl+C'}}
setTimeout(()=>b.textContent='Копіювати підпис',1800)}});
(async()=>{{let dl=null;try{{dl=await claude.use("downloads")}}catch(e){{}}
if(!dl){{document.querySelectorAll('.sv').forEach(b=>b.style.display='none');const p=document.querySelector('.lead');if(p)p.append(' Збереження недоступне в цьому вікні — відкрийте сторінку на claude.ai у браузері.');return}}
document.addEventListener('click',async e=>{{const b=e.target.closest('.sv');if(!b||b.disabled)return;const f=b.dataset.f,old=b.textContent;b.disabled=true;b.textContent='Готую…';
try{{let blob;if(b.dataset.list){{if(!window.JSZip)throw{{code:'fetch'}};const z=new JSZip();for(const p of b.dataset.list.split(',')){{const r=await fetch(p);if(!r.ok)throw{{code:'fetch'}};z.file(p.split('/').pop(),await r.blob())}}blob=await z.generateAsync({{type:'blob',compression:'STORE'}})}}
else{{const r=await fetch(f);if(!r.ok)throw{{code:'fetch'}};blob=await r.blob()}}
await dl.save({{filename:f.split('/').pop(),data:blob}});b.textContent='Збережено ✓'}}
catch(err){{const c=err&&err.code;b.textContent=c==='declined'?old:c==='rate_limited'?'Зачекайте і повторіть':c==='host_unavailable'?'Відкрийте в браузері':'Не вдалося — повторіть'}}
finally{{b.disabled=false;setTimeout(()=>{{b.textContent=old}},2500)}}}});}})();
</script>'''
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(page)
json.dump({f: f for f in files}, open(os.path.join(OUT, 'files.json'), 'w'), ensure_ascii=False)
tot = sum(os.path.getsize(os.path.join(OUT, f)) for f in files) / 1e6
print(f'{len(files)} files, {tot:.1f} MB -> {OUT}/index.html')
