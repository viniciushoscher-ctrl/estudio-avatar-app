// leitor de aproximação com o símbolo das ondas (tap_symbol)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2304,height:1312}});
const arco=i=>{const r=70+i*88,a=38*Math.PI/180,x=930,y=640;return `<path d="M${x+r*Math.cos(a)} ${y-r*Math.sin(a)}A${r} ${r} 0 0 1 ${x+r*Math.cos(a)} ${y+r*Math.sin(a)}" fill="none" stroke="#f6f4ea" stroke-width="40" stroke-linecap="round"/>`};
await p.setContent(`<body style="margin:0"><svg width="2304" height="1312"><defs>
<linearGradient id="c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f7edcf"/><stop offset=".6" stop-color="#e9dab2"/><stop offset="1" stop-color="#c9b588"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#3b3f42"/><stop offset=".3" stop-color="#1d2022"/><stop offset="1" stop-color="#0a0b0c"/></linearGradient>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset=".42" stop-color="#fff" stop-opacity=".04"/><stop offset=".43" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="s" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="34" dy="44" stdDeviation="32" flood-color="#3a2a10" flood-opacity=".6"/></filter>
<filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .25 0"/></filter></defs>
<rect width="2304" height="1312" fill="url(#c)"/><rect width="300" height="1312" fill="#2f7d79"/><rect x="300" width="14" height="1312" fill="#000" opacity=".25"/><rect x="2050" width="254" height="1312" fill="#b8402e"/><rect x="2040" width="14" height="1312" fill="#000" opacity=".2"/>
<g filter="url(#s)"><rect x="620" y="200" width="1120" height="880" rx="90" fill="url(#k)"/></g><rect x="650" y="230" width="1060" height="820" rx="70" fill="#101214" stroke="#4a4f52" stroke-width="5"/>
${[0,1,2,3].map(arco).join('')}<g fill="#43d06d">${[0,1,2,3].map(i=>`<circle cx="${1030+i*100}" cy="318" r="20" opacity="${i?.35:1}"/>`).join('')}</g>
<rect x="650" y="230" width="1060" height="820" rx="70" fill="url(#g)"/><rect width="2304" height="1312" filter="url(#n)" opacity=".4"/></svg>`);
await p.screenshot({path:'img/tap_symbol.novo.png'});await b.close()})();
