"""profundidade.py NN: mapa de profundidade de cada imagem (a câmera anda dentro da foto)"""
from comum import *
import torch, numpy as np, cv2
from transformers import AutoImageProcessor, AutoModelForDepthEstimation
from PIL import Image
M = "depth-anything/Depth-Anything-V2-Small-hf"; p = AutoImageProcessor.from_pretrained(M); m = AutoModelForDepthEstimation.from_pretrained(M).eval(); (T / "prof").mkdir(exist_ok=True)
for f in sorted((T / "img").glob("*.png")):
    o = T / "prof" / f.name
    if o.exists() and o.stat().st_mtime > f.stat().st_mtime: continue
    im = Image.open(f).convert("RGB")
    with torch.no_grad(): d = m(**p(images=im, return_tensors="pt")).predicted_depth[0].numpy()
    d = (d - d.min()) / (d.max() - d.min()); cv2.imwrite(str(o), (cv2.resize(d, im.size) * 255).astype(np.uint8))
