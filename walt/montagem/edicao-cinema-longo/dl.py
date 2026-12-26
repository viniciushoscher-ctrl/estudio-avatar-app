import sys;sys.path.insert(0,'/tmp/imgpkgs2')
from huggingface_hub import snapshot_download
print(snapshot_download("black-forest-labs/FLUX.2-klein-4B",ignore_patterns=["flux-2-klein*.safetensors","*.png","*.jpg"]))
print(snapshot_download("depth-anything/Depth-Anything-V2-Small-hf"))
