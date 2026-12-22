"""Profundidade de cada imagem (Depth-Anything V2 Small, Apache 2.0), para a câmera se mover dentro da foto: python prof.py pasta"""
import sys, torch, numpy as np, cv2
from pathlib import Path
from transformers import AutoImageProcessor, AutoModelForDepthEstimation
from PIL import Image
D = Path(sys.argv[1]); (D / "prof").mkdir(exist_ok=True); M = "depth-anything/Depth-Anything-V2-Small-hf"
fs = [f for f in sorted((D / "img").glob("*.png")) if not (D / "prof" / f.name).exists() or (D / "prof" / f.name).stat().st_mtime < f.stat().st_mtime]
if fs:
    p = AutoImageProcessor.from_pretrained(M); m = AutoModelForDepthEstimation.from_pretrained(M).eval()
    for f in fs:
        im = Image.open(f).convert("RGB")
        with torch.no_grad(): d = m(**p(images=im, return_tensors="pt")).predicted_depth[0].numpy()
        cv2.imwrite(str(D / "prof" / f.name), (cv2.resize((d - d.min()) / (d.max() - d.min()), im.size) * 255).astype(np.uint8))
print(len(fs), "profundidades")
