"""p.json do 80, a partir do [imagens] e [estilo] do cenas.txt (escrito pela conversa do 61 e 63)."""
import json
T=open('/home/user/c80/cenas.txt',encoding='utf-8').read();P=dict([x.strip() for x in l.split(' = ',1)] for l in T.split('[imagens]')[1].split('\n[')[0].splitlines() if ' = ' in l)
EST=T.split('[estilo]')[1].split('\n[')[0].strip()+' '
W='The same man as in the reference image: same face, short white hair, clear-frame eyeglasses, completely plain navy blue jacket without any name tag, patch, logo or text, gray t-shirt under it, in a completely new place and pose. '
TR={'margaret_susto':'A woman in her mid seventies with short curly gray hair and a green cardigan listens to the receiver of a corded kitchen telephone, frightened, her free hand at her throat, seen from the side, daylight kitchen.',
'homem_liga':'A young man with a smug smile in a messy room wears a headset and reads from a sheet of paper in his hands.',
'irma_atende':'A woman in her late seventies with white braided hair answers a red corded wall phone, the receiver at her ear, curious look, seen from the side, sunny kitchen.'}
TR.update(filha_ca='A woman in her forties with dark hair smiles on the phone on a sunny patio with lemon trees, the phone at her right ear, her left hand holding a glass of lemonade.',neto_liga='A young man in his twenties in a parked car talks on a phone at his ear with a fake sad face, his other hand on the steering wheel.',enfermeira_real='A kind clinic receptionist with gray hair and a blue sweater nods with a phone at her ear, her other hand writing with a pen, bright office.')
P.update(TR)
json.dump({k:EST+(W if k.startswith('w_') else '')+v for k,v in P.items()},open('/home/user/c80/p.json','w'),indent=0);print(len(P))
