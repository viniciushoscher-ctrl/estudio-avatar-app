// node dial117.js [nomes]: mostrador antigo da bomba. dial_X.png (parado) em img/ e dial_aN.mp4 (girando, 5 s, com o nome do galão) em seq/
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const so=process.argv.slice(2);
const T=['Which pump?','The two prices','The doors','The little slot','How you pay','The hold','The story about the screw','What’s in the hose','The helper','The click'],NO=['one','two','three','four','five','six','seven','eight','nine','ten'];
const HTML=`<meta charset=utf8><style>*{box-sizing:border-box;margin:0}body{width:3840px;height:2160px;overflow:hidden;font-family:'Inter Display';position:relative;background:radial-gradient(120% 120% at 30% 0,#c9402f,#8d2219 70%,#5d140f)}
.f{position:absolute;left:170px;right:170px;top:120px;height:1920px;border-radius:120px;background:linear-gradient(170deg,#f8efd8,#e9dcbc 60%,#d5c49c);border:22px solid #d9d5cb;box-shadow:0 0 0 10px #77706a,0 50px 120px #0009,inset 0 0 120px #a48a5555}
.cap .f{height:1270px}.w{position:absolute;display:flex;gap:14px;padding:30px;background:#15120f;border-radius:44px;border:14px solid #b9b3a7;box-shadow:inset 0 0 60px #000,0 8px 0 #fff8}
.d{position:relative;overflow:hidden;background:#f4eedd;border-radius:10px}.d.r{background:#c5311f}.d span{position:absolute;left:0;right:0;text-align:center;font-weight:800;color:#1b1713}.d.r span{color:#fff}
.d:after{content:'';position:absolute;inset:0;background:linear-gradient(#000c,#0000 26%,#fff2 48%,#0000 70%,#000c)}
.pt{align-self:flex-end;width:34px;height:34px;border-radius:50%;background:#f4eedd;margin:0 4px 34px}
.l{position:absolute;font-weight:800;color:#8d2219;letter-spacing:18px;text-align:right}.gl{position:absolute;inset:0;background:linear-gradient(115deg,#fff0 30%,#fff3 38%,#fff0 47%);pointer-events:none}
.c{position:absolute;left:190px;right:190px;top:1500px;color:#fff;text-shadow:0 8px 40px #0008}.c i{display:block;font:900 150px 'Inter Display';font-style:normal;color:#FFD21F;letter-spacing:12px;text-transform:uppercase}.c b{display:block;font-weight:900;font-size:300px;letter-spacing:-9px;line-height:1.1;white-space:nowrap}
.s{position:absolute;width:54px;height:54px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#a59f94 60%,#6f6a62)}</style><body></body><script>
const tam={a:[330,480,430],b:[190,270,240]};
function jan(id,x,y,n,dec,k){const [w,h,fs]=tam[k];let s='<div class=w style="left:'+x+'px;top:'+y+'px">';for(let i=n-1;i>=0;i--){s+='<div class="d '+(i<dec?'r':'')+'" id='+id+i+' style="width:'+w+'px;height:'+h+'px;font-size:'+fs+'px;line-height:'+h+'px"><span></span><span></span></div>';if(i===dec&&dec)s+='<div class=pt></div>'}return s+'</div>'}
function monta(cap){document.body.className=cap?'cap':'';const g=cap?0:330;document.body.innerHTML='<div class=f><div class=s style="left:50px;top:50px"></div><div class=s style="right:50px;top:50px"></div><div class=s style="left:50px;bottom:50px"></div><div class=s style="right:50px;bottom:50px"></div><div class=l style="left:180px;top:'+(270+g)+'px;font-size:120px;width:760px">THIS SALE<br>$</div>'+jan('s',1060,120+g,5,2,'a')+'<div class=l style="left:180px;top:'+(880+g)+'px;font-size:120px;width:1240px">GALLONS</div>'+jan('g',1530,780+g,5,3,'b')+'</div>'+(cap?'<div class=c><i>'+cap[0]+'</i><b>'+cap[1]+'</b></div>':'')+'<div class=gl></div>'}
function gira(id,v,n,k){const h=tam[k][1];let resto=v;for(let i=0;i<n;i++){const p=Math.pow(10,i),q=v/p;let d=Math.floor(q+1e-9),f=0;if(i===0)f=q-d;else{const ab=(v/Math.pow(10,i-1))/1%10;f=Math.max(0,ab-9)}const e=document.getElementById(id+i),a=e.children;a[0].textContent=((d%10)+10)%10;a[1].textContent=(d+1)%10;a[0].style.top=-f*h+'px';a[1].style.top=(1-f)*h+'px'}}
function val(sale,gal){gira('s',sale,5,'a');gira('g',gal,5,'b')}</script>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:3840,height:2160}});await p.setContent(HTML);await p.evaluate(()=>document.fonts.load("900 100px 'Inter Display'"));
const F={dial_0:[0,0],dial_zero:[0,0],dial_10:[2700,9000],dial_dez:[1000,3333],dial_30:[3000,10000],dial_168:[16820,56067],dial_1007:[1007,3357]};
for(const k in F){if(so.length&&!so.includes(k))continue;await p.evaluate(([v])=>{monta(null);val(...v)},[F[k]]);await p.screenshot({path:'img/'+k+'.png'})}
for(let n=1;n<=10;n++){const k='dial_a'+n;if(so.length&&!so.includes(k))continue;if(fs.existsSync('seq/'+k+'.mp4'))continue;
 await p.evaluate(c=>monta(c),['Gallon '+NO[n-1],T[n-1]]);
 const e=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','25','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','seq/'+k+'.t.mp4']);let buf;
 for(let i=0;i<125;i++){const t=Math.min(1,Math.max(0,(i-3)/40)),x=t<1?1-Math.pow(1-t,2.2):1,g=n-1+x;if(i<=45){await p.evaluate(([s,q,i])=>{val(s,q);const c=document.querySelector('.c');const o=Math.min(1,i/7);c.style.opacity=o;const h=c.querySelector('b');if(h.textContent.length>20)h.style.fontSize='262px';c.style.transform='translateY('+(1-o)*(1-o)*70+'px)'},[Math.round(g*3000)/10,g*1000,i]);buf=await p.screenshot({type:'jpeg',quality:93})}
  if(!e.stdin.write(buf))await new Promise(r=>e.stdin.once('drain',r))}
 e.stdin.end();await new Promise(r=>e.on('close',r));fs.renameSync('seq/'+k+'.t.mp4','seq/'+k+'.mp4');console.log(k)}
await b.close()})()
