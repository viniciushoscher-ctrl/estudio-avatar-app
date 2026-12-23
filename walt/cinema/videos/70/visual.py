# identidade do 70: aula de iniciante, casa clara, letreiro âmbar. Fundo desfocado por lição.
import json
L=json.load(open('shots.json'))
lista=[["Buttons","tap to open, swipe up for home"],["Bigger letters","Bold Text, Text Size"],["Wi-Fi","and the battery percentage"],["Calls","Screen Unknown Callers"],["Previews","only When Unlocked"],["Texting","Undo Send, pins, microphone"],["Control Center","top right corner, slide down"],["Camera","Recently Deleted: 30 days"],["Updates and backup","automatic, iCloud Backup on"],["Passcode","Stolen Device Protection"],["Emergency SOS","and your Medical ID"],["Frozen?","volume up, down, side button"],["Action button","flashlight. Tracking: off"]]
json.dump(dict(cor='#FFC233',rotulo='LESSON',total=19,titulo_lista='Your first iPhone, <b>set up</b>',lista=lista,ambiente={'c42_cafe':'bar','c97_cardapio':'bar','c52_jantar':'bar','c59_central':'bar','c81_barulho':'rua','c43_morta':'rua','c134_bolsa':'rua','c149_carro':'rua'},musicas=[[1,'Carefree'],[13,'Wholesome'],[44,'Laid_Back_Guitars'],[72,'Easy_Lemon'],[94,'Windswept'],[118,'Dreamy_Flashback'],[134,'Bossa_Antigua'],[162,'Wholesome']]),open('visual.json','w'))
INI=[(1,'c05_acucar'),(27,'c31_oculos'),(37,'c37_roteador'),(44,'c51_noite'),(53,'c54_antigo'),(63,'c87_agenda'),(73,'c05_acucar'),(83,'c37_roteador'),(87,'c87_agenda'),(94,'c28_controle'),(102,'c105_cao'),(108,'c54_antigo'),(112,'c19_caixa'),(115,'c37_roteador'),(123,'c51_noite'),(135,'c140_porta'),(146,'c54_antigo'),(155,'c19_caixa'),(163,'c05_acucar'),(169,'c31_oculos')]
ant=0
for s in L:
    s['bg']=[b for n,b in INI if n<=s['n']][-1]
    if s['tipo']=='placar': s['anterior']=ant;ant=s['k']
json.dump(L,open('shots.json','w'))
