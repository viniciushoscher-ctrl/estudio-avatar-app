# compacta sem perda os arquivos de cache emb.pt dos vídeos prontos (bytes pares e ímpares separados + zlib); confere antes de trocar
import numpy as np,zlib,os,glob,struct
B=64_000_000
for f in sorted(glob.glob('/home/user/v*/img*/emb.pt')):
    if os.path.islink(f) or '/v108/' in f or os.path.getsize(f)<3e8: continue
    n=os.path.getsize(f);o=f+'.z'
    with open(f,'rb') as a,open(o,'wb') as b:
        while (x:=a.read(B)):
            u=np.frombuffer(x[:len(x)//2*2],np.uint8);c=zlib.compress(u[0::2].tobytes()+u[1::2].tobytes()+x[len(x)//2*2:],1);b.write(struct.pack('<QQ',len(x),len(c)));b.write(c)
    ok=True
    with open(f,'rb') as a,open(o,'rb') as b:
        while (h:=b.read(16)):
            m,k=struct.unpack('<QQ',h);d=zlib.decompress(b.read(k));u=np.frombuffer(d,np.uint8);p=m//2;r=np.empty(p*2,np.uint8);r[0::2]=u[:p];r[1::2]=u[p:2*p]
            if r.tobytes()+d[2*p:]!=a.read(B): ok=False;break
        ok=ok and not a.read(1)
    if ok: os.remove(f);print('ok',f,n//2**20,os.path.getsize(o)//2**20,flush=True)
    else: os.remove(o);print('DIFERENTE',f,flush=True)
