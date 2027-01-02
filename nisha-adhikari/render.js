// node render.js all | node render.js 1.5,20.2 (preview stills at those seconds)
const {chromium}=require('playwright'),fs=require('fs'),cp=require('child_process');(async()=>{const mode=process.argv[2],d=__dirname,T=fs.readFileSync(d+'/build/timing.json','utf8'),end=JSON.parse(T).end;
fs.writeFileSync(d+'/page.html',fs.readFileSync(d+'/comp.html','utf8').replace('__T__',T));
const all=mode==='all',N=Math.round(end*30),list=all?[...Array(N).keys()]:mode.split(',').map(x=>Math.round(x*30)),out=d+(all?'/build/fr/':'/build/prev/');fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});let n=0;
await Promise.all([...Array(4)].map(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+d+'/page.html');await p.evaluate(()=>ready);
while(n<list.length){const k=n++;await p.evaluate(f=>render(f),list[k]);await p.screenshot({path:out+String(k).padStart(4,'0')+'.jpg',type:'jpeg',quality:94})}await b.close()}));fs.unlinkSync(d+'/page.html')})()
