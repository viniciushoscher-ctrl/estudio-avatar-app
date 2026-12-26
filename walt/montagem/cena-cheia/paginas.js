// node paginas.js paginas.json pasta: fotografa cada página {nome: html} em 3840x2160 (telas de TV e outras em tela cheia)
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const P=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch(),p=await b.newPage({viewport:{width:3840,height:2160}});
for(const n in P){fs.writeFileSync('_pg.html',P[n]);await p.goto('file://'+process.cwd()+'/_pg.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${process.argv[3]}/${n}.png`})}await b.close()})()
