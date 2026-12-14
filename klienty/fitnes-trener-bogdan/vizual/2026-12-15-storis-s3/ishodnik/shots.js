// node shots.js page.html outprefix  -> outprefix-1.png ... for each .s
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);
const ss=await p.locator('.s').all();for(let i=0;i<ss.length;i++){await ss[i].screenshot({omitBackground:true,path:process.argv[3]+'-'+(i+1)+'.png'});}await b.close()})()
