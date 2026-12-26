// relógio de parede do posto marcando 4:26 (pump_clock)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2304,height:1312}});
const X=1300,Y=600,pt=(a,r)=>[X+r*Math.sin(a*Math.PI/180),Y-r*Math.cos(a*Math.PI/180)],mao=(a,r,w,c,t)=>{const[x,y]=pt(a,r),[u,v]=pt(a+180,t);return `<line x1="${u}" y1="${v}" x2="${x}" y2="${y}" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`};
let m='';for(let i=0;i<60;i++){const[a,c]=pt(i*6,412),[d,e]=pt(i*6,i%5?388:362);m+=`<line x1="${a}" y1="${c}" x2="${d}" y2="${e}" stroke="#23211d" stroke-width="${i%5?6:15}"/>`}
for(let i=1;i<=12;i++){const[x,y]=pt(i*30,292);m+=`<text x="${x}" y="${y+36}">${i}</text>`}
await p.setContent(`<body style="margin:0"><svg width="2304" height="1312"><defs>
<linearGradient id="w" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6e6bd"/><stop offset=".55" stop-color="#e6cf98"/><stop offset="1" stop-color="#b99a62"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2553c"/><stop offset=".5" stop-color="#a42e1d"/><stop offset="1" stop-color="#5e150c"/></linearGradient>
<radialGradient id="f" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#e3d7ba"/></radialGradient>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".38" stop-color="#fff" stop-opacity=".08"/><stop offset=".39" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="s" x="-30%" y="-30%" width="170%" height="170%"><feDropShadow dx="46" dy="60" stdDeviation="34" flood-color="#3a2508" flood-opacity=".6"/></filter><filter id="h"><feDropShadow dx="8" dy="12" stdDeviation="6" flood-opacity=".4"/></filter>
<filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .28 0"/></filter><filter id="b"><feGaussianBlur stdDeviation="40"/></filter></defs>
<rect width="2304" height="1312" fill="url(#w)"/><g opacity=".5" filter="url(#b)"><path d="M-100 0L700 0L200 1400L-100 1400z" fill="#fff3cf"/><path d="M900 0L1150 0L650 1400L400 1400z" fill="#fff3cf"/></g>
<rect y="1090" width="2304" height="222" fill="#2f7d79"/><rect y="1074" width="2304" height="20" fill="#b8402e"/>
<circle cx="${X}" cy="${Y}" r="490" fill="url(#k)" filter="url(#s)"/><circle cx="${X}" cy="${Y}" r="438" fill="#4c120a"/><circle cx="${X}" cy="${Y}" r="428" fill="url(#f)"/>
<g font-family="Futura,Jost,'Inter Display',Arial" font-weight="700" font-size="104" fill="#23211d" text-anchor="middle">${m}</g>
<g filter="url(#h)">${mao(133,215,30,'#23211d',50)}${mao(156,345,20,'#23211d',60)}${mao(40,360,7,'#c0341f',80)}</g><circle cx="${X}" cy="${Y}" r="26" fill="#c0341f"/>
<circle cx="${X}" cy="${Y}" r="428" fill="url(#g)"/><rect width="2304" height="1312" filter="url(#n)" opacity=".45"/></svg>`);
await p.screenshot({path:'img/pump_clock.novo.png'});await b.close()})();
