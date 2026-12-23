// fotos das telas de teste
const {chromium}=require('playwright'),fs=require('fs');const M='/home/user/estudio-avatar-app/walt/motor-iphone/';
(async()=>{const D=JSON.parse(fs.readFileSync('eventos.json')),X=Object.keys(JSON.parse(fs.readFileSync('telas_extra.json')));const b=await chromium.launch(),p=await b.newPage({viewport:{width:1300,height:2660}});p.on('pageerror',e=>console.log(e.message));await p.goto('file://'+M+'palco.html');
await p.addStyleTag({content:`html,body{background:transparent!important}#stage{background:none!important}#stage:after,#pill,.card,#cards,#stamp{display:none!important}#phone{left:39px!important;top:38px!important;margin:0!important;transform:none!important}`});
await p.evaluate(()=>document.fonts.ready);D.eventos=X.map((s,i)=>({t:i,op:'show',s}));await p.evaluate(e=>window.iniciar(e),D);await p.evaluate(()=>window.imagens());fs.mkdirSync('/tmp/vt',{recursive:true});
for(let i=0;i<X.length;i++){await p.evaluate(t=>{const f=document.getElementById('phone');window.render(t);f.style.transform='none';f.style.visibility='visible'},i+.9);await p.screenshot({path:`/tmp/vt/${String(i).padStart(2,'0')}-${X[i]}.jpg`,quality:70,type:'jpeg'})}
await b.close();console.log(X.length)})()
