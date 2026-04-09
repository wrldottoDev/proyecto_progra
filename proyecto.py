# Librerias
# -------------------------------------------------------------- #
import random 
import time
import os
import tty
import termios
import sys
import select
# -------------------------------------------------------------- #

# Constantes globales
# -------------------------------------------------------------- #

LETRAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DIRECCIONES = {
    "Facil":   [(0, 1), (1, 0)],                                                            # → ↓
    "Medio":   [(0, 1), (1, 0), (0, -1), (-1, 0)],                                          # → ↓ ← ↑
    "Dificil": [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, 1), (-1, -1), (1, -1)],      # todas
    "Extremo": [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, 1), (-1, -1), (1, -1)],      # todas
}

DIFICULTADES = {
    "Facil": (10, 10),
    "Medio": (12, 12),
    "Dificil": (15, 15),
    "Extremo": (18, 18)
}

PUNTOS_DIFICULTAD = {
    "Facil": 10,
    "Medio": 20,
    "Dificil": 30,
    "Extremo": 50
}

# Colores ansi
ROJO = "\033[31m"
VERDE = "\033[32m"
AMARILLO = "\033[33m"
AZUL = "\033[34m"
MAGENTA = "\033[35m"
CYAN = "\033[36m"
BLANCO = "\033[37m"
NEGRITA = "\033[1m"
RESET = "\033[0m"

# -------------------------------------------------------------- #

# Utils
# -------------------------------------------------------------- #

def clear():
    os.system("clear")

def get_key():
        fd = os.sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch1 = os.sys.stdin.read(1)

            if ch1 == '\x1b':
                ch2 = os.sys.stdin.read(1)
                ch3 = os.sys.stdin.read(1)
                return {
                    'A': 'up',
                    'B': 'down',
                    'C': 'right',
                    'D': 'left'
                }.get(ch3)

            elif ch1 == '\r':
                return 'enter'

        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)

def print_centrado_total(texto):
    size = os.get_terminal_size()
    ancho = size.columns
    alto = size.lines

    lineas = texto.split("\n")

    padding_vertical = (alto - len(lineas)) // 2

    print("\n" * padding_vertical)

    for linea in lineas:
        print(linea.center(ancho))

def print_centrado(texto):
    ancho = os.get_terminal_size().columns
    
    for linea in texto.split("\n"):
        print(linea.center(ancho))

def crear_matriz(filas, columnas):
    return [["" for _ in range(columnas)] for _ in range(filas)]

# -------------------------------------------------------------- #

# Pantallas
# -------------------------------------------------------------- #

def pantalla_carga():
    titulo = r"""
    ██████╗ ██████╗  ██████╗ ██╗   ██╗███████╗ ██████╗████████╗ ██████╗
    ██╔══██╗██╔══██╗██╔═══██╗╚██╗ ██╔╝██╔════╝██╔════╝╚══██╔══╝██╔═══██╗
    ██████╔╝██████╔╝██║   ██║ ╚████╔╝ █████╗  ██║        ██║   ██║   ██║
    ██╔═══╝ ██╔══██╗██║   ██║  ╚██╔╝  ██╔══╝  ██║        ██║   ██║   ██║
    ██║     ██║  ██║╚██████╔╝   ██║   ███████╗╚██████╗   ██║   ╚██████╔╝
    ╚═╝     ╚═╝  ╚═╝ ╚═════╝    ╚═╝   ╚══════╝ ╚═════╝   ╚═╝    ╚═════╝

    ██████╗ ██████╗  ██████╗  ██████╗ ██████╗  █████╗ 
    ██╔══██╗██╔══██╗██╔═══██╗██╔════╝ ██╔══██╗██╔══██╗
    ██████╔╝██████╔╝██║   ██║██║  ███╗██████╔╝███████║
    ██╔═══╝ ██╔══██╗██║   ██║██║   ██║██╔══██╗██╔══██║
    ██║     ██║  ██║╚██████╔╝╚██████╔╝██║  ██║██║  ██║
    ╚═╝     ╚═╝  ╚═╝ ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝
    """
    frames = ["Loading", "Loading.", "Loading..", "Loading..."]
    
    total = 30
    for i in range(total + 1):
        clear()

        barra = "█" * i + "-" * (total - i)
        porcentaje = int((i / total) * 100)

        print_centrado_total(titulo)
        print()
        print_centrado(frames[i % 4])
        print()
        print_centrado(f"[{barra}] {porcentaje}%")

        time.sleep(0.15)
    time.sleep(0.3)
    clear()
    titulo = rf"""
    ███████╗ ██████╗ ██████╗  █████╗     ██████╗ ██╗   ██╗
    ██╔════╝██╔═══██╗██╔══██╗██╔══██╗    ██╔══██╗╚██╗ ██╔╝
    ███████╗██║   ██║██████╔╝███████║    ██████╔╝ ╚████╔╝ 
    ╚════██║██║   ██║██╔═══╝ ██╔══██║    ██╔═══╝   ╚██╔╝  
    ███████║╚██████╔╝██║     ██║  ██║ ██ ██║        ██║   
    ╚══════╝ ╚═════╝ ╚═╝     ╚═╝  ╚═╝    ╚═╝        ╚═╝   

    --By Otoniel & Karina--
    {NEGRITA}        Press Enter{RESET}
    """
    print_centrado_total(titulo)
    input()
    clear()
        
