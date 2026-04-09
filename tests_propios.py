import unittest
import os
from buscaminas import (BOMBA, BANDERA, VACIO, EstadoJuego, colocar_minas, crear_matriz_ceros, generar_coordenadas, posicion_valida, cantidad_de_minas_adyacentes, calcular_numeros, crear_matriz_de_vacios, crear_juego, todas_celdas_seguras_descubiertas, obtener_estado_tablero_visible, marcar_celda, descubrir_celda, descubrir_caminos, cascada_de_ceros, coordenadas_de_adyacentes, descubrir_bombas, verificar_victoria, reiniciar_juego, guardar_estado, escribir_celda, contar_en_linea, contar_en_tablero, devolver_matriz_tablero, devolver_matriz_tablero_visible, solo_caracteres_validos_tablero, solo_caracteres_validos_tablero_visible, cargar_estado)


def cant_minas_en_tablero(tablero: list[list[int]]) -> bool:
    """Chequea que el número de minas en el tablero sea igual al número de minas esperado"""
    contador_minas:int = 0
    for fila in tablero:
        for celda in fila:
            if celda == -1:
                contador_minas += 1
    return contador_minas

def son_solo_ceros_y_bombas (tablero: list[list[int]]) -> bool:
    for fila in tablero:
        for celda in fila:
            if celda not in [0, -1]:
                return False
    return True

def dimension_correcta(tablero: list[list[int]], filas: int, columnas: int) -> bool:
    """Chequea que el tablero tenga las dimensiones correctas"""
    if len(tablero) != filas:
        return False
    for fila in tablero:
        if len(fila) != columnas:
            return False
    return True


# tests ejercicio 1
class colocar_minasTest(unittest.TestCase):
    def test_colocar_3_minas(self):
        filas = 4
        columnas = 4
        minas = 3
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)

        # Testeamos que el tablero tenga solo bombas o ceros
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
        # Testeamos que el tablero sea una matriz (la longitud de cada fila debe ser igual a columnas[constante] para que sea una matriz)
        self.assertTrue(dimension_correcta(tablero, filas, columnas))
    
    def test_generar_muchas_coordenadas(self):
        filas = 3
        columnas = 3
        minas = 8
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)

        # Testeamos que el tablero tenga solo bombas o ceros
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
        # Testeamos que el tablero sea una matriz (la longitud de cada fila debe ser igual a columnas[constante] para que sea una matriz)
        self.assertTrue(dimension_correcta(tablero, filas, columnas))

# tests ejercicio 2 --------------------------------------------------------------
def misma_dimension_tablero(tablero) -> bool:
    calcular_numeros(tablero)
    tablero_modificado: list[list[int]] = tablero
    dimension_filas: bool = len(tablero) == len(tablero_modificado)
    dimension_columnas: bool = len(tablero[0]) == len(tablero_modificado[0])
    return dimension_filas and dimension_columnas

class calcular_numerosTest(unittest.TestCase):
    # calcular_numeros
    def test_resultado_incorrecto(self):
        tablero = [[0,-1], [0, 0]]
        calcular_numeros(tablero)
        # Comparamos con un resultado incorrecto
        self.assertNotEqual(tablero, [[1,0],[1, 1]])
    
    def test_5_minas_3x3(self):
        tablero = [[0,-1,0],[-1,0,-1],[0,-1,-1]]
        calcular_numeros(tablero)
        # Testeamos que el tablero tenga los numeros correctos
        self.assertEqual(tablero, [[2,-1,2],[-1,5,-1],[2,-1,-1]])
    
    def test_tablero_misma_dimension(self):
        tablero = [[0,-1,0],[-1,0,-1],[0,-1,-1]]
        calcular_numeros(tablero)
        # Testeamos que el tablero con numeros tenga las mismas dimensiones que el de ceros y unos
        self.assertTrue(misma_dimension_tablero(tablero))
        

