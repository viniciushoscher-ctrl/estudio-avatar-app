// node quadros_l.js amNN : letreiros, placar, listas e celulares com botões acesos -> amNN/fr/*.png
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const D=process.argv[2]+'/',L=JSON.parse(fs.readFileSync(D+'shots.json')),C=JSON.parse(fs.readFileSync(D+'visual.json')),F=D+'fr/';fs.mkdirSync(F,{recursive:true});
const b=await chromium.launch(),g=await b.newPage({viewport:{width:3840,height:2160}}),h=await b.newPage({viewport:{width:1400,height:2664}});await g.goto('file://'+__dirname+'/graf.html');await h.goto('file://'+__dirname+'/hw.html');await g.evaluate(()=>document.fonts.ready);
const f=async(o,n)=>{await g.evaluate(o=>G(o),{cor:C.cor,...o});await g.screenshot({path:F+n+'.png',omitBackground:true})};
for(const s of L){const pos=s.pos||(s.tipo==='fone'||s.tipo==='capa'?'dir':s.tipo==='hw'?(['cima','baixo','acao','esquerda'].includes(s.est)?'esq':'dir'):'be');
 for(let i=0;i<s.txt.length;i++)await f({k:'t',pos,html:s.txt[i].html},`t${s.id}_${i}`);
 if(s.licao)await f({k:'l',n:s.licao,tit:s.tit,rot:C.rotulo},`l${s.id}`);if(s.item)await f({k:'i',n:s.item,it:C.lista[s.item-1]},`i${s.id}`);
 if(s.passos)for(let n=0;n<s.passos.itens.length;n++)await f({k:'s',itens:s.passos.itens,n},`s${s.id}_${n}`);
 if(s.duelo)for(const q of [0,1])await f({k:'d',de:C.duelo,v:q?s.duelo:(s.duelo0||s.duelo)},`p${s.id}_${q}`);else if(s.tipo==='placar')for(const q of [0,1])await f({k:'p',tot:C.total,n:q?s.k:Math.max(0,s.anterior),al:s.k===0&&/19/.test(s.tit||'')?C.total:0,tit:s.tit||(s.k===C.total?`All <b>${C.total}</b>. You did it!`:`<b>${s.k}</b> down, ${C.total-s.k} to go`)},`p${s.id}_${q}`);
 if(s.tipo==='lista')await f({k:'li',tit:C.titulo_lista,itens:C.lista},`li`);
 if(s.tipo==='hw')for(const q of [0,1]){await h.evaluate(([e,q,t])=>H(e,q,t),[s.est,q,'file://'+D+'tela_hw.png']);await h.waitForTimeout(60);await h.screenshot({path:`${F}h_${s.est}_${q}.png`,omitBackground:true})}}
await b.close();console.log('ok',L.length)})()
