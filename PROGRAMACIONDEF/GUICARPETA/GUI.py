import pygame
import sys

pygame.init()
print()
info = pygame.display.Info()  #Esta funcion, display.info obtiene informacion del ordenador para ajustar el tamaño de la pantalla a 
WIDTH, HEIGHT = info.current_w, info.current_h #Almacena el ancho y alto del monitor
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.NOFRAME) #Crea la ventana ocupando toda la pantalla sin bordes
pygame.display.set_caption("Emisor/Receptor") #Cambia el nombre de la GUI a Emisor/Receptor

# Colores con RGB
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
BLUE = (100, 149, 237)
RED = (255, 0, 0)

# Fuentes con las que escribimos
font = pygame.font.SysFont(None, 48)
font_small = pygame.font.SysFont(None, 36)

# Estados en los que nos podemos encontrar
mode = None  # "emisor" o "receptor"
receptor_mode = None  # "escuchar" o "archivo"
input_text = ""  #Para mensaje o archivo
second_input = "" #Para código
active_input = 0  # 0 = mensaje/archivo, 1 = código
error_message = ""

# Variables para almacenar lo introducido en Emisor
mensaje_guardado = ""   #Almacena el mensaje del emisor
codigo_guardado = ""    #Almacena el código del emisor

# Variables para almacenar datos del receptor
codigo_receptor_guardado = ""
archivo_receptor_guardado = ""

# Variables para saber si se ha pulsado PLAY
play_emisor = False
play_receptor_codigo = False
play_receptor_archivo = False

# Variable que indica si el receptor ha terminado de escuchar y procesar
receptor_done = False  #Empieza en False

# Variable que almacenará el mensaje final descifrado
mensaje_final = ""  #Se mostrará en la pantalla final

# ---------------- FUNCIONES PARA OTRAS PARTES DEL PROGRAMA ---------------- #

def get_mode():
    return mode

def get_emisor_data():
    return mensaje_guardado, codigo_guardado

def get_receptor_codigo():
    return codigo_receptor_guardado

def get_receptor_archivo():
    return archivo_receptor_guardado

# -------------------------------------------------------------------------- #

def render_multiline_text(text, box, font, color):
    '''Esta funcion recibe como argumentos el texto que escribimos, la caja en la que escribimos y el color y tamaño.'''
    words = text.split(" ")
    lines = []
    current_line = ""
    for word in words:
        candidate = (current_line + word + " ")
        if font.render(candidate, True, color).get_width() <= box.width - 10:
            current_line = candidate
        else:
            lines.append(current_line)
            current_line = word + " "
    lines.append(current_line)

    y_offset = box.y + 5
    for line in lines:
        line_surface = font.render(line, True, color)
        screen.blit(line_surface, (box.x+5, y_offset))
        y_offset += font.get_height()
        if y_offset > box.y + box.height - font.get_height():
            break

