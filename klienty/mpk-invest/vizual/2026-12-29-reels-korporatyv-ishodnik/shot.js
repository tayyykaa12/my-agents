const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:4000}});
await p.goto('file://'+process.cwd()+'/t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const id of ['hook','fin'])await p.locator('#'+id).screenshot({path:id+'.png',omitBackground:true});await b.close()})()
