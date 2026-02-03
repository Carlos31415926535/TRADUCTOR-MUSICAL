from PHYSICS.EMISOR.TOTAL import emitirsonido
from PHYSICS.RECEPTOR.TOTALRECEPTOR import strummermasquerobeiniesta,dadalapartitura
import time
datos={"receptor_done":0,"receptormode":None,"action":0,"mode":None,"mensaje":None,"codigo":None,"codigo_receptor":None,"archivo":None}
def loopphysics(datos):
    si=0
    while True:
        if datos["mode"]=="emisor":
         if datos["action"]==1:
            datos["action"]=0
            emitirsonido(datos["mensaje"],datos["codigo"])
            
        elif datos["mode"]=="receptor":
         if datos["receptor_mode"]=="codigo":
            if datos["action"]==1:
              print("lo que sea")
              datos["action"]=0
              print (datos)
              datos["mensaje"]=strummermasquerobeiniesta(datos["codigo_receptor"])
              datos["receptor_done"]=1
         elif datos["receptor_mode"]=="archivo":
            if datos["action"]==1:
             datos["action"]=0
             datos["mensaje"]=dadalapartitura(datos["archivo"],datos["codigo_receptor"])
             datos["receptor_done"]=1
        time.sleep(0.25)
