const { chromium } = require('playwright');const fs=require('fs');
(async()=>{const d=process.argv[2];const ids=JSON.parse(fs.readFileSync(d+'/ids.json'));const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1350}});await p.goto('file://'+d+'/k.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1500);
for(const id of ids){const [c,i]=id.split('_');fs.mkdirSync(d+'/out/'+c,{recursive:true});await p.locator('[id="'+id+'"]').screenshot({path:`${d}/out/${c}/slajd-${i}.png`});}
await b.close();})();
