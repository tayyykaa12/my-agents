import re,html
NAMES={1:'Продукти й великі порції',2:'Магазин і гроші',3:'Добавки й аналізи',4:'Тренування та вік'}
CSS="""<style>body{font:16px/1.5 system-ui,sans-serif;background:#111;color:#eee;margin:0;padding:16px;max-width:680px;margin-inline:auto}
h1{font-size:22px}details{background:#1c1c1c;border-radius:12px;margin:10px 0;padding:0 14px}summary{cursor:pointer;padding:12px 0;font-weight:600}
.p{white-space:pre-wrap;background:#262626;border-radius:10px;padding:12px;margin:0 0 6px}button{background:#e11d2a;color:#fff;border:0;border-radius:8px;padding:8px 14px;font-size:14px;cursor:pointer;margin-bottom:16px}
small{color:#999;font-weight:400}</style>"""
JS="""<script>document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;const t=b.previousElementSibling.textContent;
try{await navigator.clipboard.writeText(t)}catch(_){const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();document.execCommand('copy');a.remove()}
const o=b.textContent;b.textContent='Скопійовано ✓';b.style.background='#2e7d32';setTimeout(()=>{b.textContent=o;b.style.background=''},1500)})</script>"""
for n,name in NAMES.items():
    s=open(f'paket-{n}.md').read();br=re.split(r'^## (\d+)\s*$',s,flags=re.M)[1:]
    out=f'<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Threads {n}: {name}</title>{CSS}</head><body><h1>Threads · пакет {n}: {name}</h1><p>30 гілок. Копіюйте частини по черзі: перша — пост, далі відповіді на нього.</p>'
    for i in range(0,len(br),2):
        parts=[p.strip() for p in re.split(r'^### \d+/\d+\s*$',br[i+1],flags=re.M)[1:]]
        hook=parts[0].split('\n')[0]
        out+=f'<details><summary>{br[i]}. {html.escape(hook)} <small>{sum(map(len,parts))} знаків</small></summary>'
        for k,p in enumerate(parts,1):
            out+=f'<div class="p">{html.escape(p)}</div><button>Копіювати {k}/{len(parts)}</button>'
        out+='</details>'
    open(f'/home/user/my-agents/klienty/fitnes-trener-bogdan/teksty/2027-01-02-threads-120/paket-{n}.html','w').write(out+JS+'</body></html>')
