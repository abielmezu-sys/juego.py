# ================================
# IMPORTACIÓN DE LIBRERÍAS
# ================================

import pygame      # Librería utilizada para crear juegos y manejar gráficos
import random      # Librería utilizada para generar valores aleatorios

# Inicializa todos los módulos de pygame
pygame.init()


# ================================
# CONFIGURACIÓN DE LA VENTANA
# ================================

ANCHO = 380   # Ancho de la ventana del juego
ALTO = 600    # Alto de la ventana del juego

# Se crea la ventana del juego con el tamaño definido
pantalla = pygame.display.set_mode((ANCHO, ALTO))

# Título que aparecerá en la ventana
pygame.display.set_caption("ABIEL-TETRIS")


# ================================
# CONFIGURACIÓN DEL TABLERO
# ================================

TAM = 30   # Tamaño de cada bloque del juego (30x30 píxeles)

# Número de columnas del tablero
COLUMNAS = ANCHO // TAM

# Número de filas del tablero
FILAS = ALTO // TAM


# ================================
# DEFINICIÓN DE COLORES
# ================================

NEGRO = (0,0,0)         # Color del fondo
BLANCO = (255,255,255)  # Color del texto

# Lista de colores para las piezas
COLORES = [
    (0,255,255),   # Celeste
    (255,255,0),   # Amarillo
    (128,0,128),   # Morado
    (0,255,0),     # Verde
    (255,0,0),     # Rojo
    (0,0,255),     # Azul
    (255,165,0)    # Naranja
]


# ================================
# DEFINICIÓN DE LAS PIEZAS TETRIS
# ================================

# Cada número 1 representa un bloque visible
FIGURAS = [
    [[1,1,1,1]],            # Línea
    [[1,1],[1,1]],          # Cuadrado
    [[0,1,0],[1,1,1]],      # T
    [[1,1,0],[0,1,1]],      # Z
    [[0,1,1],[1,1,0]],      # S
    [[1,0,0],[1,1,1]],      # L
    [[0,0,1],[1,1,1]]       # J
]


# ================================
# CREACIÓN DEL TABLERO
# ================================

# Se crea una matriz llena de ceros que representa el tablero vacío
tablero = [[0 for _ in range(COLUMNAS)] for _ in range(FILAS)]


# ================================
# CONFIGURACIÓN DE FUENTE
# ================================

# Fuente utilizada para mostrar texto
fuente = pygame.font.SysFont("Arial",20)


# ================================
# VARIABLES DE PUNTUACIÓN
# ================================

puntos = 0   # Guarda el puntaje del jugador
lineas = 0   # Guarda el número de líneas eliminadas


# Reloj del juego para controlar la velocidad
clock = pygame.time.Clock()


# ================================
# PANTALLA DE INICIO
# ================================

def pantalla_inicio():

    inicio = True

    fuente_titulo = pygame.font.SysFont("Arial",40)
    fuente_texto = pygame.font.SysFont("Arial",20)

    # Bucle que mantiene la pantalla inicial
    while inicio:

        pantalla.fill(NEGRO)

        # Texto del título
        titulo = fuente_titulo.render("ABIEL-TETRIS", True, BLANCO)

        # Texto de instrucciones
        texto = fuente_texto.render("Presiona ESPACIO para jugar", True, BLANCO)

        pantalla.blit(titulo,(60,250))
        pantalla.blit(texto,(45,320))

        pygame.display.update()

        # Detecta eventos del teclado o cerrar ventana
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    inicio = False


# ================================
# CREAR NUEVA PIEZA
# ================================

def nueva_figura():

    # Selecciona una figura aleatoria
    forma = random.choice(FIGURAS)

    # Selecciona un color aleatorio
    color = random.randint(0,len(COLORES)-1)

    # Devuelve un diccionario con los datos de la pieza
    return {
        "forma": forma,
        "color": color,
        "x": COLUMNAS//2 - len(forma[0])//2,
        "y": 0
    }


# Se crea la primera figura del juego
figura = nueva_figura()


# ================================
# CONTROL DE CAÍDA
# ================================

caida = 0
velocidad = 500


# ================================
# DIBUJAR TABLERO
# ================================

