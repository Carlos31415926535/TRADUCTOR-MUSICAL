import numpy as np
import sounddevice as sd
from scipy.signal import decimate
# import matplotlib.pyplot as plt  # ya no hace falta

# ==== PARÁMETROS ====
fs = 48000            # frec. muestreo del microfono
blocksize = 3000       
duration = blocksize / fs # duración real (0. s aprox)
device_index = 11
error = fs/blocksize #Error de fft
L = []
Notas = []
done = False

def freq_2_key(freq, diccionario):
    if isinstance(freq, (list, tuple)):
        return [freq_2_key(f, diccionario) for f in freq]

    f = float(freq)

    # devuelve la key (frecuencia teórica más cercana)
    key_cercana = min(diccionario.keys(), key=lambda k: abs(k - f))
    return key_cercana


dick= {
    130.81: 'Do2',
    193.362: 'Sol3↓',
    196.0: 'Sol3',
    198.674: 'Sol3↑',
    217.039: 'La3↓',
    220.0: 'La3',
    223.002: 'La3↑',
    258.105: 'Do4↓',
    261.626: 'Do4',
    265.195: 'Do4↑',
    289.712: 'Re4↓',
    293.665: 'Re4',
    297.672: 'Re4↑',
    325.191: 'Mi4↓',
    329.628: 'Mi4',
    334.125: 'Mi4↑',
    386.724: 'Sol4↓',
    392.0: 'Sol4',
    397.348: 'Sol4↑',
    434.078: 'La4↓',
    440.0: 'La4',
    446.003: 'La4↑',
    516.208: 'Do5↓',
    523.251: 'Do5',
    530.39: 'Do5↑',
    579.425: 'Re5↓',
    587.33: 'Re5',
    595.343: 'Re5↑',
    950.00 : 'Error'}

def freq_analycer(audio, fs):
    L=[]
    # señal original fs = 48000 y la paso a 16000hz para bajar el error de FFT
    audio_16k = decimate(audio, 3)  # 48000 / 3 = 16000 Hz
    audio = audio_16k
    fs = 16000
    
    # quitar DC
    audio = audio - np.mean(audio)
    
    # ventana de Hamming
    audio = audio * np.hamming(len(audio))
    
    # FFT real
    fft = np.fft.rfft(audio)
    
    # magnitud del espectro (fft devuelve numeros complejos), esto reales
    magn = np.abs(fft)
    
    idx_max = np.argmax(magn)
    #discrimina si la frecuencia suena bajo
    if magn[idx_max] < 0.00001:  # ajusta este valor si hace falta
        return 0.0
    
    # lista de frecuencias asociadas a cada bin
    freqs = np.fft.rfftfreq(len(audio), d=1/fs)

    # Interpolación
    k = np.argmax(magn)
    a = magn[k-1]
    b = magn[k]
    c = magn[k+1]
    denom = (a - 2*b + c)
    if denom == 0:
        delta = 0.0
    else:
        # Delta es el desplazamiento que hay entre el máximo real
        # y el que me da la FFT (en proporción a los bins)
        delta = (a - c) / (2 * denom)

    # (freqs[1] - freqs[0]) distancia entre bins
    return freqs[k] + delta * (freqs[1] - freqs[0])

def hay_n_cercanos(L, n, tolerancia=1.5):  #L = lista de freqcuencias recibidas
    L = [x for x in L if x != 0]           #n = numero de frecuencias que debe de haber recibido para que devuelva la frecuencia mas
                                           #    repetida si tiene n-1 cercanos
    for x0 in L:
        cercanos = sum(abs(x - x0) < tolerancia for x in L)
        if cercanos >= n-2 and len(L) >= n :
            return True, x0, cercanos
    
    return False, None, 0

def callback(indata, frames, time, status):
    global L, Notas, done, NotasAproximadas
    if done:
        return
    block = indata[:, 0] 
    freq = freq_analycer(block, fs)
    if 20 < freq < 2000:
        #print("frequency detected:", freq)
        L.append(freq)
        ok, f, entero = hay_n_cercanos(L, n = 6)
        if ok:     #Si detecta mas de n frecuencias cercanas, devuelve el valor entero de la media 
            if f>950 and Notas[0]>950 and len(Notas)>16:
                done = True
                #print(freq_2_key(Notas,dick))
                #print(Notas, len(Notas))
                NotasAproximadas = freq_2_key(Notas,dick)
                Notas.clear()
            if f>950:
                Notas.clear() 
            print(f)
            Notas.append(f)
            L.clear()

def robeiniesta():
    global done, NotasAproximadas
    print("listening")
    with sd.InputStream(device=device_index,
                        callback=callback,
                        samplerate=fs,
                        channels=1,
                        blocksize=blocksize):
        while not done:
            sd.sleep(int(duration * 1000))
    NotasAproximadas = [n for n in NotasAproximadas if n != 950.00]
    print (NotasAproximadas)
    return NotasAproximadas




