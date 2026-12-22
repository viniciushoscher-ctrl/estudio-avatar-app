import json
P="Storybook realism photograph, golden hour warmth, rich reds and greens, 35mm, shallow depth of field, authentic everyday America, true-to-life skin texture, fine grain. No text, no logos. "
o={}
for f in('prompts.txt','prompts2.txt'):
    for l in open(f):
        k,t=l.strip().split('|');o[k]=P+t
json.dump(o,open('p.json','w'));print(len(o))
