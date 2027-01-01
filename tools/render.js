const {chromium}=require('playwright'),fs=require('fs');(async()=>{const d=process.argv[2],mode=process.argv[3],W=4;
let br={};try{br=JSON.parse(fs.readFileSync(d+'/broll.json'))}catch{}
fs.writeFileSync(d+'/page.html',fs.readFileSync(d+'/comp.html','utf8').replace('__SEG__',fs.readFileSync(d+'/edl.json','utf8')).replace('__BR__',JSON.stringify(br)));
const N=Math.round(37.6*30);let list=mode==='all'?[...Array(N).keys()]:mode.split(',').map(x=>Math.round(x*30));const out=d+(mode==='all'?'/out/':'/prev/');fs.mkdirSync(out,{recursive:true});let n=0;
await Promise.all([...Array(W)].map(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+d+'/page.html');
while(n<list.length){const k=n++,f=list[k];await p.evaluate(f=>render(f),f);await p.screenshot({path:out+String(mode==='all'?f:k).padStart(4,'0')+'.jpg',type:'jpeg',quality:95})}await b.close()}))})()