def dibujar_tablero():

    for y in range(FILAS):
        for x in range(COLUMNAS):

            if tablero[y][x]:

                pygame.draw.rect(
                    pantalla,
                    COLORES[tablero[y][x]-1],
                    (x*TAM,y*TAM,TAM,TAM)
                )


# ================================
# DIBUJAR PIEZA ACTUAL
# ================================

def dibujar_figura(fig):

    forma = fig["forma"]

    for y in range(len(forma)):
        for x in range(len(forma[y])):

            if forma[y][x]:

                pygame.draw.rect(
                    pantalla,
                    COLORES[fig["color"]],
                    ((fig["x"]+x)*TAM,(fig["y"]+y)*TAM,TAM,TAM)
                )


# ================================
# DETECTAR COLISIONES
# ================================

def colision(fig):

    forma = fig["forma"]

    for y in range(len(forma)):
        for x in range(len(forma[y])):

            if forma[y][x]:

                nx = fig["x"] + x
                ny = fig["y"] + y

                if nx < 0 or nx >= COLUMNAS or ny >= FILAS:
                    return True

                if ny >= 0 and tablero[ny][nx]:
                    return True

    return False


# ================================
# FIJAR PIEZA EN EL TABLERO
# ================================

def fijar_figura(fig):

    forma = fig["forma"]

    for y in range(len(forma)):
        for x in range(len(forma[y])):

            if forma[y][x]:

                tablero[fig["y"]+y][fig["x"]+x] = fig["color"]+1


# ================================
# ELIMINAR LÍNEAS COMPLETAS
# ================================

def limpiar_lineas():

    global tablero
    global puntos
    global lineas

    nuevas = []
    eliminadas = 0

    for fila in tablero:

        if 0 not in fila:
            eliminadas += 1
        else:
            nuevas.append(fila)

    for i in range(eliminadas):
        nuevas.insert(0,[0]*COLUMNAS)

    tablero = nuevas

    lineas += eliminadas
    puntos += eliminadas * 100


# ================================
# ROTAR PIEZA
# ================================

def rotar(fig):

    fig["forma"] = [list(row) for row in zip(*fig["forma"][::-1])]


# ================================
# VERIFICAR GAME OVER
# ================================

def game_over():

    for x in range(COLUMNAS):
        if tablero[0][x] != 0:
            return True

    return False


# ================================
# MOSTRAR MENSAJE FINAL
# ================================

def mostrar_game_over():

    pantalla.fill(NEGRO)

    fuente_grande = pygame.font.SysFont("Arial",40)

    texto = fuente_grande.render("GAME OVER",True,BLANCO)

    pantalla.blit(texto,(30,280))

    pygame.display.update()

    pygame.time.delay(3000)



# MOSTRAR PANTALLA INICIAL


pantalla_inicio()


# ================================
# GAME LOOP (CICLO DEL JUEGO)
# ================================

running = True

while running:

    tiempo = clock.get_rawtime()
    clock.tick()
    caida += tiempo

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                figura["x"] -= 1
                if colision(figura):
                    figura["x"] += 1

            if event.key == pygame.K_RIGHT:
                figura["x"] += 1
                if colision(figura):
                    figura["x"] -= 1

            if event.key == pygame.K_DOWN:
                figura["y"] += 1
                if colision(figura):
                    figura["y"] -= 1

            if event.key == pygame.K_UP:
                rotar(figura)

                if colision(figura):
                    rotar(figura)
                    rotar(figura)
                    rotar(figura)


    if caida > velocidad:

        figura["y"] += 1

        if colision(figura):

            figura["y"] -= 1

            fijar_figura(figura)

            limpiar_lineas()

            figura = nueva_figura()

            if game_over():
                mostrar_game_over()
                running = False

        caida = 0


    pantalla.fill(NEGRO)

    dibujar_tablero()
    dibujar_figura(figura)

    texto1 = fuente.render("Puntos: "+str(puntos),True,BLANCO)
    texto2 = fuente.render("Lineas: "+str(lineas),True,BLANCO)

    pantalla.blit(texto1,(5,5))
    pantalla.blit(texto2,(5,30))

    pygame.display.update() #CON ESTA FUNCION ACTIALIZAMOS LA PANTALLA PARA VER LOS CAMBIOS REALISADOS 

pygame.quit()