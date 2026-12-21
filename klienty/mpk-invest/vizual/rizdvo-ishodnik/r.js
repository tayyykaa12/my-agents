const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/k.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
await p.locator('#r_1').screenshot({path:'post-rizdvo.png'});await b.close();})();
