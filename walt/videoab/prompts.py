import json
B1="Candid documentary photograph, shallow depth of field, 35mm film look, natural light and skin texture. "
B2="Candid documentary photograph, shallow depth of field, soft warm window light, 50mm lens, gentle film grain, natural skin texture. "
N=" Nobody in the picture."
NW="an elderly woman in her seventies with curly gray hair, round glasses and a mustard yellow cardigan"
HM="a heavyset man in his seventies with a gray beard and a dark green sweater"
WD="a widower in his seventies with thin white hair and a brown knit vest"
DA="a woman in her forties with a blond ponytail and a dark blue shirt"
P={k:B1+v for k,v in dict(
ab_toca=f"{NW} sitting in a living room armchair with arms crossed, calmly looking down at a smartphone lying on the side table, evening lamp light.",
ab_mesa="A smartphone lying face down on a wooden kitchen table beside a mug of coffee and a crossword puzzle, morning light."+N,
ab_recado=f"Head and shoulders of {HM} listening to a smartphone held at one ear, warm relieved smile, kitchen behind him.",
ab_maquina="A dark server room, one long row of black machines with hundreds of tiny blinking green lights, cold and empty."+N,
ab_casa="A small American house at night seen from the dark street, one single window lit yellow, uneasy mood."+N).items()}
P.update({k:B2+v for k,v in dict(
ab_viuvo=f"{WD} sitting at a dining table looking at a framed wedding photograph, an old smartphone lying beside it.",
ab_conta=f"Head and shoulders of {DA} at a kitchen table, thoughtful, looking down at an open envelope on the table.",
ab_criado="A smartphone with a dark screen on a wooden dresser beside a folded pair of reading glasses and a small vase of white flowers."+N,
ab_carrega="A smartphone lying on a kitchen counter plugged in with one single white cable, morning sun through the curtain."+N,
ab_pasta=f"{DA} and {WD} sitting side by side at a table, a closed cardboard folder in front of them, both calm and relieved.").items()})
json.dump(P,open('/home/user/vab/p.json','w'),indent=0);print(len(P))
