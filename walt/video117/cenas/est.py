import json,glob
P="Vintage 1970s color magazine photograph, 35mm lens, clear late afternoon light, faded teal, cream and tomato red palette, soft film grain, gentle humor, authentic small-town America, true-to-life skin texture, shallow depth of field. No text, no logos, no brand names. "
T={'LOR':'a 74-year-old woman with short curly silver hair, round glasses and a navy blue wool coat','LOH':'a 74-year-old woman with short curly silver hair, round glasses and a yellow cardigan','SMI':'an old gas station attendant in his late seventies with a white mustache, gray work shirt, black bow tie and a gray service cap','GUS':'a heavyset man of seventy with a gray beard, a red baseball cap and a brown corduroy jacket','BOY':'a friendly clean-cut young man in his twenties with a neon orange safety vest over a white t-shirt','CAR':'small sky blue hatchback car','PUMP':'plain cream-colored gas pump','STA':'small neighborhood gas station with a white canopy','TRK':'old red pickup truck'}
o={}
for f in sorted(glob.glob("prompts*.txt")):
    for l in open(f):
        if not l.strip(): continue
        k,t=l.strip().split('|')
        for a,b in T.items(): t=t.replace('{'+a+'}',b)
        assert '{' not in t,l
        o[k]=P+t[0].upper()+t[1:]
json.dump(o,open('p.json','w'));print(len(o))
