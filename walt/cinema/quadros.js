const {chromium}=require('playwright'),fs=require('fs');(async()=>{const L=JSON.parse(fs.readFileSync('/tmp/am/shots.json')),so=process.argv[2]?process.argv[2].split(',').map(Number):null,D='/tmp/am/fr/';fs.mkdirSync(D,{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1300,height:2660}}),g=await b.newPage({viewport:{width:3840,height:2160}});await p.goto('file:///tmp/am/fone/fone.html');await g.goto('file:///tmp/am/fone/graf.html');for(const x of [p,g]){await x.evaluate(()=>document.fonts.ready)}await p.waitForTimeout(500);
for(const s of L){if(so&&!so.includes(s.id))continue;
 for(let i=0;i<(s.txt||[]).length;i++){await g.evaluate(o=>G(o),{k:'t',...s.txt[i]});await g.screenshot({path:`${D}t${s.id}_${i}.png`,omitBackground:true})}
 if(s.tipo==='placar'){for(let n=0;n<=s.passo.length;n++){await g.evaluate(o=>G(o),{k:'p',tit:s.tit,n});await g.screenshot({path:`${D}p${s.id}_${n}.png`,omitBackground:true})}}
 if(s.tipo==='fone'){const N=Math.round((s.fim-s.ini)*25);let h0='',m=[],k=-1;for(let i=0;i<N;i++){const h=await p.evaluate(([o,t])=>{R(o,t);return document.body.innerHTML},[s.tela,i/25]);if(h!==h0){k++;await p.screenshot({path:`${D}f${s.id}_${k}.png`,omitBackground:true});h0=h}m.push(k)}fs.writeFileSync(`${D}f${s.id}.json`,JSON.stringify(m));console.log(s.id,s.tela.tela,N,k+1)}}
await b.close()})()
