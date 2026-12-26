import torch,glob,os,numpy as np,cv2
from transformers import AutoImageProcessor,AutoModelForDepthEstimation
from PIL import Image
M='depth-anything/Depth-Anything-V2-Small-hf';p=AutoImageProcessor.from_pretrained(M);m=AutoModelForDepthEstimation.from_pretrained(M).eval();os.makedirs('prof',exist_ok=True)
import json;P=json.load(open('p.json')) if os.path.exists('p.json') else {}
for f in glob.glob('img/*.png'):
    if os.path.basename(f).startswith(('tv_','_')) and os.path.basename(f)[:-4] not in P: continue   # telas prontas ficam planas
    o='prof/'+os.path.basename(f)
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f): continue
    im=Image.open(f).convert('RGB')
    with torch.no_grad(): d=m(**p(images=im,return_tensors='pt')).predicted_depth[0].numpy()
    d=(d-d.min())/(d.max()-d.min());cv2.imwrite(o,(cv2.resize(d,im.size)*255).astype(np.uint8))
