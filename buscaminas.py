"""
Implementación de la lógica del juego Buscaminas.

Contiene la generación del tablero, manejo de minas,
descubrimiento de casillas y reglas del juego.
"""

import random
from typing import Any
import os

# Constantes para dibujar
BOMBA = chr(128163)  # simbolo de una mina
BANDERA = chr(128681)  # simbolo de bandera blanca
VACIO = " "  # simbolo vacio inicial

# Tipo de alias para el estado del juego
EstadoJuego = dict[str, Any]


def existe_archivo(ruta_directorio: str, nombre_archivo:str) -> bool:
    """Chequea si existe el archivo en la ruta dada"""
    return os.path.exists(os.path.join(ruta_directorio, nombre_archivo))

#----------------------------------------------------------

# genera las dimensiones de la matriz del tablero ingresado, donde todos los elementos de la matriz son ceros



def crear_matriz_ceros(filas: int, columnas: int) -> list[list[int]]:
    
    res: list[list[int]] = []
    for i in range(filas):
        fila: list[int] = [] 
        for j in range(columnas):
            fila.append(0)
        res.append(fila)
    return res



# genera las coordenadas de las minas
def generar_coordenadas(filas: int, columnas: int, minas: int) -> list[tuple[int, int]]:
    res: list[tuple[int, int]] = []
    while len(res) < minas:
        coordenada: tuple[int, int] = (random.randint(0, filas - 1), random.randint(0, columnas - 1))
        if coordenada not in res:
            res.append(coordenada)
    return res

def colocar_minas(filas:int, columnas: int, minas:int) -> list[list[int]]:
    """
    Crea un tablero con minas colocadas aleatoriamente.

    Parámetros:
        filas (int): Número de filas del tablero.
        columnas (int): Número de columnas del tablero.
        minas (int): Cantidad de minas a ubicar.

    Retorna:
        list[list[int]]: Matriz de enteros en la que las minas están representadas con -1
        y el resto de posiciones inicialmente en 0.
    """
    res: list[list[int]] = crear_matriz_ceros(filas, columnas)
    coordenadas_minas: list[tuple[int, int]] = generar_coordenadas(filas, columnas, minas)
    for coordenada in coordenadas_minas:
        x: int = coordenada[0]
        y: int = coordenada[1]
        res[x][y] = -1
    return res

#-------------------------------------------------------


def posicion_valida(coordenadas: tuple[int, int], filas: int, columnas: int) -> bool:
   if coordenadas[0] >= filas or coordenadas[0] < 0 or coordenadas[1] >= columnas or coordenadas[1] < 0:
       return False
   else:
       return True
    
def cantidad_de_minas_adyacentes(tablero: list[list[int]], coordenadas: tuple[int, int], filas: int, columnas: int) -> int:
    movimientos: list[tuple[int, int]] = [(-1,0), (1,0), (0,-1), (0,1), (-1,-1), (-1,1), (1,-1), (1,1)]
    res: int = 0
    for movimiento in movimientos:
        nueva_posicion: tuple[int, int] = (coordenadas[0] + movimiento[0], coordenadas[1] + movimiento[1])
        if posicion_valida(nueva_posicion, filas, columnas) and tablero[nueva_posicion[0]][nueva_posicion[1]] == -1:
            res = res + 1
    return res

#coloca los numeros en la matriz
def calcular_numeros(tablero: list[list[int]]) -> None:
    """
    Rellena las celdas != -1 con el número de minas (-1) adyacentes.

    Parámetros:
        tablero (list[list[int]]): matriz del tablero donde -1 indica mina.
    Retorna:
        None: modifica el tablero, asignando en cada celda sin mina el conteo de minas adyacentes.
    """
    filas: int = len(tablero)
    columnas: int = len(tablero[0])
    for i in range(filas):
        for j in range(columnas):
            if tablero[i][j] != -1:
                tablero[i][j] = cantidad_de_minas_adyacentes(tablero, (i, j), filas, columnas)
   

#-------------------------------------------------------
#creando el tablero visible

def crear_matriz_de_vacios(filas: int, columnas: int) -> list[list[str]]:
    res: list[list[str]] = []
    for i in range(filas):
        fila: list[str] = [] 
        for j in range(columnas):
            fila.append(VACIO)
        res.append(fila)
    return res


def todas_celdas_seguras_descubiertas(tablero: list[list[int]], tablero_visible: list[list[str]]) -> bool:
    res: bool = True
    filas: int = len(tablero)
    columnas: int = len(tablero[0])
    matriz_recorrida: bool = False
    while  res != False and matriz_recorrida == False:
        for i in range(filas):
            for j in range(columnas):
                bomba_encontrada: bool = tablero[i][j] == -1 and (tablero_visible[i][j] == VACIO or tablero_visible[i][j] == BANDERA)
                celda_descubierta: bool = tablero[i][j] != -1 and tablero_visible[i][j] == str(tablero[i][j])
                if bomba_encontrada == False and celda_descubierta == False:
                    res = False
        matriz_recorrida = True
    return res

