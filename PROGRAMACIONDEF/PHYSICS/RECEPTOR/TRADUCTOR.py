from PHYSICS.RECEPTOR.DESCIFRARMENSAJE import INVERSO, DESCIFRAR
from PHYSICS.RECEPTOR.SISTEMAASOCIADO import SISTEMAASOCIADO
def RECIBIR(lista,codigodelamatriz):#codigodelamatriz es un string
    numeroasociadocifrado=""
    NOTASINV = {'Sol3↑': 0, 'La3↓': 1, 'La3': 2, 'La3↑': 3, 'Do4↓': 4, 'Do4': 5, 'Do4↑': 6, 'Re4↓': 7, 'Re4': 8, 'Re4↑': 9}
    SISTEMAFRECUENCIASINV = {193.362: 'Sol3↓', 196.0: 'Sol3', 198.674: 'Sol3↑', 217.039: 'La3↓', 220.0: 'La3', 223.002: 'La3↑', 258.105: 'Do4↓', 261.626: 'Do4', 265.195: 'Do4↑', 289.712: 'Re4↓', 293.665: 'Re4', 297.672: 'Re4↑', 325.191: 'Mi4↓', 329.628: 'Mi4', 334.125: 'Mi4↑', 386.724: 'Sol4↓', 392.0: 'Sol4', 397.348: 'Sol4↑', 434.078: 'La4↓', 440.0: 'La4', 446.003: 'La4↑', 516.208: 'Do5↓', 523.251: 'Do5', 530.39: 'Do5↑', 579.425: 'Re5↓', 587.33: 'Re5', 595.343: 'Re5↑'}
    for i in range(0,28):
     numeroasociadocifrado+=str(NOTASINV[SISTEMAFRECUENCIASINV[lista[i]]])
    numeroasociado=DESCIFRAR(str(numeroasociadocifrado),str(codigodelamatriz))
    if numeroasociado==0:
       return "Código incorrecto"
    numeroasociado=int(numeroasociado)
    SISTEMA=SISTEMAASOCIADO(numeroasociado)
    SISTEMAINV=INVERSO(SISTEMA)
    texto=""
    for i in range(28,len(lista)):
       texto+=SISTEMAINV[SISTEMAFRECUENCIASINV[lista[i]]]
    return texto