# tests ejercicio 3 --------------------------------------------------------------
class crear_juegoTest(unittest.TestCase):
    def test_tablero_8x8(self):
        filas = 8
        columnas = 8
        minas = 6
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        # Testeamos que el tablero tenga las dimensiones correctas
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        # Testeamos que el tablero visible tenga las dimensiones correctas
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))
        # Testeamos que el tablero visible esté vacío
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        # Testeamos que el resto es lo esperado
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)

    def test_crear_juego_4x3(self):
        filas = 4
        columnas = 3
        minas = 5
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        # Testeamos que el tablero tenga las dimensiones correctas
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        # Testeamos que el tablero visible tenga las dimensiones correctas
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))
        # Testeamos que el tablero visible esté vacío
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        # Testeamos que el resto es lo esperado
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)
    

# tests ejercicio 4 --------------------------------------------------------------
class obtener_estado_tablero_visibleTest(unittest.TestCase):
    def test_es_copia_tablero_visible_2x2(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1],[ 1, 1]],
            'tablero_visible': [[VACIO, "1"],[VACIO, VACIO]],
            'juego_terminado': False
        }
        # Testeamos que el estado del tablero sea el esperado
        self.assertEqual(obtener_estado_tablero_visible(estado), [[VACIO, "1"],[VACIO, VACIO]])
         # Testeamos que nada se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [[-1, 1],[ 1, 1]])
        self.assertEqual(estado['tablero_visible'], [[VACIO, "1"],[VACIO, VACIO]])
        self.assertFalse(estado['juego_terminado'])
    
    def test_es_copia_tablero_visible(self):
        estado: EstadoJuego = { "filas": 3,
                    "columnas": 3,
                    "minas": 5,
                    "tablero": [[2,-1,2],[-1,5,-1],[2,-1,-1]],
                    "tablero_visible": [[' ',BANDERA,'2'],[' ','5',BANDERA],['2',BANDERA,' ']],
                    "juego_terminado": False
        }
        copia = obtener_estado_tablero_visible(estado)
        # Testeamos que la copia sea igual al estado del tablero visible
        self.assertEqual(copia, [[' ',BANDERA,'2'],[' ','5',BANDERA],['2',BANDERA,' ']])
        # Testeamos que nada se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 5)
        self.assertEqual(estado['tablero'], [[2,-1,2],[-1,5,-1],[2,-1,-1]])
        self.assertEqual(estado['tablero_visible'], [[' ',BANDERA,'2'],[' ','5',BANDERA],['2',BANDERA,' ']])
        self.assertFalse(estado['juego_terminado'])

# tests ejercicio 5 --------------------------------------------------------------
class marcar_celdaTest(unittest.TestCase):
    def test_poner_bandera(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1],[1, 1]],
            'tablero_visible': [[VACIO, VACIO],[VACIO, VACIO]],
            'juego_terminado': False
        }
        marcar_celda(estado, 0, 0)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [[BANDERA, VACIO],[VACIO, VACIO]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [[-1, 1],[1, 1]])
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
    
    def test_sacar_dos_banderas(self):
        # estado de tablero de 3x3, 5 minas
        estado: EstadoJuego = { "filas": 3,
                    "columnas": 3,
                    "minas": 5,
                    "tablero": [[2,-1,2],[-1,5,-1],[2,-1,-1]],
                    "tablero_visible": [[' ',BANDERA,'2'],[' ','5',BANDERA],['2',BANDERA,' ']],
                    "juego_terminado": False
        }
        # sacamos dos banderas
        marcar_celda(estado, 1,2)
        marcar_celda(estado, 0,1)
        # testeamos que las celdas donde habia banderas esten vacias
        self.assertEqual(estado['tablero_visible'], [[' ',' ','2'],[' ','5',' '],['2',BANDERA,' ']])
        # testeamos que todo el resto sea igual
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 5)
        self.assertEqual(estado['tablero'], [[2,-1,2],[-1,5,-1],[2,-1,-1]])
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 5)

    def test_marcar_celda_ya_descubierta(self):
        # estado de tablero de 3x3, 5 minas
        estado: EstadoJuego = { "filas": 3,
                    "columnas": 3,
                    "minas": 5,
                    "tablero": [[2,-1,2],[-1,5,-1],[2,-1,-1]],
                    "tablero_visible": [[' ',BANDERA,'2'],[' ','5',BANDERA],['2',BANDERA,' ']],
                    "juego_terminado": False
        }
        marcar_celda(estado, 1, 1)
        # testeamos que todo sea igual
        self.assertEqual(estado['tablero_visible'], [[' ',BANDERA,'2'],[' ','5',BANDERA],['2',BANDERA,' ']])
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 5)
        self.assertEqual(estado['tablero'], [[2,-1,2],[-1,5,-1],[2,-1,-1]])
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 5)


