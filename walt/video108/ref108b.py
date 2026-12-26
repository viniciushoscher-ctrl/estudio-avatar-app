import json
P=json.load(open('/home/user/v108/p.json'));I=P['vcr'].split('field. ')[0]+'field. ';N=' Nobody in the picture.'
R=dict(
dor_casa_2=P['dor_casa_2'].split('field. ')[0]+"field. An elegant white woman in her eighties with short curled white hair and a pearl necklace, holding one smartphone to her right ear, shocked eyes, her other hand resting on her chest.",
cofre="Cinematic documentary photograph inside an old marble bank basement, warm light, 40mm lens. A big round steel bank vault door half open, a steel room with small deposit boxes behind it."+N,
bancada=I+"View from above of ten blank white cards laid out in two neat rows of five on a wooden workbench under a warm lamp."+N,
bife="Cinematic documentary photograph inside a gas station store at night, bright ceiling lights, 40mm lens, shallow depth of field. A long shelf full of bags of snacks and beef jerky, a cooler with drinks behind, no readable text."+N,
)
json.dump(R,open('/home/user/v108/refaz2.json','w'),indent=1)
