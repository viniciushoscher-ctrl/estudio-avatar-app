"""Imagens do 108 refeitas depois de olhar uma por uma (grava refaz.json)."""
import json
P=json.load(open('/home/user/v108/p.json'))
D="High angle security camera view looking down from above, wide lens, overcast daylight, small town sidewalk and parking lot, realistic photograph. "
K=P['t_dorothy_olha'].split(' an elegant')[0]+' '
DO="An elegant white woman in her eighties with short curled white hair and a long camel wool coat"
C=P['teclado_mao'].split('field. ')[0]+'field. '
I=P['vcr'].split('field. ')[0]+'field. ';N=' Nobody in the picture.'
R=dict(
t_carl_dinheiro=D+"A stocky man in his forties with a short brown beard and a green plaid jacket standing on the sidewalk one step away from a cash machine on a red brick wall, looking down at a few green banknotes in his hands, his whole head and body clearly visible.",
t_betty_vai=D+"Seen from behind, a woman in her fifties with curly red hair and a mustard yellow coat walking away alone on an empty sidewalk beside a red brick wall, a small purse in her hand, only one person in the picture.",
t_ed_bate=D+"Seen from the side, a bald heavy man in his sixties in a bright blue windbreaker facing a cash machine on a red brick wall, slapping the front of the machine with his open palm, angry.",
t_frank_vai=D+"Seen from behind, the back of a tall thin man in his seventies with gray hair and a brown corduroy jacket walking away from the camera on an empty sidewalk.",
t_dorothy_olha=K+DO+" standing next to a plain gray cash machine on a red brick wall, the front of her coat facing the camera, her head turned to the side, looking at the empty parking lot.",
dor_maquina=P['dor_maquina'].split(' an elegant')[0].split(' An elegant')[0]+' '+DO+" standing beside a cash machine at night, seen from the front, the whole chest and the breast pocket of the camel coat clearly visible, her face lit by the screen.",
bolso=P['bolso'].split('Extreme')[0]+"Close-up of the breast pocket of a light camel tan wool coat worn by an elderly woman at dusk, the top edge of a black smartphone standing up out of the pocket, light tan golden wool.",
teclado_mao=C+"Close-up of an upright cash machine built into a red brick wall, an elderly person's left hand held flat like a roof above the small square metal number keypad, hiding the right hand that types underneath.",
teclado_dedos=C+"Close-up of the index finger of an elderly hand pressing one button on the small square metal number keypad of a cash machine built into a red brick wall.",
carro_ligado=C+"A plain modern gray sedan parked at the curb of a small town street, seen from the side, the driver's front door wide open, nobody inside, headlights on, light exhaust smoke behind. Nobody in the picture.",
porta_mao=C+"Close-up of a hand in a black glove pulling a flat rectangular gray metal plate off the cash slot of a cash machine built into a red brick wall.",
skimmer_2=I+"Close-up from above of a small green circuit board, a slim battery and thin red and black wires lying on a dark wooden table under a lamp."+N,
lista_cartoes=I+"Many plain white blank plastic cards laid out in neat rows on a dark wooden table inside a dim basement room, a single hanging lamp above, dark wall behind."+N,
guarda_chuva=C+"Close-up of the metal number keypad of a cash machine built into a red brick wall, an elderly hand held flat above the keypad like a small roof, light rain.",
piano=I+"A teenage boy and an elderly man with glasses sitting side by side at an old upright piano in a cozy living room, playing together, smiling.",
mercado=I+"Inside a bright supermarket, a smiling cashier at the checkout counter handing two green banknotes to an elderly woman in a brown coat, shelves of food behind.",
leite=I+"Inside a supermarket, one plain white carton of milk with no text standing on the black checkout belt, blurred shelves behind."+N,
carrinho_2=C+"A young blonde woman in a pink sweater standing behind a gray baby stroller, both hands on the handle, full body, on a sidewalk, smiling at the camera.",
harold_balcao=I+"Inside a small old bank with wood counters, a big man in his seventies with a white beard and a red flannel shirt leaning on the counter, talking loudly to a teller, people waiting in line behind him.",
papelzinho=I+"Inside a small old bank, close-up of an elderly hand sliding a small folded paper slip across the wooden counter to a teller.",
promotor=I+"A serious woman prosecutor in her fifties in a dark suit sitting at a wooden desk in an office with shelves of law books.",
washington="Cinematic documentary photograph, soft gray daylight, 40mm lens. The white dome of the United States Capitol under a gray sky, bare trees in front."+N,
bolsa_onda=C+"Close-up of a brown leather purse hanging on the shoulder of a woman in a beige coat in a parking lot, a man in a dark jacket walking past very close behind her.",
vidro=C+"The side window of a red pickup truck smashed, a big jagged hole in the glass, small pieces of broken glass scattered on the seat and the door, parked at a gas station."+N,
motor_barco=C+"An old white outboard boat motor with a black propeller clamped to a wooden stand on a grass yard, full view of the tall motor from top cover to propeller."+N,
vcr=I+"Front view of an old boxy television with a gray blurry picture on its screen, standing on top of a wide flat black VHS video recorder with a cassette slot, on a wooden workbench."+N,
vcr_2=I+"Close-up of an elderly finger pressing a button on the front panel of a wide flat black VHS video recorder with a cassette slot, on a wooden shelf.",
fita=I+"One black VHS video cassette tape, large rectangular plastic box with two white reels behind a clear window and a blank white label, lying on a wooden workbench under a warm lamp."+N,
tv_assiste=I+"Two puzzled elderly women with gray hair sitting on a sofa at night, leaning forward, their faces lit by the blue glow of a television that stands in front of them, seen over the top edge of the television.",
lata=I+"An old red metal coffee can on a kitchen shelf, filled with rolled green United States dollar bills held by rubber bands."+N,
porta_casa=I+"View from inside a dim hallway of an old house, the wooden front door standing wide open, bright green front yard, a porch and a street outside."+N,
telefone_fora=I+"Kitchen counter with only the beige telephone receiver lying on its side on the counter, a curly cord leading to a beige wall telephone with an empty cradle, a steaming pot on the stove behind."+N,
ed_almoco=I+"A bald heavy man in his sixties in a bright blue windbreaker at a kitchen table eating a sandwich, talking happily to his wife, a gray-haired woman in her sixties.",
fita_verde=I+"Close-up of an elderly hand holding one plain blue plastic bank card, one small square of bright green tape stuck on its top right corner, no text.",
garcom=I+"Inside a small American diner, a young waiter in a white shirt and black apron standing and handing a small black tray with a plain blue bank card to an elderly man sitting in a booth.",
cartao_verso=I+"Close-up from above of an elderly hand writing with a pen on a small notepad, a plain blue bank card lying face down beside it showing its black magnetic stripe, on a kitchen table.",
)
json.dump(R,open('/home/user/v108/refaz.json','w'),indent=1)
print(len(R))
