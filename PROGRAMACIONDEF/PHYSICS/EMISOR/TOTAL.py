from PHYSICS.EMISOR.EMISORDESONIDO import emitir, melody
import sounddevice as sd
from PHYSICS.EMISOR.PARTITURA import procesar_frecuencias
def emitirsonido(texto,codigo):
 notas=emitir(texto,codigo,niteraciones=1000)
 sd.play(melody(2*[1000]+ notas +[1000]))
 procesar_frecuencias(notas)
 print (notas)
 sd.wait()