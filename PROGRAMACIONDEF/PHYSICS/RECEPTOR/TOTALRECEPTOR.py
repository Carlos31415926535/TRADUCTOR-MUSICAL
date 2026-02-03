from PHYSICS.RECEPTOR.TRADUCTOR import RECIBIR
from PHYSICS.RECEPTOR.ESCUCHADOR import robeiniesta
from PHYSICS.RECEPTOR.PARTITURAINVERSA import procesar_ly
def strummermasquerobeiniesta(CODIGODELAMATRIZ):
    melodia=robeiniesta()
    return RECIBIR(melodia,CODIGODELAMATRIZ)
def dadalapartitura(ruta,CODIGODELAMATRIZ):
  melodia=RECIBIR(procesar_ly(ruta),CODIGODELAMATRIZ)
  return melodia