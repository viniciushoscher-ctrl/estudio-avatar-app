// marcador de gasolina do painel: fuel_gauge (1/4), gauge_empty (vazio), dash_arrow (setinha ao lado da bombinha)
const {chromium}=require('playwright');
const S=(alvo,luz,seta)=>`<body style="margin:0;background:#0d1112"><svg width="2304" height="1312" viewBox="${seta?'602 560 1100 626':'0 0 2304 1312'}">
<defs><linearGradient id="d" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f7672"/><stop offset=".35" stop-color="#265350"/><stop offset="1" stop-color="#102625"/></linearGradient>
<linearGradient id="c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#8d9493"/><stop offset=".5" stop-color="#eef0ea"/><stop offset=".75" stop-color="#6a7170"/><stop offset="1" stop-color="#d9dcd5"/></linearGradient>
<radialGradient id="f" cx=".45" cy=".35" r=".8"><stop offset="0" stop-color="#25282a"/><stop offset="1" stop-color="#070809"/></radialGradient>
<radialGradient id="o"><stop offset="0" stop-color="#fff0b0"/><stop offset=".35" stop-color="#ffa51f"/><stop offset="1" stop-color="#ff7a00" stop-opacity="0"/></radialGradient>
<linearGradient id="g" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".2"/><stop offset=".45" stop-color="#fff" stop-opacity=".03"/><stop offset=".46" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .22 0"/></filter>
<filter id="s"><feDropShadow dx="10" dy="16" stdDeviation="10" flood-opacity=".7"/></filter><filter id="b"><feGaussianBlur stdDeviation="26"/></filter></defs>
<rect width="2304" height="1312" fill="url(#d)"/><rect y="96" width="2304" height="26" fill="#a9d0c8" opacity=".25" filter="url(#b)"/>
<circle cx="1152" cy="676" r="600" fill="#000" opacity=".5" filter="url(#b)"/><circle cx="1152" cy="660" r="572" fill="url(#c)"/><circle cx="1152" cy="660" r="530" fill="#0a0c0d"/><circle cx="1152" cy="660" r="520" fill="url(#f)"/>
${Array.from({length:9},(_,i)=>{const a=(-60+i*15)*Math.PI/180,m=i%2==0,r=m?380:410,R=470,v=[Math.sin(a),-Math.cos(a)];return `<line x1="${1152+v[0]*r}" y1="${860+v[1]*r}" x2="${1152+v[0]*R}" y2="${860+v[1]*R}" stroke="${i<2?'#e8482c':'#f3efe2'}" stroke-width="${m?20:10}" stroke-linecap="round"/>`}).join('')}
<g font-family="Futura,Jost,'Century Gothic',Arial" font-weight="700" font-size="150" fill="#f3efe2" text-anchor="middle"><text x="800" y="880" fill="#e8482c">E</text><text x="1504" y="880">F</text><text x="1152" y="620" font-size="84">½</text></g>
${luz?`<circle cx="1420" cy="1010" r="120" fill="url(#o)"/><circle cx="1420" cy="1010" r="34" fill="#ffc04a"/>`:''}
${seta?`<circle cx="1230" cy="1030" r="260" fill="#ffe9a8" opacity=".10" filter="url(#b)"/>`:''}
<g transform="translate(${seta?1070:1092},${seta?930:965}) scale(${seta?1.35:.95})" fill="#f3efe2"><path d="M8 0h66a8 8 0 0 1 8 8v112H0V8a8 8 0 0 1 8-8zm8 14v34h50V14z" fill-rule="evenodd"/><rect x="-8" y="120" width="98" height="14" rx="4"/><path d="M82 66h10q10 0 10 10v26q0 9 9 9t9-9V44L98 20" fill="none" stroke="#f3efe2" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>${seta?'<path d="M150 34v66l52-33z" fill="#ffd257"/>':'<path d="M142 44v46l36-23z"/>'}</g>
<g transform="rotate(${alvo} 1152 860)" filter="url(#s)"><path d="M1138 900L1147 440h10L1166 900z" fill="${'#ff5a36'}"/></g><circle cx="1152" cy="860" r="${seta?52:62}" fill="#16191a" stroke="url(#c)" stroke-width="8"/>
<circle cx="1152" cy="660" r="520" fill="url(#g)"/><rect width="2304" height="1312" filter="url(#n)" opacity=".35"/></svg>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:2304,height:1312}});
for(const [n,a,l,s] of [['fuel_gauge',-30,0,0],['gauge_empty',-62,1,0],['dash_arrow',33,0,1]]){await p.setContent(S(a,l,s));await p.screenshot({path:`novo_${n}.png`});}
await b.close();})();
