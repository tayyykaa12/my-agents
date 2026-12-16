const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto('file://' + __dirname + '/chek-list-vaga.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: __dirname + '/chek-list-chomu-vaga-stoyit.pdf', width: '1080px', height: '1350px', printBackground: true, margin: {top:0,right:0,bottom:0,left:0} });
  const pgs = await p.$$('.pg');
  const ov = await p.evaluate(() => [...document.querySelectorAll('.pg')].map((s,i)=>{const f=s.querySelector('.foot').getBoundingClientRect().top;let m=0;s.querySelectorAll('.list,.cards,.next,.cv').forEach(x=>{m=Math.max(m,x.getBoundingClientRect().bottom)});return [i+1, Math.round(f-m)]}));
  console.log('gap to footer', JSON.stringify(ov));
  for (let i = 0; i < pgs.length; i++) await pgs[i].screenshot({ path: __dirname + `/storinka-${i+1}.png` });
  await b.close();
})();
