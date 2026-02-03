#ESTO ES EL CONJUNTO DE TODAS LAS FUNCIONES QUE EMITEN, ESTO ES UNA FUNCION QUE DEVUELVE UNA LISTA DE FRECUENCIAS
from PHYSICS.EMISOR.GENERADORSISTEMA import PASARSISTEMA
from PHYSICS.EMISOR.NUMEROASOCIADO import NUMEROASOCIADO
from PHYSICS.EMISOR.CIFRAR import CIFRAR, INVERSO 
import sounddevice as sd
import numpy as np
fs=48000

def emitir(texto, codigodelamatriz,niteraciones=1000):
    LISTADEFRECUENCIAS=[]
    SISTEMA=PASARSISTEMA(texto,niteraciones)
    SISTEMAINV=INVERSO(SISTEMA)
    NUMEROSISTEMA=CIFRAR(NUMEROASOCIADO(SISTEMAINV),codigodelamatriz)
    if NUMEROSISTEMA==0:
        return "Esta combinación no se siente código, introduzca otra"
    NOTAS = {0: "Sol3↑",1: "La3↓",2: "La3",3: "La3↑",4: "Do4↓",5: "Do4",6: "Do4↑",7: "Re4↓",8: "Re4",9: "Re4↑"}
    SISTEMAFRECUENCIAS = {"Sol3↓": 193.362,"Sol3": 196.000,"Sol3↑": 198.674,"La3↓": 217.039,"La3": 220.000,"La3↑": 223.002,"Do4↓": 258.105,"Do4": 261.626,"Do4↑": 265.195,"Re4↓": 289.712,"Re4": 293.665,"Re4↑": 297.672,"Mi4↓": 325.191,"Mi4": 329.628,"Mi4↑": 334.125,"Sol4↓": 386.724,"Sol4": 392.000,"Sol4↑": 397.348,"La4↓": 434.078,"La4": 440.000,"La4↑": 446.003,"Do5↓": 516.208,"Do5": 523.251,"Do5↑": 530.390,"Re5↓": 579.425,"Re5": 587.330,"Re5↑": 595.343}
    for i in range(0,len(NUMEROSISTEMA)):
        LISTADEFRECUENCIAS+=[SISTEMAFRECUENCIAS[NOTAS[int(NUMEROSISTEMA[i])]]]
    for i in range(0,len(texto)):
        LISTADEFRECUENCIAS+=[SISTEMAFRECUENCIAS[SISTEMA[texto[i]]]]
    return LISTADEFRECUENCIAS
def melody(freqs, A=0.8):
    def sinwave(f, A=0.8, duration =4* 6000/48000, fs = 48000):
    # Ajustar duración a un número entero de ciclos
     cycles = round(f * duration)
     duration = cycles / f
     #Crear una lista con los el valor del tiempo(s) de cada sample
     times = np.linspace(0,duration,int(duration*fs),endpoint=False)
     #Ventana de Hann (mas o menos un fade)
     hann = np.hamming(len(times))**0.5
     return hann*np.array([A*np.sin(2*np.pi*f*t)for t in times ])
    waves = [sinwave(f*1.08695, A) for f in freqs]
    return np.concatenate(waves)