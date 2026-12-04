const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + __dirname + '/samoperevirka.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: __dirname + '/samoperevirka.pdf', format: 'A4', printBackground: true, margin: {top:0,right:0,bottom:0,left:0} });
  await b.close();
})();