def menu():
    titulo_menu = r"""
    ███╗   ███╗███████╗███╗   ██╗██╗   ██╗
    ████╗ ████║██╔════╝████╗  ██║██║   ██║
    ██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║
    ██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║
    ██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝
    ╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝ 
    """

    opciones = [
        "Iniciar juego",
        "Configurar juego",
        "Mis datos",
        "Mostrar ranking",
        "Mostrar sopa de letras",
        "Mostrar palabras",
        "Salir"
    ]

    seleccion = 0

    while True:
        clear()
        print_centrado(titulo_menu)
        print_centrado("\n  Usa ↑ ↓ y Enter\n")

        for i, opcion in enumerate(opciones):
            if i == seleccion:
                print_centrado(f"         >   {VERDE}{opcion}{RESET}  ")
            else:
                print_centrado(f"  {opcion}")

        tecla = get_key()

        if tecla == "up":
            seleccion -= 1
            if seleccion < 0:
                seleccion = len(opciones) - 1

        elif tecla == "down":
            seleccion += 1
            if seleccion >= len(opciones):
                seleccion = 0

        elif tecla == "enter":
            return seleccion

def modo_de_juego():
    titulo_dificultad = r"""
    ██████╗ ██╗███████╗██╗ ██████╗██╗   ██╗██╗     ████████╗ █████╗ ██████╗ 
    ██╔══██╗██║██╔════╝██║██╔════╝██║   ██║██║     ╚══██╔══╝██╔══██╗██╔══██╗
    ██║  ██║██║█████╗  ██║██║     ██║   ██║██║        ██║   ███████║██║  ██║
    ██║  ██║██║██╔══╝  ██║██║     ██║   ██║██║        ██║   ██╔══██║██║  ██║
    ██████╔╝██║██║     ██║╚██████╗╚██████╔╝███████╗   ██║   ██║  ██║██████╔╝
    ╚═════╝ ╚═╝╚═╝     ╚═╝ ╚═════╝ ╚═════╝ ╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═════╝ 
    """

    opciones = [
        "Facil",
        "Medio",
        "Dificil",
        "Extremo"
    ]

    detalles = {
        "Facil": [
            "Tamaño sopa: 10 x 10",
            "Palabras: 4 - 5",
            "Direcciones: solo → ↓",
            "Sin diagonales"
        ],
        "Medio": [
            "Tamaño sopa: 12 x 12",
            "Palabras: 5 - 6",
            "Direcciones: → ↓ ← ↑",
            "Sin diagonales"
        ],
        "Dificil": [
            "Tamaño sopa: 15 x 15",
            "Palabras: 6 - 8",
            "Direcciones: todas",
            "Con diagonales"
        ],
        "Extremo": [
            "Tamaño sopa: 18 x 18",
            "Palabras: 8 - 12",
            "Direcciones: todas",
            "Más cruces y reto"
        ]
    }

    seleccion = 0

    while True:
        clear()
        print_centrado(titulo_dificultad)
        print_centrado("\nUsa ↑ ↓ y Enter")
        print_centrado(f"            {CYAN}{NEGRITA}Selecciona una dificultad{RESET}")
        print()
        for i, opcion in enumerate(opciones):
            if i == seleccion:
                print_centrado(f"             > {VERDE}{NEGRITA}{opcion}{RESET}  ")
            else:
                print_centrado(f"  {opcion}  ")

        tecla = get_key()

        if tecla == "up":
            seleccion -= 1
            if seleccion < 0:
                seleccion = len(opciones) - 1

        elif tecla == "down":
            seleccion += 1
            if seleccion >= len(opciones):
                seleccion = 0

        elif tecla == "enter":
            dificultad_actual = opciones[seleccion]
            cuadro = f"""
        ╔══════════════════════════════════════╗
        ║ {dificultad_actual.center(36)} ║
        ╠══════════════════════════════════════╣
        ║ {detalles[dificultad_actual][0].ljust(36)} ║
        ║ {detalles[dificultad_actual][1].ljust(36)} ║
        ║ {detalles[dificultad_actual][2].ljust(36)} ║
        ║ {detalles[dificultad_actual][3].ljust(36)} ║
        ╚══════════════════════════════════════╝
            """
            while True:
                clear()
                print_centrado(titulo_dificultad)
                print_centrado(cuadro)
                print_centrado("¿Quieres esta dificultad? (s/n)")
                respuesta = input(" " * ((os.get_terminal_size().columns // 2) - 10) + "➜ ").strip().lower()
                if respuesta == "s":
                    return dificultad_actual
                elif respuesta == "n":
                    break

def config():
    clear()
    titulo = r"""

██████╗ ██████╗  ███╗   ██╗███████╗██╗ ██████╗ ███████╗
██╔════╝██╔═══██╗████╗  ██║██╔════╝██║██╔════╝ ██╔════╝
██║     ██║   ██║██╔██╗ ██║█████╗  ██║██║  ███╗███████╗
██║     ██║   ██║██║╚██╗██║██╔══╝  ██║██║   ██║╚════██║
╚██████╗╚██████╔╝██║ ╚████║██║     ██║╚██████╔╝███████║
 ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝     ╚═╝ ╚═════╝ ╚══════╝
"""
    print_centrado(titulo)
    input("\nPresiona Enter para volver...")

# -------------------------------------------------------------- #

# Palabras
# -------------------------------------------------------------- #

def cargar_palabras(dificultad):
    palabras = []
    with open("palabras.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea and ":" in linea:
                nivel, palabra = linea.split(":", 1)
                if nivel.strip().upper() == dificultad.upper():
                    palabras.append(palabra.strip())
    return palabras

def guardar_palabras():
    dificultades_validas = ["FACIL", "MEDIO", "DIFICIL", "EXTREMO"]

    print("Dificultades: FACIL, MEDIO, DIFICIL, EXTREMO")
    dificultad = input("Dificultad: ").strip().upper()

    if dificultad not in dificultades_validas:
        print(f"Dificultad inválida.")
        return

    palabra = input("Palabra: ").strip().upper()

    if not palabra:
        print("La palabra no puede estar vacía.")
        return

    entrada = f"{dificultad}:{palabra}"

    existentes = []
    if os.path.exists("palabras.txt"):
        with open("palabras.txt", "r", encoding="utf-8") as archivo:
            existentes = [linea.strip() for linea in archivo if linea.strip()]

    if entrada in existentes:
        print(f"'{entrada}' ya existe en el archivo.")
        return

    with open("palabras.txt", "a", encoding="utf-8") as archivo:
        archivo.write(entrada + "\n")

    print(f"'{entrada}' guardada correctamente.")

# -------------------------------------------------------------- #

# Sopa
# -------------------------------------------------------------- #

def cabe_palabra(matriz, palabra, fila, columna, paso_fila, paso_columna):
    filas = len(matriz)
    columnas = len(matriz[0])

    for letra in palabra:
        if fila < 0 or fila >= filas or columna < 0 or columna >= columnas:
            return False

        if matriz[fila][columna] not in ("", letra):
            return False

        fila += paso_fila
        columna += paso_columna

    return True

def colocar_palabra(matriz, palabra, dificultad):
    filas = len(matriz)
    columnas = len(matriz[0])
    direcciones_por_dificultad = DIRECCIONES[dificultad]

    for _ in range(200):
        paso_fila, paso_columna = random.choice(direcciones_por_dificultad)
        fila = random.randint(0, filas - 1)
        columna = random.randint(0, columnas - 1)

        if cabe_palabra(matriz, palabra, fila, columna, paso_fila, paso_columna):
            posiciones = []

            for letra in palabra:
                matriz[fila][columna] = letra
                posiciones.append((fila, columna))
                fila += paso_fila
                columna += paso_columna

            return posiciones

    return None

def rellenar_espacios(matriz):
    for fila in range(len(matriz)):
        for columna in range(len(matriz[0])):
            if matriz[fila][columna] == "":
                matriz[fila][columna] = random.choice(LETRAS)

def convertir_a_1_base(posiciones):
    return [(fila + 1, columna + 1) for fila, columna in posiciones]

def formatear_sopa_con_indices(matriz):
    columnas = len(matriz[0])
    ancho_fila = len(str(len(matriz)))

    encabezado = " " * (ancho_fila + 1) + " ".join(f"{columna:>2}" for columna in range(1, columnas + 1))
    filas_formateadas = [encabezado]

    for indice_fila, fila in enumerate(matriz, start=1):
        contenido_fila = " ".join(f"{letra:>2}" for letra in fila)
        filas_formateadas.append(f"{indice_fila:>{ancho_fila}} {contenido_fila}")

    return "\n".join(filas_formateadas)

def generador_sopa(filas, columnas, palabras, dificultad):
    if dificultad == "Facil":
        cantidad = random.randint(4, 5)
    elif dificultad == "Medio":
        cantidad = random.randint(5, 6)
    elif dificultad == "Dificil":
        cantidad = random.randint(6, 8)
    else:
        cantidad = random.randint(8, 12)

    if len(palabras) < cantidad:
        cantidad = len(palabras)

    palabras_sopa = random.sample(palabras, cantidad)

    for _ in range(100):
        matriz = crear_matriz(filas, columnas)
        posiciones_palabras = {}
        exito = True

        for palabra in palabras_sopa:
            posiciones = colocar_palabra(matriz, palabra, dificultad)

            if posiciones is None:
                exito = False
                break

            posiciones_palabras[palabra] = convertir_a_1_base(posiciones)

        if exito:
            rellenar_espacios(matriz)
            sopa_formateada = formatear_sopa_con_indices(matriz)
            return sopa_formateada, posiciones_palabras, palabras_sopa

    return None, None, None

def sopa_de_letras(dificultad):
    filas, columnas = DIFICULTADES[dificultad]
    palabras = cargar_palabras(dificultad)
    sopa = generador_sopa(filas, columnas, palabras, dificultad)
    return sopa

# -------------------------------------------------------------- #

# Jugador
# -------------------------------------------------------------- #

def pedir_nombre():
    titulo = r"""
     ██╗██╗   ██╗ ██████╗  █████╗ ██████╗  ██████╗ ██████╗ 
     ██║██║   ██║██╔════╝ ██╔══██╗██╔══██╗██╔═══██╗██╔══██╗
     ██║██║   ██║██║  ███╗███████║██║  ██║██║   ██║██████╔╝
██   ██║██║   ██║██║   ██║██╔══██║██║  ██║██║   ██║██╔══██╗
╚█████╔╝╚██████╔╝╚██████╔╝██║  ██║██████╔╝╚██████╔╝██║  ██║
 ╚════╝  ╚═════╝  ╚═════╝ ╚═╝  ╚═╝╚═════╝  ╚═════╝ ╚═╝  ╚═╝
"""

    clear()
    print_centrado(titulo)
    print()
    print_centrado(f"{AMARILLO}¿Quién se atreve a jugar?{RESET}")
    print()
    print_centrado(f"{CYAN}Escribe tu nombre y presiona Enter{RESET}")
    print()

    nombre = input(" " * ((os.get_terminal_size().columns // 2) - 10) + "➜ ")
    return nombre

def cargar_jugador(nombre):
    with open("puntuaciones.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea and ":" in linea:
                jugador, score, ranking, m_facil, m_medio, m_dificil, m_extremo = linea.split(":", 6)
                total_partidas = int(m_facil.strip() + m_medio.strip() + m_dificil.strip() + m_extremo.strip())
                if jugador.strip().upper() == nombre.strip().upper():
                    return [nombre, int(score.strip()), int(ranking.strip()), total_partidas]
    guardar_jugador(nombre, 0, )
    return cargar_jugador(nombre)

def guardar_jugador(nombre, score, ranking, m_facil, m_medio, m_dificil, m_extremo):
    existentes = []

    if os.path.exists("puntuaciones.txt"):
        with open("puntuaciones.txt", "r", encoding="utf-8") as archivo:
            existentes = [linea.strip() for linea in archivo if linea.strip()]

    actualizado = False
    for i, linea in enumerate(existentes):
        if ":" in linea:
            jugador, _ = linea.split(":", 1)
            if jugador.strip().upper() == nombre.strip().upper():
                existentes[i] = f"{nombre.upper()}:{score}:{ranking}:{m_facil}:{m_medio}:{m_dificil}:{m_extremo}"
                actualizado = True
                break

    if not actualizado:
        existentes.append(f"{nombre.upper()}:{score}")

    with open("puntuaciones.txt", "w", encoding="utf-8") as archivo:
        for linea in existentes:
            archivo.write(linea + "\n")

def mostrar_datos(nombre):
    clear()
    titulo = r"""
███╗   ███╗██╗███████╗    ██████╗  █████╗ ████████╗ ██████╗ ███████╗
████╗ ████║██║██╔════╝    ██╔══██╗██╔══██╗╚══██╔══╝██╔═══██╗██╔════╝
██╔████╔██║██║███████╗    ██║  ██║███████║   ██║   ██║   ██║███████╗
██║╚██╔╝██║██║╚════██║    ██║  ██║██╔══██║   ██║   ██║   ██║╚════██║
██║ ╚═╝ ██║██║███████║    ██████╔╝██║  ██║   ██║   ╚██████╔╝███████║
╚═╝     ╚═╝╚═╝╚══════╝    ╚═════╝ ╚═╝  ╚═╝   ╚═╝    ╚═════╝ ╚══════╝
"""
    datos = cargar_jugador(nombre)
    print_centrado(titulo)
    print_centrado(f"Nombre: {datos[0]}")
    print_centrado(f"Score: {datos[1]}")
    print_centrado(f"Ranking: {datos[2]}")
    print_centrado(f"Total de partidas jugadas: {datos[3]}")
    print_centrado("Enter para regresar...")
    input(" " * ((os.get_terminal_size().columns // 2) - 10))

# -------------------------------------------------------------- #

# Ranking
# -------------------------------------------------------------- #

def cargar_todos_jugadores():
    jugadores = []
    if not os.path.exists("puntuaciones.txt"):
        return jugadores

    with open("puntuaciones.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea and ":" in linea:
                partes = linea.split(":")
                if len(partes) == 7:
                    jugadores.append({
                        "nombre":   partes[0],
                        "score":    int(partes[1]),
                        "ranking":  int(partes[2]),
                        "m_facil":  int(partes[3]),
                        "m_medio":  int(partes[4]),
                        "m_dificil":int(partes[5]),
                        "m_extremo":int(partes[6]),
                    })
                else:
                    # jugador viejo sin todos los campos
                    jugadores.append({
                        "nombre":   partes[0],
                        "score":    int(partes[1]) if len(partes) > 1 else 0,
                        "ranking":  0,
                        "m_facil":  0,
                        "m_medio":  0,
                        "m_dificil":0,
                        "m_extremo":0,
                    })
    return jugadores

def recalcular_rankings():
    """Ordena todos los jugadores por score y actualiza su posición en el archivo."""
    jugadores = cargar_todos_jugadores()

    # Ordenar de mayor a menor score
    jugadores.sort(key=lambda j: j["score"], reverse=True)

    # Asignar ranking por posición
    for i, jugador in enumerate(jugadores):
        jugador["ranking"] = i + 1

    # Reescribir el archivo con rankings actualizados
    with open("puntuaciones.txt", "w", encoding="utf-8") as archivo:
        for j in jugadores:
            linea = f"{j['nombre']}:{j['score']}:{j['ranking']}:{j['m_facil']}:{j['m_medio']}:{j['m_dificil']}:{j['m_extremo']}"
            archivo.write(linea + "\n")

    return jugadores  # ya ordenados

def actualizar_score(nombre, puntos_ganados, dificultad):
    """Suma puntos al jugador y suma 1 partida al nivel jugado, luego recalcula rankings."""
    jugadores = cargar_todos_jugadores()

    for j in jugadores:
        if j["nombre"].upper() == nombre.upper():
            j["score"] += puntos_ganados
            if dificultad == "Facil":
                j["m_facil"] += 1
            elif dificultad == "Medio":
                j["m_medio"] += 1
            elif dificultad == "Dificil":
                j["m_dificil"] += 1
            elif dificultad == "Extremo":
                j["m_extremo"] += 1
            break

    # Guardar cambios y recalcular
    with open("puntuaciones.txt", "w", encoding="utf-8") as archivo:
        for j in jugadores:
            linea = f"{j['nombre']}:{j['score']}:{j['ranking']}:{j['m_facil']}:{j['m_medio']}:{j['m_dificil']}:{j['m_extremo']}"
            archivo.write(linea + "\n")

    recalcular_rankings()

def mostrar_ranking():
    clear()
    titulo = r"""
██████╗  █████╗ ███╗   ██╗██╗  ██╗██╗███╗   ██╗ ██████╗ 
██╔══██╗██╔══██╗████╗  ██║██║ ██╔╝██║████╗  ██║██╔════╝ 
██████╔╝███████║██╔██╗ ██║█████╔╝ ██║██╔██╗ ██║██║  ███╗
██╔══██╗██╔══██║██║╚██╗██║██╔═██╗ ██║██║╚██╗██║██║   ██║
██║  ██║██║  ██║██║ ╚████║██║  ██╗██║██║ ╚████║╚██████╔╝
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝ 
"""
    print_centrado(titulo)

    jugadores = recalcular_rankings()

    if not jugadores:
        print_centrado(f"{AMARILLO}Aún no hay jugadores registrados.{RESET}")
    else:
        medallas = {1: f"{AMARILLO}🥇{RESET}", 2: f"{BLANCO}🥈{RESET}", 3: f"{ROJO}🥉{RESET}"}

        encabezado = f"{'#':<4} {'Nombre':<15} {'Score':<8} {'Fácil':<7} {'Medio':<7} {'Difícil':<9} {'Extremo'}"
        print_centrado("─" * len(encabezado))
        print_centrado(encabezado)
        print_centrado("─" * len(encabezado))

        for j in jugadores:
            medalla = medallas.get(j["ranking"], "   ")
            fila = f"{medalla} {j['ranking']:<3} {j['nombre']:<15} {j['score']:<8} {j['m_facil']:<7} {j['m_medio']:<7} {j['m_dificil']:<9} {j['m_extremo']}"
            print_centrado(fila)

        print_centrado("─" * len(encabezado))

    print()
    print_centrado(f"{CYAN}Enter para regresar...{RESET}")
    input(" " * ((os.get_terminal_size().columns // 2) - 10))

# -------------------------------------------------------------- #

# Juego
# -------------------------------------------------------------- #

def jugar(dificultad, posiciones_palabras, sopa, palabras):
    clear()
    score = 0
    fails = 0
    inicio_tiempo = time.time()

    encontradas = set()
    total = len(palabras)

    while len(encontradas) < total:
        clear()
        # HUD
        hud = f"""
        {CYAN}MODO{RESET}: {dificultad.ljust(10)} {VERDE}SCORE{RESET}: {NEGRITA}{str(score).ljust(6)}{RESET} {ROJO}FALLOS{RESET}: {NEGRITA}{str(fails).ljust(4)}{RESET}
        """
        print_centrado(hud)
        print()

        # Sopa
        print_centrado(sopa)
        print()
        palabras_a_encontrar = ""
        print_centrado("-Palabras-")
        for palabra in palabras:
            if not palabra in encontradas:
                palabras_a_encontrar += f" {palabra}"
        print_centrado(palabras_a_encontrar)
        entrada = input("Hola: ")
        if entrada == "salir":
            break

    tiempo = time.time() - inicio_tiempo
    
        


# -------------------------------------------------------------- #
def main():
    #pantalla_carga()
    jugador = pedir_nombre()
    dificultad = modo_de_juego() 
    sopa = sopa_de_letras(dificultad) # indice 0 -> sopa -> 1 posiciones palabras indice 2 -> palabras
    score = 0
    while True:
        opcion = menu()
        if opcion == 0:
            score = jugar(dificultad, sopa[1], sopa[0], sopa[2])
            actualizar_score(jugador, score, dificultad)
        elif opcion == 1:
            config()
        elif opcion == 2:
            mostrar_datos(jugador)
        elif opcion == 3:
            mostrar_ranking()
        elif opcion == 4:
            clear()
            print_centrado("Sopa de letras")
            print_centrado(sopa[0])
            input("\nPresiona Enter para volver...")
        elif opcion == 5:
            clear()
            words = cargar_palabras(dificultad)
            texto = ""
            print_centrado("Mostrar palabras")
            for i in words:
                texto += f"{CYAN}{i}{RESET} "
            print_centrado(texto)
            input("\nPresiona Enter para volver...")
        elif opcion == 6:
            clear()
            break
# Comentario jajaja 
main()

print("hola")
