const {chromium}=require('playwright');
(async()=>{const d=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:2000}});
await p.goto('file://'+d+'/k.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const id of ['p45','s916','t45','t916'])await p.locator('#'+id).screenshot({path:d+'/'+id+'.png'});await b.close()})();