def crear_juego(filas: int, columnas: int, minas: int) -> EstadoJuego:
    """
        Crea y configura un nuevo diccionario (estado de juego) con un tablero de minas y el tablero visible.
    
        Parámetros:
            filas (int): número de filas del nuevo tablero.
            columnas (int): número de columnas del nuevo tablero.
            minas (int): cantidad de minas a ubicar en el tablero.
    
        Retorna:
            EstadoJuego: Diccionario que incluye las keys "filas", "columnas", "minas", 
                         "tablero" (matriz con minas y números), 
                         "tablero_visible" (matriz "visible" inicializada con vacios), 
                         y "juego_terminado" (inicializada en False).
    """
    tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
    calcular_numeros(tablero)
    estado: dict[str, Any] = { "filas": filas,
                    "columnas": columnas,
                    "minas": minas,
                    "tablero": tablero,
                    "tablero_visible": crear_matriz_de_vacios(filas, columnas),
                    "juego_terminado": False,
    }
    return estado

#-------------------------------------------------------


def obtener_estado_tablero_visible(estado: EstadoJuego) -> list[list[str]]:
    """
        Devuelve una copia del tablero visible actual del estado de juego.
    
        Parámetros:
            estado (EstadoJuego): diccionario que contiene el estado completo del juego.
    
        Retorna:
            list[list[str]]: hardcopy de la matriz del tablero visible.
    """
    copia_tablero_visible: list[list[str]]= []
    for fila in estado["tablero_visible"]:
        copia_tablero_visible.append(fila.copy())
    return copia_tablero_visible


#-------------------------------------------------------


def marcar_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """
        Marca o desmarca una celda con una bandera en el tablero visible.
    
        Parámetros:
            estado (EstadoJuego): diccionario con el estado actual del juego.
            fila (int): indice de la fila de la celda a marcar.
            columna (int): indice de la columna de la celda a marcar.
    
        Retorna:
            None: modifica el tablero_visible en el estado. 
    """
    if estado["tablero_visible"][fila][columna] == VACIO:
        estado["tablero_visible"][fila][columna] = BANDERA
    elif estado["tablero_visible"][fila][columna] == BANDERA: 
        estado["tablero_visible"][fila][columna] = VACIO


#-------------------------------------------------------


def coordenadas_de_adyacentes(tablero: list[list[int]], coordenadas: tuple[int, int]) -> list[tuple[int, int]]:
    filas: int = len(tablero)
    columnas: int = len(tablero[0])
    movimientos: list[tuple[int, int]] = [(-1,0), (1,0), (0,-1), (0,1), (-1,-1), (-1,1), (1,-1), (1,1)]
    res: list[tuple[int, int]] = []
    for movimiento in movimientos:
        nueva_posicion: tuple[int, int] = (coordenadas[0] + movimiento[0], coordenadas[1] + movimiento[1])
        if posicion_valida(nueva_posicion, filas, columnas):
            res.append(nueva_posicion)
    return res


def cascada_de_ceros(tablero: list[list[int]],tablero_visible: list[list[str]], fila: int, columna: int) -> list[tuple[int, int]]:
    visitadas: list[tuple[int, int]] = []
    por_visitar: list[tuple[int, int]] = [(fila, columna)]
    while por_visitar:
        (x, y) = por_visitar.pop(0)
        if tablero[x][y] == 0 and tablero_visible[x][y] != BANDERA:
            visitadas.append((x, y))
            for adyacente in coordenadas_de_adyacentes(tablero, (x, y)):
                if adyacente not in visitadas and adyacente not in por_visitar:
                    por_visitar.append(adyacente)
    return visitadas

#recorre la matriz y modifica las posiciones necesarias de tablero_visible (cosa que sabremos con caminos_descubiertos) a 0
def descubrir_caminos(tablero: list[list[int]], tablero_visible: list[list[str]], fila: int, columna: int) -> None:
    if tablero[fila][columna] == 0:

        for coordenada_ceros in cascada_de_ceros(tablero, tablero_visible, fila, columna):
            tablero_visible[coordenada_ceros[0]][coordenada_ceros[1]] = "0"

            for coordenada_adyacente in coordenadas_de_adyacentes(tablero, coordenada_ceros):

                if tablero_visible[coordenada_adyacente[0]][coordenada_adyacente[1]] != BANDERA:
                    tablero_visible[coordenada_adyacente[0]][coordenada_adyacente[1]] = str(tablero[coordenada_adyacente[0]][coordenada_adyacente[1]])
    
    else:
        tablero_visible[fila][columna] = str(tablero[fila][columna])


