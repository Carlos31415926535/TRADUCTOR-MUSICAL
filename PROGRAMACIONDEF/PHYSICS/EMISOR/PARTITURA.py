import re
import subprocess
import math
import tempfile
import os







def procesar_frecuencias(lista_frecuencias, nombre_archivo="partitura"):
   
    # ===== SUBFUNCIONES INTERNAS =====

    RUTA_LILYPOND = r"C:\Users\usuario\Desktop\Programacion\proyecto\lilypond-2.24.4-mingw-x86_64\lilypond-2.24.4\bin\lilypond.exe"


    NOTAS_FREQ = {
    "Sol3↓": ["", 193.362],
    "Sol3":  ["Y", 196.000],
    "Sol3↑": ["", 198.674],
    "La3↓": ["", 217.039],
    "La3":  ["L", 220.000],
    "La3↑": ["", 223.002],
    "Do4↓": ["E", 258.105],
    "Do4":  [" ", 261.626],
    "Do4↑": ["A", 265.195],
    "Re4↓": ["O", 289.712],
    "Re4":  ["N", 293.665],
    "Re4↑": ["S", 297.672],
    "Mi4↓": ["U", 325.191],
    "Mi4":  ["R", 329.628],
    "Mi4↑": ["I", 334.125],
    "Sol4↓": ["", 386.724],
    "Sol4":  ["", 392.000],
    "Sol4↑": ["", 397.348],
    "La4↓": ["", 434.078],
    "La4":  ["", 440.000],
    "La4↑": ["", 446.003],
    "Do5↓": ["", 516.208],
    "Do5":  ["", 523.251],
    "Do5↑": ["", 530.390],
    "Re5↓": ["", 579.425],
    "Re5":  ["", 587.330],
    "Re5↑": ["", 595.343]
}


    LETRA_ESP_A_ING = {
    "Do": "C",
    "Re": "D",
    "Mi": "E",
    "Fa": "F",
    "Sol": "G",
    "La": "A",
    "Si": "B"
}


    NOTE_MAP = {'C':'c','D':'d','E':'e','F':'f','G':'g','A':'a','B':'b'}
    def extraer_info_nota(nombre_nota):
        if nombre_nota.endswith('↑'):
            alteracion = '#'
            base = nombre_nota[:-1]
        elif nombre_nota.endswith('↓'):
            alteracion = 'b'
            base = nombre_nota[:-1]
        else:
            alteracion = ''
            base = nombre_nota


        letra = ''.join([c for c in base if c.isalpha()])
        octava = int(''.join([c for c in base if c.isdigit()]))


        return letra, alteracion, octava


    def nota_a_lilypond(letra, alteracion, octava):
        letra_ingles = LETRA_ESP_A_ING.get(letra)
        if letra_ingles is None:
            print(f"⚠️ Letra no reconocida: {letra}")
            return None


        base = NOTE_MAP.get(letra_ingles)
        if base is None:
            return None


        if alteracion == '#':
            acc = 'is'
        elif alteracion == 'b':
            acc = 'es'
        else:
            acc = ''


        if octava == 4:
            octava = 5
        elif octava == 5:
            octava = 6
        elif octava == 3:
            octava = 4


        if octava > 4:
            marcas = "'" * (octava - 4)
        elif octava < 4:
            marcas = "," * (4 - octava)
        else:
            marcas = ""


        return base + acc + marcas


    def frecuencia_a_nota_diccionario(freq):
        candidato = None
        menor_diferencia = float('inf')


        for nombre_nota, (label, f) in NOTAS_FREQ.items():
            diff = abs(f - freq)
            if diff < menor_diferencia:
                menor_diferencia = diff
                candidato = nombre_nota


        letra, alteracion, octava = extraer_info_nota(candidato)
        nota_lily = nota_a_lilypond(letra, alteracion, octava)
        if nota_lily is None:
            return None


        print(f"Frecuencia {freq} Hz asignada a {candidato} -> {nota_lily} (Δ={menor_diferencia:.3f})")
        return nota_lily + "4"


    def leer_frecuencias_desde_archivo(ruta):
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
        except FileNotFoundError:
            print(f"❌ No se encontró el archivo: {ruta}")
            return []


        frecs_str = re.findall(r"[-+]?\d*\.\d+|\d+", contenido)
        frecs = []
        for fstr in frecs_str:
            try:
                v = float(fstr)
                if v > 0:
                    frecs.append(v)
            except:
                pass
        return frecs


    def generar_partitura(ruta_txt, nombre_archivo="partitura"):
        lista_frecs = leer_frecuencias_desde_archivo(ruta_txt)
        if not lista_frecs:
            print("❌ No se pudieron leer frecuencias del archivo.")
            return None


        notas = []
        for f in lista_frecs:
            n = frecuencia_a_nota_diccionario(f)
            if n:
                notas.append(n)


        if not notas:
            print("❌ No se generaron notas.")
            return None


        ly_body = " ".join(notas)


        contenido_ly = f"""\\version "2.24.0"
\\header {{ title = "Partitura generada con Python" }}
\\score {{
  \\new Staff {{
    {ly_body}
  }}
  \\layout {{ }}
}}
"""


        archivo_ly = f"{nombre_archivo}.ly"
        with open(archivo_ly, "w", encoding="utf-8") as f:
            f.write(contenido_ly)


        print(f"📄 Archivo {archivo_ly} creado.")


        try:
            subprocess.run([RUTA_LILYPOND, archivo_ly], check=True)
            print(f"🎵 PDF generado: {nombre_archivo}.pdf")
        except Exception as e:
            print("❌ Error al ejecutar LilyPond:", e)


        return archivo_ly


    # ===== PASO 1: Crear un archivo temporal con la lista de frecuencias =====
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".txt", mode="w", encoding="utf-8")
    for f in lista_frecuencias:
        tmp.write(str(f) + "\n")
    tmp.close()


    ruta_generada = tmp.name
    print(f"📌 Archivo temporal generado con frecuencias: {ruta_generada}")


    # ===== PASO 2: Usar ese archivo dentro del proceso general =====
    archivo_ly = generar_partitura(ruta_generada, nombre_archivo)


    return ruta_generada, archivo_ly





