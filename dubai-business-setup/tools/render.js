// node tools/render.js <dir> all | <t1,t2,...>   Renders comp.html to out/ (all frames) or prev/ (given seconds).
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');(async()=>{const d=path.resolve(process.argv[2]),all=process.argv[3]==='all',W=4,N=900;
const br={};for(const n of fs.readdirSync(d+'/br'))br[n]=fs.readdirSync(d+'/br/'+n).length;
fs.writeFileSync(d+'/page.html',fs.readFileSync(d+'/comp.html','utf8').replace('__BR__',JSON.stringify(br)));
const list=all?[...Array(N).keys()]:process.argv[3].split(',').map(x=>Math.round(x*30)),out=d+(all?'/out/':'/prev/');fs.mkdirSync(out,{recursive:true});let n=0;
await Promise.all([...Array(W)].map(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error('ERR',e.message);process.exitCode=1});await p.goto('file://'+d+'/page.html');
while(n<list.length){const k=n++,f=list[k];await p.evaluate(f=>render(f),f);await p.screenshot({path:out+String(all?f:k).padStart(4,'0')+'.jpg',type:'jpeg',quality:95})}await b.close()}))})()