# tests ejercicio 6 --------------------------------------------------------------
class descubrir_celdaTest(unittest.TestCase):
    def test_descubrir_cero_sin_cascada(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]],
            'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta (y las paredes) sean visibles 
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO],[VACIO, "3", "1"],[VACIO, "2", "0"]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]])
        # Testeamos que haya tres minas en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        # testeamos que el juego todavia no haya terminado
        self.assertFalse(estado['juego_terminado'])
    
    def test_cascada_ceros_con_bandera(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [[2, -1, 1],[-1, 3, 1],[-1, 0, 0]],
            'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, BANDERA, VACIO]],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta y la cascada sea visible
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO],[VACIO, "3", "1"],[VACIO, BANDERA, "0"]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [[2, -1, 1],[-1, 3, 1],[-1, 0, 0]])
        # Testeamos que haya tres minas en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        # testeamos que el juego todavia no haya terminado
        self.assertFalse(estado['juego_terminado'])

    def test_cascada_ceros_sin_bandera(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [[1, -1, 1],[1, 1, 1],[0, 0, 0]],
            'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta y la cascada sea visible
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO],["1", "1", "1"],["0", "0", "0"]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [[1, -1, 1],[1, 1, 1],[0, 0, 0]])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        # testeamos que el juego todavia no haya terminado
        self.assertFalse(estado['juego_terminado'])

    def test_descubrir_celda_con_bomba(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]],
            'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, "3", "1"],[VACIO, "2", "0"]],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 0)
        # Testeamos que todas las bombas sean visibles
        self.assertEqual(estado['tablero_visible'], [[VACIO, BOMBA, VACIO],[BOMBA, "3", "1"],[BOMBA, "2", "0"]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]])
        # Testeamos que haya tres minas en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        # testeamos que el juego este terminado
        self.assertTrue(estado['juego_terminado'])
    
    def test_descubrir_numero(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]],
            'tablero_visible': [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO]],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 1)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO],[VACIO, "2", VACIO]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]])
        # Testeamos que haya tres minas en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        # testeamos que el juego todavia no haya terminado
        self.assertFalse(estado['juego_terminado'])

    def test_descubrir_ultima_celda_segura(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]],
            'tablero_visible': [["2", BANDERA, VACIO],[VACIO, "3", "1"],[VACIO, "2", "0"]],
            'juego_terminado': False
        }
        descubrir_celda(estado, 0, 2)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [["2", BANDERA, "1"],[VACIO, "3", "1"],[VACIO, "2", "0"]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]])
        # Testeamos que haya tres minas en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        # testeamos que el juego esté terminado
        self.assertTrue(estado['juego_terminado'])
    
    def test_cascada_ceros_ultima_segura(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [[1, -1, 1],[1, 1, 1],[0, 0, 0]],
            'tablero_visible': [["1", BANDERA, "1"],[VACIO, "1", VACIO],[VACIO, VACIO, VACIO]],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta y la cascada sean visibles
        self.assertEqual(estado['tablero_visible'], [["1", BANDERA, "1"],["1", "1", "1"],["0", "0", "0"]])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [[1, -1, 1],[1, 1, 1],[0, 0, 0]])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        # testeamos que el juego haya terminado
        self.assertTrue(estado['juego_terminado'])


