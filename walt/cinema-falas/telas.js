// [IDS=3,8] node telas.js TRAB eventos.json parte partes (IDS refaz só essas cenas)  -> fr/: letreiros, placares, caminhos e telas do iPhone (PNG com transparência)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),crypto=require('crypto');(async()=>{
const [TR,EVA,pA,nA]=process.argv.slice(2),pt=+pA,np=+nA,D=TR+'/fr/';fs.mkdirSync(D,{recursive:true});
const L=JSON.parse(fs.readFileSync(TR+'/shots.json')).filter((s,i)=>i%np===pt&&(!process.env.IDS||process.env.IDS.split(',').includes(''+s.id))),ev=JSON.parse(fs.readFileSync(EVA));
ev.eventos=ev.eventos.filter(e=>!['card','reveal','stamp','pill','crumb','focus'].includes(e.op));ev.liso=1;ev.fundo=null;
const b=await chromium.launch(),g=await b.newPage({viewport:{width:3840,height:2160}}),p=await b.newPage({viewport:{width:1300,height:2660}});
await g.goto('file://'+path.resolve(__dirname,'graf.html'));await p.goto('file://'+path.resolve(__dirname,'../motor-iphone/palco.html'));
for(const x of [g,p])await x.evaluate(()=>document.fonts.ready);await p.evaluate(e=>window.iniciar(e),ev);await p.evaluate(()=>window.imagens());
await p.addStyleTag({content:`html,body{width:1300px!important;height:2660px!important;background:transparent!important}#stage{background:none!important}#stage:after,.card,#pill{display:none!important}
#phone{transform:none!important;left:39px!important;top:38px!important;margin:0!important;visibility:visible!important;box-shadow:0 0 0 4px #0c0c0d inset!important}`});await p.waitForTimeout(500);
const ch=await b.newPage({viewport:{width:1300,height:2660}});await ch.goto('file://'+path.resolve(__dirname,'chat.html'));await ch.evaluate(()=>document.fonts.ready);
const h8=s=>crypto.createHash('md5').update(s).digest('hex').slice(0,16);
const graf=async o=>{const f=D+'g'+h8(JSON.stringify(o))+'.png';if(!fs.existsSync(f)){await g.evaluate(o=>G(o),o);await g.screenshot({path:f,omitBackground:true})}return path.basename(f)};
const R={};let novas=0;
for(const s of L){const r=R[s.id]={txt:[]};
 for(const x of s.txt||[])r.txt.push(await graf({k:'t',html:x.html,pos:x.pos}));
 if(s.tipo==='placar'){r.est=[];for(const n of s.n0?[s.n0-1,s.n0]:[0])r.est.push(await graf({k:'p',v:2,tit:s.tit,itens:s.itens,n}))}
 if(s.tipo==='trilha'){r.est=[];for(let n=0;n<=s.itens.length;n++)r.est.push(await graf({k:'r',tit:s.tit||'',itens:s.itens,n}))}
 if(s.tipo==='fone'&&(s.chat||s.saldo)){const N=Math.round((s.fim-s.ini)*25);r.q=[];r.alvo=[];let k=-1,f,y;
  for(let i=0;i<N;i++){const n=s.chat?s.passo.filter(x=>i/25>=x).length:0;if(n!==k){k=n;const o=s.chat?[s.nome,s.chat.slice(0,n)]:s.saldo;f='f'+h8(JSON.stringify(o))+'.png';y=await ch.evaluate(([c,o])=>c?C(...o):X(...o),[!!s.chat,o]);if(!fs.existsSync(D+f)){await ch.screenshot({path:D+f,omitBackground:true});novas++}}r.q.push(f);r.alvo.push(y?[600,Math.round(y)]:null)}}
 else if(s.tipo==='fone'){const N=Math.round((s.fim-s.ini)*25);r.q=[];r.alvo=[];
  for(let i=0;i<N;i++){const [h,a]=await p.evaluate(t=>{window.render(t);const h=document.getElementById('hl'),q=document.getElementById('tap');h.style.opacity=1;
    const c=e=>e.style.display!=='none'?[parseFloat(e.style.left)+(parseFloat(e.style.width)||0)/2,parseFloat(e.style.top)+(parseFloat(e.style.height)||0)/2]:null;return [document.body.innerHTML,c(h)||c(q)]},s.ini+i/25);
   const f='f'+h8(h)+'.png';if(!fs.existsSync(D+f)){await p.screenshot({path:D+f,omitBackground:true});novas++}r.q.push(f);r.alvo.push(a&&a.map(Math.round))}}}
const ga=`${TR}/graf${pt}.json`;fs.writeFileSync(ga,JSON.stringify(process.env.IDS?Object.assign(JSON.parse(fs.readFileSync(ga)),R):R));console.log(pt,L.length,'cenas',novas,'telas novas');await b.close()})()
