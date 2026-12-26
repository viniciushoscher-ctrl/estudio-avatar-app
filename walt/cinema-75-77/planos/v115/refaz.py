"""Imagens refeitas do 115 (defeitos vistos nas folhas). Uso: refaz.py nome nome...: troca o texto em p.json e guarda o PNG ruim em img_ruins."""
import json
exec(open('/home/user/cine/planos/v115/prompts.py').read().split("P=dict(")[0])
Q=dict(
porta_homem=(VAR_,f"Two people. In the left foreground on a white porch: {H}, smiling at the camera. Behind him on the right, parked at the curb: a white pickup truck seen from the side with its window open, and {Y}, sitting inside the cab at the window. A metal ladder on the rack."),
homem_escada=(DIA,f"{H}, standing on a lawn, holding a tall straight aluminum extension ladder upright beside him with both hands on it, cheerful smile."),
caminhonete_vazia=(DIA,"A plain white two-door pickup truck parked at the curb, seen exactly from the side, two wheels visible, window open, nobody inside, empty seats, a metal ladder on the roof rack."+N),
caminhonetes_fila=(DIA,"Several plain white and gray pickup trucks with ladders tied on their roof racks driving one behind the other on a highway under dark storm clouds, seen from the front."+N),
ruth_fala_porta=(CASA,f"{R}, inside her hallway, standing close to a closed white front door, seen from the side, mouth open calling out, arms down."),
ruth_sorri_porta=(VAR_,f"{R}, at her front door, smiling politely at {H}, who is seen from behind in the foreground."),
ruth_sorri_porta_v2=(VAR_,f"Close-up of {R}, standing in her front doorway, smiling politely, slightly unsure."),
ruth_fala=(CASA,f"{R}, in her kitchen, talking politely to {H}, who is seen from behind in the foreground."),
ruth_fala_v2=(CASA,f"Close-up of {R}, in her kitchen, talking, one hand slightly raised."),
ruth_tampa_caneta=(CASA,"Close-up of an elderly woman's two hands in light blue cardigan sleeves putting the cap back on a black fountain pen above a kitchen table."),
frank_parede=(ANT,"A man of forty with glasses and a beige shirt standing in a living room with his hands on his hips, looking at one big empty wall, dreaming, small smile."),
porta_fora=(VAR_,"One closed white front door with one single brass knob on the right side, a plain porch lamp, two pots of flowers, plain gray floor without any mat."+N),
porta_empurra=(CASA,"A front door half open seen from inside a hallway: a man's shoulder and arm in an orange safety vest forcing the door open from outside, bright daylight behind him, face not visible."),
cartao_porta=(VAR_,"Close-up of one small blank white business card stuck in the narrow gap between a closed white front door and its frame, just above a brass knob."+N),
copo_papel=(VAR_,f"{R}, at her door, holding out one small white paper cup of water with one hand toward the camera, polite smile."),
escada_encosto=(DIA,"A simple straight wooden ladder with two long side rails and ten evenly spaced rungs leaning against a plain white wooden wall, green lawn, seen from the front."+N),
escada_pe=(DIA,"Close-up of the bottom of a simple straight wooden ladder standing on green grass, the first three rungs visible, nothing else."+N),
pes_grama=(DIA,"Close-up of a person's lower legs in blue jeans and brown leather shoes, both shoes standing flat side by side on fresh green grass."),
rua=(DIA,"A typical American suburban street with small white and beige wooden cottages with plain gray shingle roofs, front lawns, sidewalks and big trees, flat empty roof lines."+N),
varanda_chao=(VAR_,"Close-up of white painted wooden porch floor boards and two white steps, a pot of orange marigolds."+N),
vizinho_marcador=(CASA,"An elderly man of seventy with a straw hat sitting at a kitchen table, holding a thick black marker above a blank white wooden board lying on the table, amused."),
menino_grama=(DIA,"A teenage boy of fifteen in a gray t-shirt pushing a red lawn mower across a green lawn, both hands on the handle, smiling."),
filha_fone=(CASA,f"{F}, sitting at a table, looking down at the screen of one smartphone held in her two hands, serious."),
escada_encosto_v2=(DIA,"A simple straight wooden ladder leaning against the edge of a gray shingle roof of a white wooden wall, blue sky, seen from the ground."+N),
porta_fora_v2=(VAR_,"One closed white front door with one single brass knob on the left side, seen from the porch steps, a wicker chair beside it, plain floor without any mat."+N),
berkeley=(DIA,"A steep American residential street in the California hills lined with parked cars, green trees and small stucco bungalows with brown shingle roofs, blue bay water far away, sidewalks and power lines."+N),
marin_sra=(CASA,"An elderly married couple on a sofa: a woman of eighty with curly white hair and a green blouse holding hands with a bald man of eighty-five in a gray cardigan, sad and serious."),
chave_mao=(CASA,"Close-up of one single open elderly palm holding one brass house key."),
carolina=(DIA,"A quiet two-lane country road between tall pine trees, a red wooden barn far away, morning light."+N),
chicago=("Cinematic film still, late autumn, gray daylight, bare trees"+E,"A quiet suburban street with low one-story ranch houses with plain flat empty roof lines and fallen leaves on the lawns."+N),
arvore_caida=("Cinematic film still, gray morning after a storm"+E,"A huge fallen tree lying across the crushed gray roof of a small one-story beige house, broken branches on the lawn, plain roof."+N),
cavalo=(DIA,"Full side view of an old brown horse with a deeply sagging back standing on four legs in a green field."+N),
telhadista_cartao=(VAR_,f"{T}, on a porch, holding out one blank white business card toward the camera with one hand, polite honest look."),
maos_serra=(DIA,"A small hand saw lying on a brown asphalt shingle roof next to a fresh straight cut line sawn into the shingles, sawdust around."+N),
pe_degrau=(DIA,"Close-up of one brown leather shoe standing on the lowest wooden rung between two vertical wooden ladder rails, blue jeans above, green grass blurred below."),
earl_fala_2_v2=(DIA,f"One single person alone: close-up portrait of {EA}, sitting outdoors in a garden, thoughtful look."),
ruth_celular_v2=(CASA,f"Close-up of {R}, sitting at a kitchen table, both hands holding one smartphone in front of her chest, reading it."),
ruth_liga_v2=(CASA,f"{R}, standing by a kitchen window, one smartphone against her ear, determined."),
#+
)
import sys,os
D='/home/user/c115/';pj=json.load(open(D+'p.json'));os.makedirs(D+'img_ruins',exist_ok=True)
for k,v in Q.items(): pj[k]=[v[0]+v[1],v[2]] if len(v)>2 else v[0]+v[1]        # terceiro item: foto de referência
for k in sys.argv[1:]:
    if os.path.exists(D+f'img/{k}.png'): os.replace(D+f'img/{k}.png',D+f'img_ruins/{k}.png')
json.dump(pj,open(D+'p.json','w'),indent=0)
