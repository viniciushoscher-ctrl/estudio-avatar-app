"""Imagens refeitas do 106 (defeitos vistos nas folhas). Troca o texto em p.json; apagar o PNG ruim e rodar gera.py de novo."""
import json
exec(open('/home/user/cine/planos/v106/prompts.py').read().split("P=dict(")[0])
Q=dict(
chave_vaso=(RUA,"Close-up of one small brass house key lying flat on a gray stone doorstep next to a terracotta flower pot, warm porch light."+N),
macaneta=(NOITE,"Extreme close-up of one old round brass door knob on a dark wooden door seen from inside, a sliver of moonlight along the door edge."+N),
ferrolho=(NOITE,"Straight front view of an old closed wooden door with one large black iron slide bolt pushed fully into its bracket on the door frame."+N),
fogao=(CASA,"Front view of a white kitchen stove with a row of five round black control knobs, an elderly woman's fingers holding the middle knob in place."),
torta=(CASA,"A whole round homemade apple pie with a golden woven lattice crust in a ceramic pie dish, one slice missing showing apple filling, on a kitchen table."+N),
calendario_mao=(CASA,"Close-up of an elderly hand holding a red marker in front of a large white paper with a completely empty printed grid of squares, no numbers, soft background."),
rasga=(CASA,"One elderly woman tearing a white letter in half with her two hands, only her two hands and teal sweater sleeves visible, kitchen background."),
tesoura=(CASA,"One pair of scissors cutting through a white paper card held by a single elderly left hand, seen from above on a wooden table."),
licenca_vencida=(CASA,"An old scratched faded plastic identification card with one small portrait of an elderly woman, held between two fingers."),
palavras_cruzadas=(CASA,"A newspaper crossword puzzle with a grid of black and white squares, some squares filled with pencil scribbles, a pencil and reading glasses on top."+N),
eva_celular=(CASA,f"{D} sitting on a sofa, holding one single smartphone with both hands at chest height, reading glasses on, focused."),
carro_novo=(DIA,"Side view of a shiny new red car without any badge or logo, a big white bow on its roof, dealership lot."+N),
viuva=(CASA,"An elderly widow with long white hair in a bun, wearing a black dress, sitting at a desk and holding a small framed portrait of one smiling old man with a white mustache."),
foto_marido=(CASA,"One framed photograph of a single old man with thick white hair and a white mustache laughing out loud, standing on a mantelpiece beside a candle."),
ali_fone=(CASA,f"{L} in a bright living room with one smartphone pressed against her ear, talking, caring look."),
medico=(SALA,f"{D} at a clinic reception desk handing a plain paper card to a young receptionist woman with red hair and light green scrubs, both faces visible."),
eva_digita=(CASA,f"{D} sitting at a kitchen table facing the camera, holding one plain black smartphone in both hands and typing with her thumbs, small satisfied smile, white kitchen cabinets behind her."),
)
if __name__=='__main__':
    import sys,os
    F='/home/user/c106/p.json';p=json.load(open(F));p.update({k:v[0]+v[1] for k,v in Q.items()});json.dump(p,open(F,'w'),indent=0)
    json.dump({k:p[k] for k in Q},open('/home/user/c106/p2.json','w'),indent=0);print(len(Q))
