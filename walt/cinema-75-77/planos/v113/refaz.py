"""Imagens refeitas do 113 (defeitos vistos nas folhas). Uso: refaz.py nome nome...: troca o texto em p.json e guarda o PNG ruim em img_ruins."""
import json
exec(open('/home/user/cine/planos/v113/prompts.py').read().split("P=dict(")[0])
POSTO="Cinematic film still, inside a small gas station shop at night, cold neon ceiling light"+E
CARRO="Cinematic film still, inside an old car, seen from the driver seat"+E
Q=dict(
maquina_posto=(POSTO,"A tall gray cash machine kiosk with a glowing blank blue screen standing between shelves of snacks and a drinks fridge."+N),
pisca=(CARRO,"Close-up of an old car instrument panel at dusk, one bright green left arrow indicator light glowing, steering wheel rim in front."+N),
caixa_banco=(CARRO,"One plain closed brown shoebox standing on the front passenger seat next to the gear lever and dashboard, the black seat belt fastened tightly across the box, sunny road outside."+N),
caixa_banco_noite=(CARRO,"At night, one plain closed brown shoebox standing on the front passenger seat next to the dashboard, the black seat belt fastened tightly across the box, dark parking lot outside, blue light."+N),
estrada_noite=(CARRO,"Night, looking out through the windshield over the dashboard at a dark empty country highway, headlights lighting the white center line."+N),
marj_dirige=(DIA,f"One single person in the picture: {MC}, alone in the driver seat of an old car, hands on the steering wheel, looking at the road, seen from the front through the windshield."),
marj_dirige_noite=(RUA,f"One single person in the picture: {MC}, alone in the driver seat of a car at night, both hands on one steering wheel, worried, seen from the side."),
marj_atende=(CASA,f"{M} in a kitchen, right hand holding one smartphone against her right ear, left hand resting on the counter, curious look."),
marj_susto=(CASA,f"Close-up of {M}, shocked open mouth, right hand holding one smartphone against her ear, left arm down out of frame."),
cartao_verso=(CASA,"Close-up of one elderly hand holding a plain blue bank card with a black magnetic stripe, back side facing the camera, wooden table behind."),
palavras_cruzadas=(CASA,"Top view of a newspaper crossword puzzle with black and white squares on a kitchen table, an elderly woman's hand holding a yellow pencil, a cup of coffee."),
pc_aberto=(CASA,"One single laptop, open, with one plain light blue screen, on a wooden desk by a window, seen from the front."+N),
pc_preto=(NOITE,"One single laptop, open, with one completely black screen, on a desk in a dim room, seen from the front, a wooden chair pushed back."+N),
pc_velho=(CASA,"Front view of an old beige 1990s desktop computer with a thick glass monitor turned off, a beige keyboard in front, on a metal office desk with stacks of paper."+N),
filho_fone=(CASA,f"{F} standing in a modern kitchen, right hand holding one smartphone against his right ear, left hand in his pocket, worried."),
oculos=(CASA,"Two separate folded pairs of reading glasses, one black and one red, lying side by side on an open newspaper."+N),
barulho=(CASA,"Two elderly women laughing loudly and hitting two upside down metal pots with wooden spoons like drums, held up in the air."),
homem_li=(LOJA,"One single customer in the picture: an elderly man of seventy-five in a beige windbreaker looking down into his open leather wallet, standing alone in front of a glass counter with gold coins."),
trava=(CARRO,"At night, close-up of an elderly woman's finger pressing down the door lock button on the inside door panel of an old car, window with dark parking lot lights behind."),
marj_carro=(CARRO,f"At night, {MC}, frightened, sitting behind the steering wheel, doors closed, one hand resting on a plain shoebox on the seat beside her, lights of a parking lot outside."),
w_amigo=(CASA,W+"on the left, laughing, next to a different heavy man of eighty on the right with a long white beard, a brown cap and a red flannel shirt, both sitting at a diner counter with coffee cups."),
w_banco=(SALA,W+f"standing at a bank teller counter, smiling at {B}, who is behind the counter."),
marj_noite=(NOITE,f"Close-up portrait of {M}, alone in a dark kitchen at night, face lit from below by the screen of one smartphone in her hand, worried."),
professora_apito=(ANT,"A strict slim schoolteacher of fifty with a brown bun and round glasses walking fast around the corner of a brick school building, pointing one finger, angry face."),
motorista_2=(DIA,"A plain dark car with tinted windows parked at the curb in front of a small white house, driver door half open."+N),
policial_2=(SALA,"Close-up portrait of one friendly police officer woman of forty with a dark ponytail and a plain dark blue uniform shirt, listening with a notepad."),
marj_celular_2=(CASA,"Close-up of an elderly woman's two hands in mustard yellow sleeves holding one smartphone with a dark screen over a kitchen table, coffee cup beside."),
tomada_solta=(CASA,"Close-up of an elderly hand holding up one white electric plug with two metal prongs, just pulled out, white cord hanging down, blurred wall socket behind."),
janela_carro=(CARRO,"At night, seen from inside a dark car: the silhouette of a man standing outside the closed side window, his knuckles touching the outside of the wet glass, bright street lamp behind him, face in shadow."),
advogado=(CR,"A smooth salesman of fifty with pale skin, thinning blond hair and a red tie, in a shiny grey suit, at an office desk, holding one telephone receiver to his ear with a too friendly smile."),
#+
)
import sys,os
D='/home/user/c113/';pj=json.load(open(D+'p.json'));os.makedirs(D+'img_ruins',exist_ok=True)
for k,v in Q.items(): pj[k]=v[0]+v[1]
for k in sys.argv[1:]:
    if os.path.exists(D+f'img/{k}.png'): os.replace(D+f'img/{k}.png',D+f'img_ruins/{k}.png')
json.dump(pj,open(D+'p.json','w'),indent=0)
