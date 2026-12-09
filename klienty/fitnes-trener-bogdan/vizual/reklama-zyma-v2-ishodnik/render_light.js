const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const d=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:2000}});
await p.goto('file://'+d+'/kl.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const id of JSON.parse(fs.readFileSync(d+'/idsl.json'))){await p.locator('#'+id).screenshot({path:d+'/'+id+'.png'})}
await b.close()})();
