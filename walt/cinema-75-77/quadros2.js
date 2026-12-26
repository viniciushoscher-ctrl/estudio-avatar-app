// node quadros2.js PASTA [ids] [parte/total]: telas do iPhone (fone.html e palco.html), letreiros e quadros gráficos em PNG
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const WD=process.argv[2]+'/',L=JSON.parse(fs.readFileSync(WD+'shots.json')),so=process.argv[3]&&process.argv[3]!=='-'?process.argv[3].split(',').map(Number):null,[pa,pt]=(process.argv[4]||'0/1').split('/').map(Number),D=WD+'fr/';fs.mkdirSync(D,{recursive:true});
const b=await chromium.launch(),MI='file:///home/user/prod/walt/motor-iphone/',p=await b.newPage({viewport:{width:1300,height:2660}}),g=await b.newPage({viewport:{width:3840,height:2160}});
await p.goto('file:///home/user/cine/fone/fone.html');await g.goto('file:///home/user/cine/fone/graf.html');for(const x of [p,g])await x.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);let q=null;
if(L.some(s=>s.palco)){q=await b.newPage({viewport:{width:1300,height:2660}});await q.goto(MI+'palco.html');await q.evaluate(()=>document.fonts.ready);await q.addStyleTag({content:'html,body{background:transparent!important;width:1300px!important;height:2660px!important}#stage{background:transparent!important}#stage:after,#pill,#cards,#stamp{display:none!important}#phone{transform:none!important;left:650px!important;top:1330px!important;visibility:visible!important;box-shadow:0 0 0 4px #0c0c0d inset!important}'});
 const ev=JSON.parse(fs.readFileSync(WD+'eventos.json'));ev.eventos=ev.eventos.filter(e=>!['card','reveal','stamp'].includes(e.op));await q.evaluate(e=>window.iniciar(e),ev);await q.waitForTimeout(1500)}
if(fs.existsSync(WD+'cor.txt')){const c=fs.readFileSync(WD+'cor.txt','utf8').trim();await g.evaluate(c=>document.documentElement.style.setProperty('--a',c),c)}

for(const s of L){if(so&&!so.includes(s.id))continue;if(s.id%pt!==pa)continue;
 for(let i=0;i<(s.txt||[]).length;i++){await g.evaluate(o=>G(o),{k:'t',...s.txt[i]});await g.screenshot({path:`${D}t${s.id}_${i}.png`,omitBackground:true})}
 if(s.tipo==='graf')for(let n=0;n<s.est.length;n++){await g.evaluate(o=>G(o),s.est[n][1]);await g.evaluate(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))));await g.screenshot({path:`${D}g${s.id}_${n}.png`,omitBackground:true})}
 if(s.tipo==='fone'){const N=Math.round((s.fim-s.ini)*25);let h0='',m=[],ys=[],k=-1;for(let i=0;i<N;i++){let h,y=null;
  if(s.palco){[h,y]=await q.evaluate(t=>{window.render(t);const e=document.querySelector('#hl'),a=document.querySelector('#tap');let y=null;for(const x of [e,a])if(y===null&&x.style.display!=='none'){const r=x.getBoundingClientRect();y=r.top+r.height/2}const o=e.style.opacity;if(o)e.style.opacity=1;return [document.querySelector('#phone').innerHTML,y]},s.ini+i/25)}
  else h=await p.evaluate(([o,t])=>{R(o,t);return document.body.innerHTML},[s.tela,i/25+(s.toff||0)]);
  if(h!==h0&&!s.palco&&(s.tela.tela==='cam'||/<img/.test(s.tela.html||'')))await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode().catch(()=>0))));
  if(h!==h0){k++;await (s.palco?q:p).screenshot({path:`${D}f${s.id}_${k}.png`,omitBackground:true});h0=h}m.push(k);ys.push(y)}
  fs.writeFileSync(`${D}f${s.id}.json`,JSON.stringify(m));fs.writeFileSync(`${D}y${s.id}.json`,JSON.stringify(ys))}}
await b.close();console.log('quadros ok',pa)})()
