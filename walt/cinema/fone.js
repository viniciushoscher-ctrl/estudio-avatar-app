// Só o iPhone, sem fundo: node render_fone.js eventos.json intervalos.json dir parte partes
// intervalos: [[ini,fim],...] do relógio dos eventos a 25 q/s -> dir/f<md5>.jpg + dir/m<parte>.json {quadro: [md5, destaque, toque]}
const {chromium}=require('playwright'),{createHash}=require('crypto'),fs=require('fs'),path=require('path');
(async()=>{const [ev,iv,dir,pa,ps]=process.argv.slice(2);const E=JSON.parse(fs.readFileSync(ev)),IV=JSON.parse(fs.readFileSync(iv));fs.mkdirSync(dir,{recursive:true});
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1262,height:2624}});
await p.goto('file:///home/user/estudio-avatar-app/walt/motor-iphone/palco.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
E.liso=1;E.eventos=E.eventos.filter(e=>!['card','reveal','stamp','pill','crumb','focus'].includes(e.op));
await p.evaluate(e=>window.iniciar(e),E);await p.evaluate(()=>window.imagens());
await p.addStyleTag({content:'html,body{width:1262px!important;height:2624px!important}#stage{background:#000!important}#stage:after{display:none!important}#pill,#cards{display:none!important}#phone{left:20px!important;top:20px!important;margin:0!important;transform:none!important;box-shadow:0 0 0 4px #0c0c0d inset!important;visibility:visible!important}#hl{border-width:10px!important;opacity:1!important}'});
const S=new Set();let Q=[];for(const [a,z] of IV)for(let i=Math.round(a*25);i<Math.round(z*25);i++)S.add(i);Q=[...S].sort((a,b)=>a-b);const n=Math.ceil(Q.length/ps);Q=Q.slice(pa*n,(+pa+1)*n);
const M={};let novos=0,t0=Date.now();
for(let k=0;k<Q.length;k++){const r=await p.evaluate(t=>{window.render(t);const s=document.getElementById('screen').getBoundingClientRect(),g=i=>{const e=document.getElementById(i);if(getComputedStyle(e).display==='none')return null;const q=e.getBoundingClientRect();return [q.left,q.top,q.width,q.height].map(Math.round)};return [document.getElementById('phone').innerHTML,g('hl'),g('tap')]},Q[k]/25);
const h=createHash('md5').update(r[0]).digest('hex').slice(0,12),f=`${dir}/f${h}.jpg`;if(!fs.existsSync(f)){await p.screenshot({path:f,type:'jpeg',quality:92,clip:{x:20,y:20,width:1222,height:2584}});novos++}M[Q[k]]=[h,r[1],r[2]];if(k%1000==0)console.log(k,Q.length,novos,((Date.now()-t0)/1000).toFixed(0))}
fs.writeFileSync(`${dir}/m${pa}.json`,JSON.stringify(M));console.log('pronto',Q.length,novos,((Date.now()-t0)/1000).toFixed(0));await b.close()})()
