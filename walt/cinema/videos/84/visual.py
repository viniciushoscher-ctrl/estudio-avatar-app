# identidade do 84: a corrida contra o ladrão, dois relógios (vermelho dele, verde dela), placar THIEF x DOROTHY, letreiro lilás
import json
L=json.load(open('shots.json'))
lista=[["Borrow a phone","any phone"],["icloud.com/find","Mark As Lost"],["The phone company","stop the line"],["The bank","the number on your card"],["Apple password","and your email's, too"],["The police report","with the serial number"],["Don't remove it","from your account"],["The happy text","don't answer it"]]
json.dump(dict(cor='#D0B0FF',rotulo='STEP',total=8,duelo=['THIEF','DOROTHY'],titulo_lista='The first day, <b>in order</b>',lista=lista,ambiente={'g02_anda':'rua','g13_casacos':'rua','g13b_porta':'rua','g08_moedas':'bar','g03_ajuda':'bar','g36_tenta':'bar','g40_taxi':'rua','g33_onibus':'rua','g62_cafe':'bar','g67_almoco':'bar','g137_bar':'bar','g119_bici':'rua','g32_radar':'rua'},musicas=[[1,'Investigations'],[13,'Sneaky_Snitch'],[25,'Dreamy_Flashback'],[36,'Investigations'],[44,'Bossa_Antigua'],[52,'Sneaky_Snitch'],[61,'Local_Forecast_-_Elevator'],[67,'Life_of_Riley'],[75,'Investigations'],[85,'Porch_Swing_Days_-_slower'],[95,'Wholesome'],[104,'Laid_Back_Guitars'],[116,'Daily_Beetle'],[128,'Carefree'],[137,'Windswept']]),open('visual.json','w'))
INI=[(1,'g02_anda'),(8,'g08b_anel'),(13,'g13_casacos'),(16,'g03_ajuda'),(25,'g25_cafe'),(26,'g26_vao'),(32,'g32_radar'),(36,'g08b_anel'),(43,'g44_muffin'),(47,'g51_casa'),(52,'g55_caixa'),(56,'g51_casa'),(61,'g65_carta'),(68,'g71_caixas'),(75,'g75_loja'),(79,'g79_noite'),(85,'g65_carta'),(88,'g88_plantas'),(91,'g91_guarda'),(95,'g96_volta'),(104,'g31_neta'),(106,'g106_dois'),(113,'g113_ima'),(123,'g25_cafe'),(128,'g113_ima')]
ant=0;d=[0,0]
for s in L:
    s['bg']=[b for n,b in INI if n<=s['n']][-1]
    if s.get('duelo'): s['duelo0']=d;d=s['duelo']
    if s['tipo']=='placar': s['anterior']=ant;ant=s['k']
json.dump(L,open('shots.json','w'))