# tests ejercicio 7 --------------------------------------------------------------
class verificar_victoriaTest(unittest.TestCase):
    def test_es_victoria(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [[-1, 1],[ 1, 1]],
            'tablero_visible': [[VACIO, "1"],["1", "1"]],
            'juego_terminado': False
        }
        # Testeamos que el juego no esté terminado y que haya ganado
        self.assertTrue(verificar_victoria(estado))
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [[-1, 1],[ 1, 1]])
        self.assertEqual(estado['tablero_visible'], [[VACIO, "1"],["1", "1"]])
        # Testeamos que el estado de juego terminado no haya sido modificado
        self.assertFalse(estado['juego_terminado'])
    
    def test_no_es_victoria(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]],
            'tablero_visible': [[VACIO, BANDERA, VACIO],[VACIO, "3", "1"],[VACIO, "2", "0"]],
            'juego_terminado': False
        }
        # Testeamos que el juego no esté terminado y que no haya ganado
        self.assertFalse(verificar_victoria(estado))
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]])
        self.assertEqual(estado['tablero_visible'], [[VACIO, BANDERA, VACIO],[VACIO, "3", "1"],[VACIO, "2", "0"]])
        # Testeamos que el estado de juego terminado no haya sido modificado
        self.assertFalse(estado['juego_terminado'])


