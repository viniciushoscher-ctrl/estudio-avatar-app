# identidade do 73: visita pela casa dos ajustes, letreiro azul-claro, etiquetas SET IT / CHECK IT / LEAVE IT
import json
L=json.load(open('shots.json'))
lista=[["Bigger letters","Bold Text, Text Size"],["Battery","percentage on, 80% limit"],["Automatic Updates","General › Software Update"],["AirDrop","Contacts Only"],["Show Previews","When Unlocked"],["A real passcode","and Stolen Device Protection"],["Emergency SOS","and your Medical ID"],["Tracking off","Location: look once a year"],["iCloud Backup on","and Find My on"],["Screen Unknown Callers","Apps › Phone"]]
json.dump(dict(cor='#5CD6FF',rotulo='STOP',total=23,titulo_lista='The settings <b>that matter</b>',lista=lista,ambiente={'d23_aeroporto':'bar','d47_mesa':'bar','d74_sherry':'bar','d100_cozinha':'bar','d119_ambul':'rua','d129_seguido':'rua','d25_caminhonete':'rua'},musicas=[[1,'Local_Forecast_-_Elevator'],[17,'Life_of_Riley'],[34,'Somewhere_Sunny'],[48,'Bossa_Antigua'],[66,'Carefree'],[82,'Porch_Swing_Days_-_slower'],[99,'Laid_Back_Guitars'],[111,'Investigations'],[123,'Easy_Lemon'],[138,'Dreamy_Flashback'],[151,'I_Can_Feel_it_Coming'],[168,'Wholesome']]),open('visual.json','w'))
INI=[(1,'d11_painel'),(17,'d17_aviao'),(20,'d23_aeroporto'),(25,'d25_caminhonete'),(29,'d32_conta'),(34,'d38_painelcarro'),(40,'d40_gaveta'),(45,'d47_mesa'),(48,'d79_agua'),(56,'d01_corredor'),(60,'d60_olhos'),(66,'d67_chave'),(70,'d74_sherry'),(76,'d76_pisa'),(78,'d11_painel'),(82,'d84_noite'),(90,'d91_relogio'),(94,'d96_jornal'),(99,'d100_cozinha'),(104,'d105_dorme'),(107,'d79_agua'),(111,'d113_casamento'),(118,'d119_ambul'),(123,'d126_mapa'),(135,'d135_farmacia'),(138,'d07_porta'),(143,'d145_album'),(150,'d01_corredor'),(156,'d145_album'),(161,'d162_fumaca'),(163,'d164_robo'),(168,'d01_corredor'),(171,'d170_cafe')]
ant=0
for s in L:
    s['bg']=[b for n,b in INI if n<=s['n']][-1]
    if s['tipo']=='placar': s['anterior']=ant;ant=s['k']
json.dump(L,open('shots.json','w'))
