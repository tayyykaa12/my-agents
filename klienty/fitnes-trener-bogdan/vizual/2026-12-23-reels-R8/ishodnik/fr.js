const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const t of process.argv.slice(3)){await p.evaluate(t=>setT(t),+t);await p.locator('#v').screenshot({path:'f'+t+'.png'});}await b.close()})()
