import re
import os

def procesar_ly(ruta_ly):

    # Diccionario con notas, etiquetas y frecuencias (Hz)
    dicc_frecuencias = {
        "Sol3↓": ["", 193.362], "Sol3":  ["Y", 196.000], "Sol3↑": ["", 198.674],
        "La3↓": ["", 217.039], "La3":  ["L", 220.000], "La3↑": ["", 223.002],
        "Do4↓": ["E", 258.105], "Do4":  [" ", 261.626], "Do4↑": ["A", 265.195],
        "Re4↓": ["O", 289.712], "Re4":  ["N", 293.665], "Re4↑": ["S", 297.672],
        "Mi4↓": ["U", 325.191], "Mi4":  ["R", 329.628], "Mi4↑": ["I", 334.125],
        "Sol4↓": ["", 386.724], "Sol4":  ["", 392.000], "Sol4↑": ["", 397.348],
        "La4↓": ["", 434.078], "La4":  ["", 440.000], "La4↑": ["", 446.003],
        "Do5↓": ["", 516.208], "Do5":  ["", 523.251], "Do5↑": ["", 530.390],
        "Re5↓": ["", 579.425], "Re5":  ["", 587.330], "Re5↑": ["", 595.343]
    }

    ly_a_europeo = {
        "c": "Do", "d": "Re", "e": "Mi",
        "f": "Fa", "g": "Sol", "a": "La", "b": "Si"
    }

    PATRON_NOTA = re.compile(
        r"\b([a-g])(es|is)?([',]*)(\d+)"
    )

    def leer_notas_ly(ruta_ly, ly_a_europeo):
        with open(ruta_ly, "r", encoding="utf-8") as f:
            contenido = f.read()

        coincidencias = PATRON_NOTA.findall(contenido)
        resultados = []
        for nota_base, alteracion, octavas, _ in coincidencias:
            if alteracion == "is":
                modificacion = "↑"
            elif alteracion == "es":
                modificacion = "↓"
            else:
                modificacion = ""

            nota_eur = ly_a_europeo.get(nota_base)

            octava = 3
            for c in octavas:
                if c == "'": 
                    octava += 1
                elif c == ",":
                    octava -= 1

            resultados.append(f"{nota_eur}{octava}{modificacion}")

        return resultados


    def obtener_frecuencia(nota):
        for sufijo in ["", "↑", "↓"]:
            clave = nota if nota.endswith(("↑","↓")) else nota+sufijo
            if clave in dicc_frecuencias:
                return dicc_frecuencias[clave][1]
        return None


    # --- PROCESO PRINCIPAL ---
    if not os.path.exists(ruta_ly):
        print("❌ No existe el archivo .ly proporcionado.")
        return None

    ruta_salida_notayfrecuencia = "notayfrecuencia.txt"
    ruta_salida_frecuencias = "frecuencias_salida.txt"

    notas_convertidas = leer_notas_ly(ruta_ly, ly_a_europeo)

    lineas_notayfrecuencia = []
    lista_frecuencias = []

    for nota in notas_convertidas:
        freq = obtener_frecuencia(nota)
        if freq is not None:
            lineas_notayfrecuencia.append(f"{nota}: {freq}")
            lista_frecuencias.append(freq)
        else:
            lineas_notayfrecuencia.append(f"{nota}: frecuencia no encontrada")

    with open(ruta_salida_notayfrecuencia, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas_notayfrecuencia))

    with open(ruta_salida_frecuencias, "w", encoding="utf-8") as f:
        f.write(", ".join(str(f) for f in lista_frecuencias))

    print("Archivos generados:")
    print("-", ruta_salida_notayfrecuencia)
    print("-", ruta_salida_frecuencias)

    # 👉 devuelve la lista de Python
    return lista_frecuencias

frecs = procesar_ly(r"C:\Users\usuario\Desktop\Programacion\partitura.ly")
print(frecs)