def draw_main_menu():
    '''Esta funcion dibuja los botones del menú principal.'''
    title = font.render("Selecciona modo:", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT//4))

    button_emisor = pygame.Rect(WIDTH//2 - 300, HEIGHT//2 - 60, 240, 100)
    button_receptor = pygame.Rect(WIDTH//2 + 60, HEIGHT//2 - 60, 240, 100)

    pygame.draw.rect(screen, GRAY, button_emisor)
    pygame.draw.rect(screen, GRAY, button_receptor)

    text_emisor = font.render("Emisor", True, BLACK)
    text_receptor = font.render("Receptor", True, BLACK)

    screen.blit(text_emisor, ((button_emisor.x+(button_emisor.width-text_emisor.get_width())//2),(button_emisor.y+(button_emisor.height-text_emisor.get_height())//2)))

    screen.blit(text_receptor, ((button_receptor.x+(button_receptor.width-text_receptor.get_width())//2),(button_receptor.y+(button_receptor.height-text_receptor.get_height())//2)))

    return button_emisor, button_receptor

def draw_emisor():
    '''Pantalla del modo Emisor con título, caja de Mensaje, caja de Código y botón PLAY.'''
    title = font.render("Emisor", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))

    # Caja mensaje
    msg_box = pygame.Rect(WIDTH//2 - 500, HEIGHT//2 - 230, 1000, 220)
    pygame.draw.rect(screen, WHITE, msg_box, 0)
    pygame.draw.rect(screen, BLACK, msg_box, 3)
    screen.blit(font.render("Mensaje:", True, BLACK), (msg_box.x, msg_box.y - 50))
    render_multiline_text(input_text, msg_box, font_small, BLUE)

    # Caja código
    code_box = pygame.Rect(WIDTH//2 - 500, HEIGHT//2 + 40, 1000, 80)
    pygame.draw.rect(screen, WHITE, code_box, 0)
    pygame.draw.rect(screen, BLACK, code_box, 3)
    screen.blit(font.render("Código:", True, BLACK), (code_box.x, code_box.y - 50))
    render_multiline_text(second_input, code_box, font_small, BLUE)

    if error_message:
        err = font.render(error_message, True, RED)
        screen.blit(err, (WIDTH//2 - err.get_width()//2, HEIGHT - 100))

    # Botón PLAY
    button_play = pygame.Rect(WIDTH//2 - 120, code_box.y + 140, 240, 100)
    pygame.draw.rect(screen, GRAY, button_play)
    text_play = font.render("PLAY", True, BLACK)
    screen.blit(text_play, (button_play.x+(button_play.width-text_play.get_width())//2,button_play.y+(button_play.height-text_play.get_height())//2))

    return msg_box, code_box, button_play

def draw_receptor_select():
    '''Pantalla intermedia del modo Receptor con título Seleccione y dos botones: Escuchar y Archivo.'''
    title = font.render("Seleccione", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))

    button_codigo = pygame.Rect(WIDTH//2 - 300, HEIGHT//2 - 60, 240, 100)
    button_archivo = pygame.Rect(WIDTH//2 + 60, HEIGHT//2 - 60, 240, 100)

    pygame.draw.rect(screen, GRAY, button_codigo)
    pygame.draw.rect(screen, GRAY, button_archivo)

    text_codigo = font.render("Escuchar", True, BLACK)
    text_archivo = font.render("Archivo", True, BLACK)

    screen.blit(text_codigo, (button_codigo.x+(button_codigo.width-text_codigo.get_width())//2,button_codigo.y+(button_codigo.height-text_codigo.get_height())//2))

    screen.blit(text_archivo, (button_archivo.x+(button_archivo.width-text_archivo.get_width())//2,(button_archivo.y+(button_archivo.height-text_archivo.get_height())//2)))

    return button_codigo, button_archivo

def draw_receptor_codigo():
    '''Pantalla del modo Receptor para introducir Código (Escuchar).'''
    title = font.render("Receptor - Escuchar", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))

    code_box = pygame.Rect(WIDTH//2 - 500, HEIGHT//2 - 40, 1000, 80)
    pygame.draw.rect(screen, WHITE, code_box, 0)
    pygame.draw.rect(screen, BLACK, code_box, 3)
    screen.blit(font.render("Código:", True, BLACK), (code_box.x, code_box.y - 50))
    render_multiline_text(input_text, code_box, font_small, BLUE)

    button_play = pygame.Rect(WIDTH//2 - 120, code_box.y + 140, 240, 100)
    pygame.draw.rect(screen, GRAY, button_play)
    text_play = font.render("PLAY", True, BLACK)
    screen.blit(text_play, (button_play.x+(button_play.width-text_play.get_width())//2,button_play.y+(button_play.height-text_play.get_height())//2))

    return code_box, button_play

def draw_receptor_archivo():
    '''Pantalla del modo Receptor para importar un archivo y además introducir un código.'''
    title = font.render("Receptor - Archivo", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 50))

    # Texto arrastrar archivo
    msg = font_small.render("Arrastre un archivo aquí", True, BLUE)
    screen.blit(msg, (WIDTH//2 - msg.get_width()//2, HEIGHT//2 - 180))

    # Caja archivo (ruta del archivo arrastrado)
    file_box = pygame.Rect(WIDTH//2 - 500, HEIGHT//2 - 120, 1000, 80)
    pygame.draw.rect(screen, WHITE, file_box, 0)
    pygame.draw.rect(screen, BLACK, file_box, 3)
    render_multiline_text(input_text, file_box, font_small, BLUE)

    # Texto "Código:" debajo de la caja de archivo
    label_codigo = font.render("Código:", True, BLACK)
    label_x = WIDTH//2 - 500
    label_y = file_box.y + file_box.height + 30
    screen.blit(label_codigo, (label_x, label_y))

    # Caja código debajo del texto "Código:"
    code_box = pygame.Rect(WIDTH//2 - 500, label_y + 50, 1000, 80)
    pygame.draw.rect(screen, WHITE, code_box, 0)
    pygame.draw.rect(screen, BLACK, code_box, 3)
    render_multiline_text(second_input, code_box, font_small, BLUE)

    # Botón PLAY debajo de la caja de código
    button_play = pygame.Rect(WIDTH//2 - 120, code_box.y + 140, 240, 100)
    pygame.draw.rect(screen, GRAY, button_play)
    text_play = font.render("PLAY", True, BLACK)
    screen.blit(text_play, (button_play.x+(button_play.width-text_play.get_width())//2,button_play.y+(button_play.height-text_play.get_height())//2))

    return file_box, code_box, button_play

def draw_receptor_final(datos):
    '''Pantalla final que muestra el mensaje descifrado y un botón para cerrar la GUI.'''
    title = font.render("Mensaje recibido", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 80))

    msg_box = pygame.Rect(WIDTH//2 - 600, HEIGHT//2 - 200, 1200, 400)
    pygame.draw.rect(screen, WHITE, msg_box, 0)
    pygame.draw.rect(screen, BLACK, msg_box, 3)

    render_multiline_text(datos["mensaje"], msg_box, font_small, BLUE)

    button_close = pygame.Rect(WIDTH//2 - 150, msg_box.y + msg_box.height + 60, 300, 100)
    pygame.draw.rect(screen, GRAY, button_close)
    text_close = font.render("Cerrar", True, BLACK)
    screen.blit(text_close, (button_close.x + (button_close.width - text_close.get_width())//2,button_close.y + (button_close.height - text_close.get_height())//2))

    return button_close
# ----------------------------- BUCLE PRINCIPAL ----------------------------- #
datos={"receptor_done":0,"receptor_mode":None,"action":0,"mode":None,"mensaje":None,"codigo":None,"codigo_receptor":None,"archivo":None}
def start_gui(datos):
    '''Esta función contiene el bucle principal de la GUI y controla toda la interacción del usuario'''
    global mode, receptor_mode, input_text, second_input, active_input
    global error_message, mensaje_guardado, codigo_guardado
    global play_emisor, play_receptor_codigo, play_receptor_archivo
    global codigo_receptor_guardado, archivo_receptor_guardado
    global receptor_done, mensaje_final

    while True:
        screen.fill(WHITE)

        # Si el receptor ha terminado, mostramos la pantalla final
        if datos["receptor_done"]==1:
            button_close = draw_receptor_final(datos)

        elif mode is None:
            button_emisor, button_receptor = draw_main_menu()

        elif mode == "emisor":
            msg_box, code_box, button_play_emisor = draw_emisor()

        elif mode == "receptor" and receptor_mode is None:
            button_codigo, button_archivo = draw_receptor_select()

        elif mode == "receptor" and receptor_mode == "codigo":
            code_box, button_play_receptor_codigo = draw_receptor_codigo()

        elif mode == "receptor" and receptor_mode == "archivo":
            file_box, code_box, button_play_receptor_archivo = draw_receptor_archivo()

        # --------------------------- EVENTOS --------------------------- #

        for event in pygame.event.get():  # En este for se acumulan los diferentes eventos que defino mas abajo
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN: #Si el evento es que el usuario pulsa una tecla
                if event.key == pygame.K_ESCAPE:  # Salir con ESC
                    pygame.quit()
                    sys.exit()

                # ---------------- EMISOR ---------------- #
                if mode == "emisor":
                    if event.key == pygame.K_RETURN:
                        if active_input == 0: #Si estamos escribiendo el mensaje
                            active_input = 1  #Pasamos a escribir el código
                            error_message = ""
                        elif active_input == 1: #Si estamos escribiendo el código
                            if len(second_input) == 16:
                                mensaje_guardado = input_text
                                codigo_guardado = second_input
                                error_message = ""
                            else:
                                error_message = "Código incorrecto"

                    elif event.key == pygame.K_BACKSPACE:
                        if active_input == 0:
                            input_text = input_text[:-1]
                        else:
                            second_input = second_input[:-1]

                    else:
                        if active_input == 0:  #Aqui se admiten letras para el mensaje
                            input_text += event.unicode
                        if event.unicode.isdigit(): #Solo se aceptan números en el código
                            if active_input == 1 and len(second_input) < 16:
                                second_input += event.unicode

                # ---------------- RECEPTOR: ESCUCHAR ---------------- #
                elif mode == "receptor" and receptor_mode == "codigo":
                    if event.key == pygame.K_RETURN:
                        if len(input_text) == 16:
                            error_message = ""
                        else:
                            error_message = "Código incorrecto"

                    elif event.key == pygame.K_BACKSPACE:
                        input_text = input_text[:-1]

                    else:
                        if event.unicode.isdigit() and len(input_text) < 16:
                            input_text += event.unicode

                # ---------------- RECEPTOR: ARCHIVO + CÓDIGO ---------------- #
                elif mode == "receptor" and receptor_mode == "archivo":
                    if event.key == pygame.K_BACKSPACE:
                        second_input = second_input[:-1]
                    else:
                        if event.unicode.isdigit() and len(second_input) < 16:
                            second_input += event.unicode

            # ---------------- CLICK DE RATÓN ---------------- #
            if event.type == pygame.MOUSEBUTTONDOWN:

                # ---------------- PANTALLA FINAL DEL RECEPTOR ---------------- #
                if datos["receptor_done"]==1:
                    if button_close.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

                # ---------------- MENÚ PRINCIPAL ---------------- #
                if mode is None and not receptor_done:
                    if button_emisor.collidepoint(event.pos):
                        mode = "emisor"
                        datos["mode"]="emisor"
                        input_text = ""
                        second_input = ""
                        active_input = 0
                        error_message = ""

                    elif button_receptor.collidepoint(event.pos):
                        mode = "receptor"
                        datos["mode"]="receptor"
                        receptor_mode = None
                        input_text = ""
                        second_input = ""
                        error_message = ""

                # ---------------- EMISOR ---------------- #
                elif mode == "emisor" and not receptor_done:
                    if button_play_emisor.collidepoint(event.pos):
                        datos["action"]=1
                        datos["mensaje"]=input_text
                        datos["codigo"]=second_input
                # ---------------- RECEPTOR: SELECCIÓN ---------------- #
                elif mode == "receptor" and receptor_mode is None and not receptor_done:
                    if button_codigo.collidepoint(event.pos):
                        receptor_mode = "codigo"
                        datos["receptor_mode"]="codigo"
                        input_text = ""
                        second_input = ""

                    elif button_archivo.collidepoint(event.pos):
                        receptor_mode = "archivo"
                        datos["receptor_mode"]="archivo"
                        input_text = ""      # ruta del archivo
                        second_input = ""    # código

                # ---------------- RECEPTOR: ESCUCHAR ---------------- #
                elif mode == "receptor" and receptor_mode == "codigo" and not receptor_done:
                    if button_play_receptor_codigo.collidepoint(event.pos):
                        datos["action"]=1
                        datos["codigo_receptor"]= input_text

                # ---------------- RECEPTOR: ARCHIVO ---------------- #
                elif mode == "receptor" and receptor_mode == "archivo" and not receptor_done:
                    if button_play_receptor_archivo.collidepoint(event.pos):
                        datos["action"]=1
                        datos["archivo"]= input_text      # ruta del archivo
                        datos["codigo_receptor"] = second_input     # código introducido

            # ---------------- ARCHIVO ARRASTRADO ---------------- #
            if event.type == pygame.DROPFILE: #Si se arrastra un archivo a la ventana
                ruta = event.file
                if mode == "receptor" and receptor_mode == "archivo" and not receptor_done:
                    input_text = ruta
        pygame.display.flip() #Esta linea sirve para que cada vez que se recorra el bucle, se refresque la pantalla.

# ----------------------------- EJECUCIÓN DIRECTA ----------------------------- #

if __name__ == "__main__":
    start_gui(datos)