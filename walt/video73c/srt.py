import json,re
T=json.load(open('tempos.json'));G={1:["One thing first.","If your iPhone has iOS 27, these moved.","Go to Settings, then tap Appearance.","Bold Text and Text Size are in there now.","If you have iOS 26, stay right here with me."],2:["On iOS 27, Display Zoom","is under Appearance, too, near the others."],3:["On iOS 27,","look for those two in Appearance."]}
f=lambda t:'00:00:%02d,%03d'%divmod(round(t*1000),1000)
for n in G:
    d=T[str(n)];w=[t-d['ini'] for _,t in d['pal']];i=0;S=[]
    for x in G[n]: S.append((w[i],x));i+=len(x.split())
    assert i==len(w),(n,i,len(w))
    e=d['fim']-d['ini'];open(f't{n}.srt','w').write('\n'.join(f"{k+1}\n{f(a)} --> {f(min(S[k+1][0]-.04 if k+1<len(S) else e+.2,e+.2))}\n{x}\n" for k,(a,x) in enumerate(S)))
