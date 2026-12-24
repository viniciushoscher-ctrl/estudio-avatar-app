#!/usr/bin/env python3
"""Viradas nos 3 primeiros minutos (regra do Vinicius, 22/12).

Tags no INÍCIO da linha do roteiro (o áudio ignora tags no começo da linha; o painel ignora tags que não conhece):
  [sfx: nome @m:ss]            efeito sonoro no começo da linha. O @m:ss é escrito por este script.
  [virada: tipo | o que vira]  a virada daquela linha.

Regra conferida:
  - gancho: uma virada com efeito entre 0:25 e 0:40 (promessa e cold open podem vir antes);
  - pelo menos 4 viradas até 3:00, nenhum buraco maior que 60 s entre elas (a partir da 1ª);
  - toda virada tem efeito sonoro na mesma linha.
Uso: python viradas.py 60 61 ...   (regrava o @m:ss e imprime a tabela)
"""
import re, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
SFX = {"whoosh", "hit", "riser", "ding", "scratch", "shutter", "heartbeat", "buzz", "cash", "lock", "tick", "typing", "glass", "swell"}

def dur(l):
    pz = sum(float(x) for x in re.findall(r"\[pausa:\s*([\d.]+)\]", l))
    return len(re.sub(r"\[[^\]]*\]", "", l).split()) * 0.384 + 0.45 + pz

def mmss(t): return f"{int(t // 60)}:{int(t % 60):02d}"

def roda(v):
    p = os.path.join(AQUI, "..", f"video{v}", "roteiro.txt")
    L = open(p).read().rstrip("\n").split("\n")
    t, out, vir, erros = 0.0, [], [], []
    for n, l in enumerate(L, 1):
        l = re.sub(r"\[sfx:\s*([\w-]+)(?:\s*@[\d:]+)?\]", lambda m: f"[sfx: {m.group(1)} @{mmss(t)}]", l)
        s = re.search(r"\[sfx:\s*([\w-]+)", l); vv = re.search(r"\[virada:\s*([^|\]]+)\|?\s*([^\]]*)\]", l)
        if s and s.group(1) not in SFX: erros.append(f"linha {n}: efeito '{s.group(1)}' fora da lista {sorted(SFX)}")
        if vv:
            vir.append((t, n, vv.group(1).strip(), vv.group(2).strip(), s.group(1) if s else None))
            if not s: erros.append(f"linha {n}: virada sem efeito sonoro")
        out.append(l); t += dur(l)
    open(p, "w").write("\n".join(out) + "\n")
    print(f"=== vídeo {v}  ({mmss(t)} no total)")
    for tv, n, tipo, oque, s in vir:
        print(f"  {mmss(tv)}  linha {n:3d}  {s or '-':9s} {tipo:14s} {oque}")
    ate3 = [x for x in vir if x[0] <= 180]
    # modelo Foco (22/12): pode haver promessa e cold open antes; o gancho é uma virada entre 0:25 e 0:40
    if not any(25 <= t[0] <= 40 for t in ate3): erros.append("gancho: falta uma virada entre 0:25 e 0:40")
    if len(ate3) < 4: erros.append(f"só {len(ate3)} viradas até 3:00 (mínimo 4)")
    marcos = [x[0] for x in ate3] + [180]
    for a, b in zip(marcos, marcos[1:]):
        if b - a > 60: erros.append(f"buraco de {int(b - a)} s sem virada depois de {mmss(a)}")
    if t < 1800: erros.append(f"duração {mmss(t)}: menos de 30 min")
    for e in erros: print("  AVISO", e)
    return [x[2] for x in ate3], not erros

if __name__ == "__main__":
    ok = True; tipos = {}
    for v in sys.argv[1:]:
        tt, k = roda(int(v)); ok &= k; tipos[v] = tt
    if len(tipos) > 1:
        print("\nFórmula de abertura (tipo da 1ª virada) por vídeo:")
        for v, tt in tipos.items(): print(f"  {v}: {' → '.join(tt)}")
    sys.exit(0 if ok else 1)
