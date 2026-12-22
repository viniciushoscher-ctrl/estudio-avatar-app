# identidade do 83: a limpeza do sótão da June, nove caixas, balança com o espaço livre, letreiro verde
import json
L=json.load(open('shots.json'))
lista=[["Recently Deleted","empty the trash"],["Duplicates","merge them"],["Long videos","and old screenshots"],["Optimize iPhone Storage","you keep every picture"],["Offload Unused Apps","Settings › Apps › App Store"],["Messages","big attachments, its own trash"],["Downloads, and Safari","what you can get again"],["Smaller new videos","Camera › Record Video › 1080p"]]
json.dump(dict(cor='#A6F06B',rotulo='BOX',total=9,titulo_lista='The whole attic, <b>on one page</b>',lista=lista,ambiente={'f13_june':'bar','f41_peru':'bar','f44_concerto':'bar','f73_coral':'bar','f139_casamento':'bar','f80_amigos':'rua','f111_mudanca':'rua','f89_esquilo':'rua','f78_porta':'rua'},musicas=[[1,'Wholesome'],[17,'Carefree'],[25,'Porch_Swing_Days_-_slower'],[38,'Life_of_Riley'],[53,'Dreamy_Flashback'],[62,'Fluffing_a_Duck'],[71,'Daily_Beetle'],[83,'Bossa_Antigua'],[91,'Sneaky_Snitch'],[102,'Local_Forecast_-_Elevator'],[108,'Laid_Back_Guitars'],[116,'Easy_Lemon'],[122,'Windswept'],[130,'Wholesome']]),open('visual.json','w'))
INI=[(1,'f01_sotao'),(9,'f07_escada'),(17,'f18_corredor'),(25,'f25_armarios'),(30,'f03_espelho'),(34,'f36_disco'),(38,'f38_meias'),(43,'f01_sotao'),(53,'f54_miniatura'),(57,'f58_dorme'),(62,'f62_teia'),(68,'f68_chaves'),(71,'f73_coral'),(77,'f17_lixo'),(81,'f01_sotao'),(86,'f86_migalhas'),(88,'f89_esquilo'),(90,'f90_limpo'),(95,'f26_aluga'),(101,'f27_carteira'),(102,'f102_bancada'),(107,'f122_sofa'),(113,'f111_mudanca'),(124,'f66_album'),(127,'f127_quarto'),(130,'f90_limpo')]
ant=0
for s in L:
    s['bg']=[b for n,b in INI if n<=s['n']][-1]
    if s['tipo']=='placar': s['anterior']=min(ant,s['k']);ant=max(ant,s['k'])
json.dump(L,open('shots.json','w'))
