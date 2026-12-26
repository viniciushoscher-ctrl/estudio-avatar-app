import json
P=json.load(open('/home/user/v103/p.json'))
I=P['jantar'].split('shallow depth of field.')[0]+'shallow depth of field. ';E='a lean Black man in his seventies with a short white beard, round glasses and a brown cardigan'
R=dict(
earl_ouve=P['earl_ouve']+" Only one phone in the picture, held to one ear with one hand, the other ear is clear.",
cadeados=P['jantar'].split('shallow depth of field.')[0]+"shallow depth of field. Close-up of a green wooden door with two old brass padlocks, a big padlock on the left and a small padlock on the right, both hanging from iron latches. Nobody in the picture.",
esposa_feliz=P['esposa_feliz'].replace('calling to somebody','alone in the picture'),
cartoes=I+"Four plastic bank cards, one blue, one gold, one green and one black, each with a small metal chip, spread on a dark wooden table, no text. Nobody in the picture.",
cartao_verso=I+"Close-up of one elderly hand holding a blue plastic bank card with a black magnetic stripe on its back, a landline telephone blurred behind.",
app_banco=I+"Close-up of "+E+" holding a smartphone in one hand and scrolling its blurred bright screen with one finger, at a desk.",
relogio=I+"A round white wall clock without numbers, only short black marks, thin red second hand, close-up. Nobody in the picture.",
chaves=I+"Two long old iron keys lying next to each other on a dark wooden table, close-up from above. Nobody in the picture.",
computador=I+"A public library table with a modern flat computer monitor showing a plain bright blank screen, a keyboard, bookshelves behind. Nobody in the picture.",
alarme=I+"Close-up of a big round red metal fire alarm bell on a white wall, filling the middle of the frame. Nobody in the picture.",
vidro_quebrado=I+"Close-up of a taken apart smartphone on a gray work mat, the black glass screen lying beside the metal body and tiny parts. Nobody in the picture.",
neto=I+E+" giving a smartphone to his smiling Black teenage grandson in a yellow hoodie.",
papel_seguro=I+"A plain folded insurance document with blurred lines and one pen on a wooden desk, close-up. Nobody in the picture.",
violino=I+"An elderly violinist's hand drawing a bow across an old violin held under the chin, close-up from the side, dramatic side light.",
celeiro="Cinematic documentary photograph, soft overcast late winter daylight, 40mm lens. A brown horse standing inside a dark stable stall, its head and neck sticking out over the closed lower half of a red wooden stall door. Nobody in the picture.",
jardim=P['jardim'].split('natural skin texture.')[0]+"natural skin texture. "+E+" standing in a front yard leaning on one long wooden rake, relaxed smile, a pile of leaves at his feet.",
mercearia="Cinematic documentary photograph inside a small grocery store, soft ceiling lights, 40mm lens, natural skin texture. "+E+" between full shelves patting his empty front pockets with both hands, alarmed.",
vizinho=P['vizinho'].replace('red cap','plain gray cap'),
loja_tel="Cinematic documentary photograph inside a small bright phone store, 40mm lens, natural skin texture. A young clerk behind a white counter helping an elderly woman with a smartphone, shelves of phone cases behind, no signs.",
ombro="Cinematic documentary photograph inside a small grocery store at the checkout line, 40mm lens, natural skin texture. A young white man in a black baseball cap and a dark green jacket looking over the shoulder of an elderly woman with one long gray braid and a lilac sweater, who is tapping on a smartphone.",
igreja="Cinematic documentary photograph inside an old church, soft light from tall windows, 40mm lens, shallow depth of field. A smartphone forgotten on a wooden church pew beside a closed hymn book, empty pews behind. Nobody in the picture.",
ladrao_almoco="Cinematic documentary photograph at night, deep teal shadows, one warm light, 40mm lens, shallow depth of field. A young white man with light stubble in a black baseball cap and a dark green jacket eating a sandwich in a diner booth, laughing.",
ladrao_tel="Cinematic documentary photograph at night, deep teal shadows, one warm light, 40mm lens, shallow depth of field. A young white man with light stubble in a black baseball cap and a dark green jacket, face half in shadow, in a dim room, looking at a smartphone with a plain dark blue back.",
pecas="Cinematic documentary photograph inside a small phone repair workshop, cool light, muted colors, 35mm lens. Overhead view of a taken apart smartphone on a green rubber work mat on a table, screen, battery, tiny camera, screws and a small screwdriver. Nobody in the picture.",
dinheiro="Cinematic documentary photograph inside a small shop, cool light, muted colors, 35mm lens. A thick stack of worn green banknotes with a rubber band lying on a glass counter, close-up. Nobody in the picture.",
oficina_fone="Cinematic documentary photograph inside a small phone repair workshop, cool light, muted colors, 35mm lens. A repairman in a gray apron bent over a workbench under a lamp, opening a smartphone with a small screwdriver.",
)
json.dump(R,open('/home/user/v103/refaz.json','w'),ensure_ascii=False);print(len(R))
