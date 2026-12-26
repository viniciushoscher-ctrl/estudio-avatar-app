// node motor.js PARTE TOTAL: fotografa só o celular (transparente) para cada plano "motor" de shots.json, em fr/m{id}_{k}.png + fr/m{id}.json
const {chromium}=require('playwright'),fs=require('fs');const [pa,tot]=process.argv.slice(2).map(Number),so=process.argv[4]?process.argv[4].split(',').map(Number):null;
const M='/home/user/estudio-avatar-app/walt/motor-iphone/';
(async()=>{const L=JSON.parse(fs.readFileSync('shots.json')).filter(s=>s.tipo==='motor').filter((s,i)=>so?so.includes(s.id):i%tot===pa),D=JSON.parse(fs.readFileSync('eventos.json'));fs.mkdirSync('fr',{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1300,height:2660}});await p.goto('file://'+M+'palco.html');
await p.addStyleTag({content:`html,body{background:transparent!important;width:1300px!important;height:2660px!important}#stage{background:none!important}#stage:after,#pill,.card,#cards,#stamp{display:none!important}
#phone{left:39px!important;top:38px!important;margin:0!important;box-shadow:none!important;background:linear-gradient(120deg,#8d8a86,#d9d6d1 6%,#77746f 14%,#4b4946 50%,#8a8782 88%,#d3d0cb 95%,#6d6a66)!important}
#phone:before{content:'';position:absolute;inset:9px;border-radius:182px;background:#050505}.bt_{position:absolute;background:linear-gradient(90deg,#55524e,#a8a49e);width:12px;border-radius:5px}`});
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(700);await p.evaluate(e=>window.iniciar(e),D);await p.evaluate(()=>window.imagens());
await p.evaluate(()=>{const f=document.getElementById('phone');for(const [l,r,t,h] of [[-10,null,540,180],[-10,null,780,180],[null,-10,660,290]]){const d=document.createElement('div');d.className='bt_';if(l!==null)d.style.left=l+'px';else d.style.right=r+'px';d.style.top=t+'px';d.style.height=h+'px';f.prepend(d)}f.style.transform='none'});
for(const s of L){const N=Math.round((s.fim-s.ini)*25),K=`fr/m${Math.round(s.ini*25)}_${N}`;if(fs.existsSync(K+'.json'))continue;let h0='',m=[],ys=[],k=-1;
 for(let i=0;i<N;i++){const r=await p.evaluate(t=>{const f=document.getElementById('phone');f.style.transform='none';window.render(t);f.style.transform='none';f.style.visibility='visible';const h=document.getElementById('hl'),a=document.getElementById('tap');let y=null;if(h.style.display==='block'){h.style.opacity='.95';y=parseFloat(h.style.top)+parseFloat(h.style.height)/2}else if(a.style.display==='block'){y=parseFloat(a.style.top)}
   if(a.style.display==='block'){a.style.opacity=Math.round(a.style.opacity*3)/3}const x=f.innerHTML;let q=5381;for(let i=0;i<x.length;i++)q=(q*33^x.charCodeAt(i))|0;return [q+':'+x.length,y]},s.ini+i/25);
  if(r[0]!==h0){k++;await p.screenshot({path:`${K}_${k}.png`,omitBackground:true});h0=r[0]}m.push(k);ys.push(r[1])}
 fs.writeFileSync(K+'.json',JSON.stringify({m,ys}));console.log(s.id,N,k+1)}
await b.close()})()
