import json
P="Cozy evening photograph, 35mm lens, amber lamplight against deep plum and forest green shadows, soft film grain, gentle humor, authentic everyday America, true-to-life skin texture, shallow depth of field. No text, no logos. "
o={}
for f in __import__("glob").glob("prompts*.txt"):
    for l in open(f):
        k,t=l.strip().split('|');o[k]=P+t
json.dump(o,open('p.json','w'));print(len(o))