def descubrir_bombas(tablero: list[list[int]],tablero_visible: list[list[str]]) -> None:
    filas: int = len(tablero)
    columnas: int = len(tablero[0])
    for i in range(filas):
        for j in range(columnas):
            if tablero[i][j] == -1:
                tablero_visible[i][j] = BOMBA

def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """
        Es la logica del clic en una celda, si es mina, termina el juego; si no, revela contenidos y verifica victoria.
    
        Parámetros:
            estado (EstadoJuego): diccionario con el estado actual del juego.
            fila (int): indice de la fila de la celda a descubrir.
            columna (int): indice de la columna de la celda a descubrir.
    
        Retorna:
            None: actualiza el estado. Marca juego como terminado si toca una mina o si todas las celdas seguras están descubiertas, sinodescubre la/s celda/s correspondientes.
    """
    celda: int = estado["tablero"][fila][columna]
    tablero: list[list[int]] = estado["tablero"]
    tablero_visible: list[list[str]] = estado["tablero_visible"]
    # si encuentra una bomba termina el juego
    if celda == -1:
        estado["juego_terminado"] = True
        descubrir_bombas(tablero, tablero_visible) 
    else:
        descubrir_caminos(tablero, tablero_visible, fila, columna)

    if todas_celdas_seguras_descubiertas(tablero, tablero_visible) == True:
        estado["juego_terminado"] = True

#-------------------------------------------------------


def verificar_victoria(estado: EstadoJuego) -> bool:
    """
        Comprueba si el jugador ha descubierto todas las celdas seguras (sin minas).
    
        Parámetros:
            estado (EstadoJuego): diccionario con el estado actual del juego.
    
        Retorna:
            bool: true si todas las celdas seguras están descubiertas, False en caso contrario.
    """
    return todas_celdas_seguras_descubiertas(estado["tablero"], estado["tablero_visible"])


#-------------------------------------------------------

def reiniciar_juego(estado: EstadoJuego) -> None:
    """
        Reinicia el juego creando un nuevo estado y actualizando el estado actual con los valores iniciales.
    
        Parámetros:
            estado (EstadoJuego): diccionario con el estado actual del juego que sera sobrescrito.
    
        Retorna:
            None: reemplaza en el diccionario estado las claves "tablero" y "tablero_visible" con un nuevo juego, y restablece "juego_terminado" a False.
    """
    estado_nuevo: dict[str, Any] = crear_juego(estado["filas"], estado["columnas"], estado["minas"])
    estado["juego_terminado"] = False
    estado["tablero_visible"] = estado_nuevo["tablero_visible"]
    if estado["tablero"] == estado_nuevo["tablero"]:
        while estado["tablero"] == estado_nuevo["tablero"]:
            estado_nuevo = crear_juego(estado["filas"], estado["columnas"], estado["minas"])
    estado["tablero"] = estado_nuevo["tablero"]


#-------------------------------------------------------

# preguntar como tipar archivos, poniendo TextIO marca error
def guardar_estado(estado: EstadoJuego, ruta_directorio: str) -> None:
    """
        Guarda el estado actual del juego en dos archivos de texto: tablero lógico y tablero visible.
    
        Parámetros:
            estado (EstadoJuego): diccionario con el estado completo del juego.
            ruta_directorio (str): directorio donde se crearán los archivos "tablero.txt" y "tablero_visible.txt".
    
        Retorna:
            None: crea o, de no existir, reescribe los archivos con el contenido del tablero lógico y el tablero visible.
    """
    archivo_tablero: Any = open(os.path.join(ruta_directorio, "tablero.txt"), "w")
    archivo_tablero_visible: Any = open(os.path.join(ruta_directorio, "tablero_visible.txt"), "w")

    #las lineas del archivo representan las filas del tablero
    for fila in range(len(estado["tablero"])):
        linea = estado["tablero"][fila]
        for i in range(len(linea)):
            escribir_celda(archivo_tablero, linea, i, str(linea[i]))
        if fila < len(estado["tablero"]) - 1:
            archivo_tablero.write("\n")

    for fila in range(len(estado["tablero_visible"])):
        linea = estado["tablero_visible"][fila]
        for i in range(len(linea)):
            if linea[i] == " ":
                escribir_celda(archivo_tablero_visible, linea, i, "?")
            elif linea[i] == BANDERA:
                escribir_celda(archivo_tablero_visible, linea, i, "*")
            else:
                escribir_celda(archivo_tablero_visible, linea, i, linea[i])
        if fila < len(estado["tablero_visible"]) - 1:
            archivo_tablero_visible.write("\n")

    archivo_tablero.close()
    archivo_tablero_visible.close()

