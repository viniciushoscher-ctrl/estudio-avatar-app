import json
P="Vivid Kodachrome color photograph, 40mm lens, saturated reds and teal, crisp sunlight, gentle humor, shallow depth of field, authentic everyday America, true-to-life skin texture, fine grain. No text, no logos. "
o={}
for f in('prompts.txt','prompts2.txt','prompts3.txt'):
    for l in open(f):
        k,t=l.strip().split('|');o[k]=P+t
json.dump(o,open('p.json','w'));print(len(o))
