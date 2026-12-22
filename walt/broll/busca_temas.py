"""Só guarda no cache as páginas de busca da Mixkit (devagar, espera quando bloqueia). Depois: SO_CACHE=1 python pool2.py NN"""
# NÃO USAR (22/12/2026): os termos da Mixkit (item 9.10) proíbem baixar em massa por script. Mantido só como registro.
import os, re, sys
sys.argv = sys.argv[:1]
import broll as B
for t in sys.stdin.read().split(","):
    slug = re.sub(r"[^a-z0-9]+", "-", t.strip().lower()).strip("-")
    if slug: print(t.strip(), len(B.get(f"https://mixkit.co/free-stock-video/{slug}/")), flush=True)
