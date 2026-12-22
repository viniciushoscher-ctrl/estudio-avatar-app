// node quadros.js [ids]: letreiros, cartas e telas especiais (fone.html) em fr/
const {chromium}=require('playwright'),fs=require('fs'),D='fr/',NU=__dirname+'/';(async()=>{const L=JSON.parse(fs.readFileSync('shots.json')),so=process.argv[2]?process.argv[2].split(',').map(Number):null;fs.mkdirSync(D,{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1300,height:2660}}),g=await b.newPage({viewport:{width:3840,height:2160}});await p.goto('file://'+NU+'fone.html');await g.goto('file://'+NU+'graf.html');for(const x of [p,g])await x.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const feito={};
for(const s of L){if(so&&!so.includes(s.id))continue;
 const foto=async(o,out)=>{const k=JSON.stringify(o);if(feito[k]){fs.copyFileSync(feito[k],out);return}await g.evaluate(o=>G(o),o);await g.evaluate(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))));await g.screenshot({path:out,omitBackground:true});feito[k]=out};
 for(let i=0;i<(s.txt||[]).length;i++){const {at,...r}=s.txt[i];await foto({k:'t',...r},`${D}t${s.id}_${i}.png`)}
 if(s.tipo==='carta')await foto(s.g,`${D}c${s.id}.png`);
 if(s.tipo==='fone'){const N=Math.round((s.fim-s.ini)*25);let h0='',m=[],k=-1;for(let i=0;i<N;i++){const h=await p.evaluate(([o,t])=>{R(o,t);return document.body.innerHTML},[s.tela,i/25]);if(h!==h0){k++;await p.screenshot({path:`${D}f${s.id}_${k}.png`,omitBackground:true});h0=h}m.push(k)}fs.writeFileSync(`${D}f${s.id}.json`,JSON.stringify(m))}}
await b.close();console.log('ok')})()