# tests ejercicio 8 --------------------------------------------------------------
class reiniciar_juegoTest(unittest.TestCase):
    def test_tablero_8x8_reiniciar(self):
        estado: EstadoJuego = {
            'filas': 8,
            'columnas': 8,
            'minas': 3,
            'tablero': [[0, 1, -1, 1, 0, 0, 0, 0], 
                        [0, 1, 1, 1, 0, 0, 0, 0], 
                        [0, 0, 0, 0, 0, 1, 1, 1], 
                        [0, 0, 0, 0, 0, 1, -1, 1], 
                        [0, 0, 0, 0, 0, 1, 1, 1], 
                        [0, 0, 0, 0, 0, 0, 0, 0], 
                        [0, 1, 1, 1, 0, 0, 0, 0], 
                        [0, 1, -1, 1, 0, 0, 0, 0]],
            'tablero_visible': [["0", "1", BANDERA, VACIO, VACIO, VACIO, VACIO, "0"],
                                [VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],
                                [VACIO, "0", VACIO, VACIO, VACIO, "1", "1", "1"],
                                [VACIO, "0", VACIO, "0", VACIO, BANDERA, VACIO, "1"],
                                [VACIO, "0", "0", VACIO, VACIO, VACIO, VACIO, "1"],
                                [BANDERA, "0", "0", VACIO, VACIO, "0", VACIO, "0"],
                                [VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],
                                [VACIO, "1", BANDERA, "1", VACIO, "0", VACIO, "0"],],
            'juego_terminado': False
        }
        reiniciar_juego(estado)
        # Testeamos que el juego esté reiniciado
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                                                     [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                                                     [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                                                     [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                                                     [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                                                     [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                                                     [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                                                     [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO, VACIO]])
        # Testeamos que haya tres minas en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertEqual(estado['filas'], 8)
        self.assertEqual(estado['columnas'], 8)
        self.assertEqual(estado['minas'], 3)
        self.assertTrue(dimension_correcta(estado['tablero'], 8, 8))
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que es diferente tablero
        self.assertNotEqual(estado['tablero'], [[0, 1, -1, 1, 0, 0, 0, 0], [0, 1, 1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 1, 1], [0, 0, 0, 0, 0, 1, -1, 1], [0, 0, 0, 0, 0, 1, 1, 1], [0, 0, 0, 0, 0, 0, 0, 0], [0, 1, 1, 1, 0, 0, 0, 0], [0, 1, -1, 1, 0, 0, 0, 0]])

    def test_tablero_3x4_reiniciar(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 4,
            'minas': 3,
            'tablero': [[1, -1, 2, 1],[2, 3, -1, 1],[-1, 2, 1, 1]],
            'tablero_visible': [["1", BANDERA,"2", "1"],[VACIO, "3", VACIO, "1"],[VACIO, VACIO, VACIO, "1"]],
            'juego_terminado': False
        }
        reiniciar_juego(estado)
        # Testeamos que el juego esté reiniciado
        self.assertEqual(estado['tablero_visible'], [[VACIO, VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO, VACIO],[VACIO, VACIO, VACIO, VACIO]])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 4)
        self.assertEqual(estado['minas'], 3)
        self.assertTrue(dimension_correcta(estado['tablero'], 3, 4))
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que es diferente tablero
        self.assertNotEqual(estado['tablero'], [[1, -1, 2, 1],[2, 3, -1, 1],[-1, 2, 1, 1]])



# tests ejercicio 9 --------------------------------------------------------------
class guardar_estadoTest(unittest.TestCase):
    def test_tablero_3x3_guardar(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]],
            'tablero_visible': [[VACIO, BANDERA, VACIO],[VACIO, "3", "1"],[VACIO, "2", "0"]],
            'juego_terminado': False
        }
        ruta_directorio = "carpetas_archivos_prueba/guardar_juego3x3"
        guardar_estado(estado, ruta_directorio)
        arch_tablero = "carpetas_archivos_prueba/guardar_juego3x3/tablero.txt"
        arch_tablero_visible = "carpetas_archivos_prueba/guardar_juego3x3/tablero_visible.txt"
        # abrimos los archivos para leerlos
        arch_tablero_open = open(arch_tablero, 'r')
        arch_tablero_visible_open = open(arch_tablero_visible, 'r')
        contenido_tablero = arch_tablero_open.read()
        contenido_tablero_visible = arch_tablero_visible_open.read()
        # cerramos los archivos
        arch_tablero_open.close()
        arch_tablero_visible_open.close()
        # testeamos que el contenido de los archivos sea lo que esperamos
        self.assertEqual(contenido_tablero, "2,-1,1\n-1,3,1\n-1,2,0")
        self.assertEqual(contenido_tablero_visible, "?,*,?\n?,3,1\n?,2,0")
    
    def test_tablero_8x8_guardar(self):
        estado: EstadoJuego = {
            'filas': 8,
            'columnas': 8,
            'minas': 3,
            'tablero': [[0, 1, -1, 1, 0, 0, 0, 0],[0, 1, 1, 1, 0, 0, 0, 0],[0, 0, 0, 0, 0, 1, 1, 1],[0, 0, 0, 0, 0, 1, -1, 1],[0, 0, 0, 0, 0, 1, 1, 1],[0, 0, 0, 0, 0, 0, 0, 0],[0, 1, 1, 1, 0, 0, 0, 0],[0, 1, -1, 1, 0, 0, 0, 0]],
            'tablero_visible': [["0", "1", BANDERA, VACIO, VACIO, VACIO, VACIO, "0"],[VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "0", VACIO, VACIO, VACIO, "1", "1", "1"],[VACIO, "0", VACIO, "0", VACIO, BANDERA, VACIO, "1"],[VACIO, "0", "0", VACIO, VACIO, VACIO, VACIO, "1"],[BANDERA, "0", "0", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "1", BANDERA, "1", VACIO, "0", VACIO, "0"]],
            'juego_terminado': False
        }
        ruta_directorio = "carpetas_archivos_prueba/guardar_juego8x8"
        guardar_estado(estado, ruta_directorio)
        arch_tablero = "carpetas_archivos_prueba/guardar_juego8x8/tablero.txt"
        arch_tablero_visible = "carpetas_archivos_prueba/guardar_juego8x8/tablero_visible.txt"
        # abrimos los archivos para leerlos
        arch_tablero_open = open(arch_tablero, 'r')
        arch_tablero_visible_open = open(arch_tablero_visible, 'r')
        contenido_tablero = arch_tablero_open.read()
        contenido_tablero_visible = arch_tablero_visible_open.read()
        # cerramos los archivos
        arch_tablero_open.close()
        arch_tablero_visible_open.close()
        # testeamos que el contenido de los archivos sea lo que esperamos
        self.assertEqual(contenido_tablero, "0,1,-1,1,0,0,0,0\n0,1,1,1,0,0,0,0\n0,0,0,0,0,1,1,1\n0,0,0,0,0,1,-1,1\n0,0,0,0,0,1,1,1\n0,0,0,0,0,0,0,0\n0,1,1,1,0,0,0,0\n0,1,-1,1,0,0,0,0")
        self.assertEqual(contenido_tablero_visible, "0,1,*,?,?,?,?,0\n?,1,1,?,?,0,?,0\n?,0,?,?,?,1,1,1\n?,0,?,0,?,*,?,1\n?,0,0,?,?,?,?,1\n*,0,0,?,?,0,?,0\n?,1,1,?,?,0,?,0\n?,1,*,1,?,0,?,0")



class cargar_estadoTest(unittest.TestCase):
    def test_tablero_3x3_cargar(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [[1, -1, 1],[1, 1, 1],[0, 0, 0]],
            'tablero_visible': [["1", BANDERA, "1"],[VACIO, "1", VACIO],[VACIO, VACIO, VACIO]],
            'juego_terminado': False
        }
        ruta_directorio = "carpetas_archivos_prueba/guardar_juego3x3"
        cargar_estado(estado, ruta_directorio)
        
        self.assertEqual(estado['tablero'], [[2, -1, 1],[-1, 3, 1],[-1, 2, 0]])
        self.assertEqual(estado['tablero_visible'], [[VACIO, BANDERA, VACIO],[VACIO, "3", "1"],[VACIO, "2", "0"]])
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertFalse(estado['juego_terminado'])

    def test_cargar_archivo_inexistente(self):
        estado: EstadoJuego = {
            'filas': 8,
            'columnas': 8,
            'minas': 3,
            'tablero': [[0, 1, -1, 1, 0, 0, 0, 0],[0, 1, 1, 1, 0, 0, 0, 0],[0, 0, 0, 0, 0, 1, 1, 1],[0, 0, 0, 0, 0, 1, -1, 1],[0, 0, 0, 0, 0, 1, 1, 1],[0, 0, 0, 0, 0, 0, 0, 0],[0, 1, 1, 1, 0, 0, 0, 0],[0, 1, -1, 1, 0, 0, 0, 0]],
            'tablero_visible': [["0", "1", BANDERA, VACIO, VACIO, VACIO, VACIO, "0"],[VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "0", VACIO, VACIO, VACIO, "1", "1", "1"],[VACIO, "0", VACIO, "0", VACIO, BANDERA, VACIO, "1"],[VACIO, "0", "0", VACIO, VACIO, VACIO, VACIO, "1"],[BANDERA, "0", "0", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "1", BANDERA, "1", VACIO, "0", VACIO, "0"]],
            'juego_terminado': False
        }
        ruta_directorio = "carpetas_archivos_prueba/cargar_archivo_inexistente"
        
        self.assertFalse(cargar_estado(estado, ruta_directorio))
    
    def test_cargar_juego_caracteres_no_validos(self):
        estado: EstadoJuego = {
            'filas': 8,
            'columnas': 8,
            'minas': 3,
            'tablero': [[0, 1, -1, 1, 0, 0, 0, 0],[0, 1, 1, 1, 0, 0, 0, 0],[0, 0, 0, 0, 0, 1, 1, 1],[0, 0, 0, 0, 0, 1, -1, 1],[0, 0, 0, 0, 0, 1, 1, 1],[0, 0, 0, 0, 0, 0, 0, 0],[0, 1, 1, 1, 0, 0, 0, 0],[0, 1, -1, 1, 0, 0, 0, 0]],
            'tablero_visible': [["0", "1", BANDERA, VACIO, VACIO, VACIO, VACIO, "0"],[VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "0", VACIO, VACIO, VACIO, "1", "1", "1"],[VACIO, "0", VACIO, "0", VACIO, BANDERA, VACIO, "1"],[VACIO, "0", "0", VACIO, VACIO, VACIO, VACIO, "1"],[BANDERA, "0", "0", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "1", "1", VACIO, VACIO, "0", VACIO, "0"],[VACIO, "1", BANDERA, "1", VACIO, "0", VACIO, "0"]],
            'juego_terminado': False
        }
        ruta_directorio = "carpetas_archivos_prueba/cargar_caracteres_no_validos"
        self.assertFalse(cargar_estado(estado, ruta_directorio))


if __name__ == '__main__':
    unittest.main(verbosity=2)