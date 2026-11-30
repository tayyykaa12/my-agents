const { chromium } = require('playwright');
(async()=>{const d=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:2000}});
await p.goto('file://'+d+'/s.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1200);
for(const i of ['s1','s2','s3']) await p.locator('#'+i).screenshot({path:`${d}/out/storis-${i.slice(1)}.png`});await b.close();})();
