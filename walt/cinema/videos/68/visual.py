# identidade do 68: quatro histórias (a queda, o site falso, a conta do mês, o botão escondido), letreiro coral
import json
L=json.load(open('shots.json'))
lista=[["The squeeze","side button + volume"],["Emergency contacts","in Health"],["Medical ID","Show When Locked"],["Check In","in Messages"],["Crash Detection","iPhone 14 and newer"],["Fraudulent Website Warning","Safari"],["Block Pop-ups","Safari"],["Your subscriptions","Settings › your name"],["Purchase History","App Store › your picture"],["Refunds","reportaproblem.apple.com"],["Face ID for purchases","Face ID & Passcode"],["Back Tap","knock twice, knock 3 times"],["Action Button","flashlight"],["Space bar","hold it: a mouse pad"]]
json.dump(dict(cor='#FF9A6B',rotulo='STORY',total=5,titulo_lista='Everything you <b>set up today</b>',lista=lista,ambiente={'e39_lago':'rua','e44_noite':'rua','e46_batida':'rua','e218_estac':'rua','e203_cardapio':'bar','e26_central':'bar','e171_golpe':'bar','e64_jogo':'bar'},musicas=[[1,'Dreamy_Flashback'],[9,'Wholesome'],[26,'Dreamy_Flashback'],[39,'Windswept'],[54,'Porch_Swing_Days_-_slower'],[61,'Investigations'],[75,'Sneaky_Snitch'],[89,'Somewhere_Sunny'],[104,'Bossa_Antigua'],[121,'Life_of_Riley'],[145,'Local_Forecast_-_Elevator'],[161,'Easy_Lemon'],[185,'Fluffing_a_Duck'],[199,'Carefree'],[218,'Laid_Back_Guitars'],[234,'Daily_Beetle'],[250,'Wholesome']]),open('visual.json','w'))
INI=[(1,'e07_sol'),(9,'e07_sol'),(21,'e26_central'),(28,'e59_abraco'),(35,'e37_caneta'),(39,'e39_lago'),(46,'e46_batida'),(50,'e50_deserto'),(54,'e07_sol'),(61,'e61_gemeas'),(66,'e66_jornal'),(69,'e61_gemeas'),(81,'e61_gemeas'),(89,'e94_muro'),(99,'e100_sapatos'),(104,'e106_digital'),(112,'e114_vassoura'),(121,'e122_envelope'),(145,'e177_pote'),(156,'e156_cofre'),(161,'e161_devolve'),(171,'e122_envelope'),(185,'e186_batida'),(199,'e187_remedio'),(207,'e213_mostra'),(218,'e218_estac'),(225,'e225_igreja'),(228,'e229_corredor'),(234,'e215_bolo'),(239,'e239_dedos'),(244,'e250_festa')]
ant=0
for s in L:
    s['bg']=[b for n,b in INI if n<=s['n']][-1]
    if s['tipo']=='placar': s['anterior']=ant;ant=s['k']
json.dump(L,open('shots.json','w'))