def escribir_celda(archivo_tablero_visible, linea, i, elemento):
    archivo_tablero_visible.write(elemento)
    if i < len(linea)-1:
        archivo_tablero_visible.write(",")


#-------------------------------------------------------

#contar la cantidad de elementos x
def contar_en_linea(linea: str, elemento:str) -> int:
    res: int = 0
    for caracter in linea:
        if caracter == elemento:
            res += 1
    return res

def contar_en_tablero (contenido_tablero: list[str], elemento: str) -> int:
    res: int = 0
    for linea in contenido_tablero:
        res += contar_en_linea(linea, elemento)
    return res

def devolver_matriz_tablero(tablero_guardado: list[str]) -> list[list[int]]:
    res: list[list[int]] = []
    for fila in tablero_guardado:
        i = 0
        fila_nueva: list[int] = []
        while i < len(fila):
            if fila[i] != "," and fila[i] != "\n":
                if fila[i] == "-":
                    fila_nueva.append(-1)
                    i += 1
                else:
                    fila_nueva.append(int(fila[i]))
            i += 1
        res.append(fila_nueva)
    return res

def devolver_matriz_tablero_visible(tablero_guardado: list[str]) -> list[list[str]]:
    res: list[list[str]] = []
    for fila in tablero_guardado:
        i = 0
        fila_nueva: list[str] = []
        while i < len(fila):
            if fila[i] != "," and fila[i] != "\n":
                if fila[i] == "*":
                    fila_nueva.append(BANDERA)
                elif fila[i] == "?":
                    fila_nueva.append(VACIO)
                else:
                    fila_nueva.append(fila[i])
            i += 1
        res.append(fila_nueva)
    return res

def solo_caracteres_validos_tablero(tablero:list[list[str]]) -> bool:
    numeros_validos: list[str] = ["0","1","2","3","4","5","6","7","8"] 
    res: bool = True
    for fila in tablero:
        i = 0
        while i < len(fila) and res == True:
            if fila[i] != "," and fila[i] != "\n":
                if fila[i] == "-":
                    res = True
                    i += 1
                elif fila[i] in numeros_validos:
                    res = True
                else:
                    res = False      
            i += 1
    return res

def solo_caracteres_validos_tablero_visible(tablero:list[list[str]]) -> bool:
    numeros_validos: list[str] = ["0","1","2","3","4","5","6","7","8"] 
    res: bool = True
    for fila in tablero:
        i = 0
        while i < len(fila) and res == True:
            if fila[i] != "," and fila[i] != "\n":
                if not (fila[i] == "?" or fila[i] in numeros_validos or fila[i] in "*") and not fila[i] in numeros_validos and not fila[i] in "*":
                    res = False    
            i += 1
    return res
    
def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:
    """
        Carga el estado del juego desde los dos archivos de texto ("tablero.txt" y "tablero_visible.txt") 
        y valida sus caracteristicas.
    
        Parámetros:
            estado (EstadoJuego): diccionario donde se asignará el estado cargado.
            ruta_directorio (str): directorio donde se encuentran los archivos de estado.
    
        Retorna:
            bool: true si se cargó y validó correctamente el estado, False en caso contrario.
    """
    res: bool = False
    if existe_archivo(ruta_directorio, "tablero.txt") and existe_archivo(ruta_directorio, "tablero_visible.txt"):
        archivo_tablero: Any = open(os.path.join(ruta_directorio, "tablero.txt"), "r")
        archivo_tablero_visible: Any = open(os.path.join(ruta_directorio, "tablero_visible.txt"), "r")
        contenido_tablero: list[str] = archivo_tablero.readlines()
        contenido_tablero_visible: list[str] = archivo_tablero_visible.readlines()

        mismas_filas: bool = len(contenido_tablero) == estado["filas"]
        mismas_columnas: bool = contar_en_linea(contenido_tablero[0], ",") == estado["columnas"] - 1
        tablero_valido: bool = solo_caracteres_validos_tablero(contenido_tablero)
        tablero_visible_valido: bool = solo_caracteres_validos_tablero_visible(contenido_tablero_visible)

        if mismas_filas and mismas_columnas and tablero_valido and tablero_visible_valido:             
            estado["filas"] = len(contenido_tablero)
            estado["columnas"] = contar_en_linea(contenido_tablero[0], ",") + 1
            estado["minas"] = contar_en_tablero(contenido_tablero,"-")
            estado["juego_terminado"] = False
            estado["tablero"] = devolver_matriz_tablero(contenido_tablero)
            estado["tablero_visible"] = devolver_matriz_tablero_visible(contenido_tablero_visible)
            res = True
        archivo_tablero.close()
        archivo_tablero_visible.close()
    return res
