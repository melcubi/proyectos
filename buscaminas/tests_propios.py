from typing import TextIO
import unittest
from buscaminas import (crear_juego, descubrir_celda, marcar_celda, obtener_estado_tablero_visible,
                               reiniciar_juego, colocar_minas, calcular_numeros, verificar_victoria,
                             guardar_estado, tablero_visible_cambiado, son_matriz_y_misma_dimension, 
                             cambiar_tipo_tablero, cargar_estado, tokenizar, todas_celdas_seguras_descubiertas,
                              BOMBA, BANDERA, VACIO, EstadoJuego)


'''
Ayudamemoria: entre los métodos para testear están los siguientes:

    self.assertEqual(a, b) -> testea que a y b tengan el mismo valor
    self.assertTrue(x)     -> testea que x sea True
    self.assertFalse(x)    -> testea que x sea False
    self.assertIn(a, b)    -> testea que a esté en b (siendo b una lista o tupla)
'''
def cant_minas_en_tablero(tablero: list[list[int]]) -> int:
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

class colocar_minasTest(unittest.TestCase):
    def test_tablero_minimo(self):
        filas = 2
        columnas = 2
        minas = 1
        
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)

        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
    
    def test_tablero_grande_muchas_minas(self):
        filas = 10
        columnas = 10
        minas = 99
        
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
    
    def test_tablero_grande_una_mina(self):
        filas = 10
        columnas = 10
        minas = 1
        
        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
    
    def test_tablero_rectangular(self):
        filas = 10
        columnas = 8
        minas = 50

        tablero: list[list[int]] = colocar_minas(filas, columnas, minas)
        
        self.assertTrue(son_solo_ceros_y_bombas(tablero))
        self.assertEqual(cant_minas_en_tablero(tablero), minas)
        


class calcular_numerosTest(unittest.TestCase):
    def test_tablero_minimo(self):
        tablero = [[0,0],
                   [-1, 0]]

        calcular_numeros(tablero)
        # Testeamos que el tablero tenga los números correctos
        self.assertEqual(tablero, [[1,1],
                                   [-1, 1]])
    
    def test_tablero_mediano(self):
        tablero = [[-1,0,0,0,-1],[0,-1,0,0,0],[0,0,0,-1,0],[0,0,-1,0,0],[0,-1,0,0,0]]
        calcular_numeros(tablero)
        self.assertEqual(tablero, [[-1,2,1,1,-1],[2,-1,2,2,2],[1,2,3,-1,1],[1,2,-1,2,1],[1,-1,2,1,0]])
    
    def test_tablero_rectangular(self):
        tablero = [[0,-1,0],[-1,0,-1]]
        calcular_numeros(tablero)
        self.assertEqual(tablero, [[2,-1,2],[-1,3,-1]])
    
    def test_casi_todas_bombas(self):
        tablero = [[0,-1,-1],[-1,-1,-1]]
        calcular_numeros(tablero)
        self.assertEqual(tablero, [[3,-1,-1],[-1,-1,-1]])

class crear_juegoTest(unittest.TestCase):
    def test_crear_juego_matriz_cuadrada(self):
        filas = 10
        columnas = 10
        minas = 8
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))

        self.assertTrue(son_matriz_y_misma_dimension(estado['tablero'], estado["tablero_visible"]))
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)
    
    def test_crear_juego_matriz_rectangular(self):
        filas = 10
        columnas = 8
        minas = 79
        estado: EstadoJuego = crear_juego(filas, columnas, minas)
        
        for fila in estado['tablero_visible']:
            for celda in fila:
                self.assertEqual(celda, VACIO)
        
        self.assertTrue(dimension_correcta(estado['tablero'], filas, columnas))
        self.assertTrue(dimension_correcta(estado['tablero_visible'], filas, columnas))

        self.assertTrue(son_matriz_y_misma_dimension(estado['tablero'], estado["tablero_visible"]))
        self.assertEqual(estado['filas'], filas)
        self.assertEqual(estado['columnas'], columnas)
        self.assertEqual(estado['minas'], minas)
        self.assertFalse(estado['juego_terminado'])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), minas)
    

class marcar_celdaTest(unittest.TestCase):
    def test_marcar_celda(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [VACIO, VACIO],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        marcar_celda(estado, 0, 0)
        # Testeamos que sólo la celda marcada sea visible
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, VACIO],
            [VACIO, VACIO]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [1, 1]
        ])
        self.assertFalse(estado['juego_terminado'])
        # Testeamos que haya una mina en el tablero
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
    
    def test_desmarcar_celda(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, VACIO],
                [VACIO, VACIO]
            ],
            'juego_terminado': False}
        marcar_celda(estado,0,0)
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            [VACIO, VACIO]])
        
    def test_juego_terminado(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, 1],
                [1, 1]
            ],
            'juego_terminado': True}
        marcar_celda(estado,0,0)
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, 1],
            [1, 1]])
    
    def test_celda_descubierta(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [1, 1]
            ],
            'tablero_visible': [
                [BANDERA, 1],
                [VACIO, VACIO]
            ],
            'juego_terminado': False}
        marcar_celda(estado,0,1)
        self.assertEqual(estado['tablero_visible'], [
            [BANDERA, 1],
            [VACIO, VACIO]])
        
class descubrir_celdaTest(unittest.TestCase):
    def test_descubrir_celda(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado, 2, 2)
        # Testeamos que la celda descubierta sea visible
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO, VACIO],
            [VACIO, "3", "1"],
            [VACIO, "2", "0"]
        ])
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])

        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertFalse(estado['juego_terminado'])

    def test_posicion_es_bomba(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado,0,1)
        self.assertEqual(estado['tablero_visible'],[
            [VACIO, BOMBA,VACIO],
            [BOMBA,VACIO,VACIO],
            [BOMBA,VACIO,VACIO]
        ])
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertTrue(estado['juego_terminado'])

    def test_todas_las_celdas_estan_descubiertas(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                ['2', VACIO, '1'],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado,2,2)
        self.assertEqual(estado['tablero_visible'],[
            ['2',VACIO,'1'],
            [VACIO,'3','1'],
            [VACIO,'2','0']
        ])
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertTrue(estado['juego_terminado'])

    def test_solo_hay_una_bomba(self):
        estado = {
            'filas' : 5,
            'columnas':5,
            'minas' : 1,
            'tablero':[
                [0,0,0,0,0],
                [0,0,0,0,0],
                [0,0,-1,0,0],
                [0,0,0,0,0],
                [0,0,0,0,0]
            ],
            'tablero_visible':[
                [VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO],
                [VACIO,VACIO,VACIO,VACIO,VACIO]
            ],
            'juego_terminado' : False
        }
        descubrir_celda(estado,4,4)
        self.assertEqual(estado['tablero_visible'],[
            ['0','0','0','0','0'],
            ['0','0','0','0','0'],
            ['0','0',VACIO,'0','0'],
            ['0','0','0','0','0'],
            ['0','0','0','0','0']
        ])
        self.assertEqual(estado['filas'], 5)
        self.assertEqual(estado['columnas'], 5)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
                [0,0,0,0,0],
                [0,0,0,0,0],
                [0,0,-1,0,0],
                [0,0,0,0,0],
                [0,0,0,0,0]
        ])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        self.assertTrue(estado['juego_terminado'])
    
    def test_posicion_mayor_a_cero(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 3,
            'tablero': [
                [2, -1, 1],
                [-1, 3, 1],
                [-1, 2, 0]
            ],
            'tablero_visible': [
                ['2', VACIO, '1'],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        descubrir_celda(estado,1,1)
        self.assertEqual(estado['tablero_visible'],[
            ['2',VACIO,'1'],
            [VACIO,'3',VACIO],
            [VACIO,VACIO,VACIO]
        ])
        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 3)
        self.assertEqual(estado['tablero'], [
            [2, -1, 1],
            [-1, 3, 1],
            [-1, 2, 0]
        ])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 3)
        self.assertFalse(estado['juego_terminado'])


class verificar_victoriaTest(unittest.TestCase):
    def test_es_victoria(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                ["1", "1"]
            ],
            'juego_terminado': False
        }
        self.assertTrue(verificar_victoria(estado))
        
        # Testeamos que el resto no se modificó
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, "1"],
            ["1", "1"]
        ])
        self.assertFalse(estado['juego_terminado'])

    def test_no_todas_descubiertas(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, VACIO],
                ["1", "1"]
            ],
            'juego_terminado': False
        }
        self.assertFalse(verificar_victoria(estado))
        
        #Testeamos que estado no haya sido modificado
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            ["1", "1"]
        ])
        self.assertFalse(estado['juego_terminado'])

    def test_bomba_descubierta(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [BOMBA, VACIO],
                ["1", "1"]
            ],
            'juego_terminado': False
        }
        self.assertFalse(verificar_victoria(estado))

        #Testeamos que estado no haya sido modificado
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [BOMBA, VACIO],
            ["1", "1"]
        ])
        self.assertFalse(estado['juego_terminado'])
   
class obtener_estado_tableroTest(unittest.TestCase):
    def test_cuadrado_minimo(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        
        self.assertEqual(obtener_estado_tablero_visible(estado), [
            [VACIO, "1"],
            [VACIO, VACIO]
        ])
        
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, "1"],
            [VACIO, VACIO]
        ])
        self.assertFalse(estado['juego_terminado'])
    
    def test_tablero_mediano(self):
        estado: EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [
                [-1, 1,0],
                [ 1, 1,0],
                [0,0,0]
            ],
            'tablero_visible': [
                [VACIO, VACIO,VACIO],
                [VACIO, "1",VACIO],
                [VACIO,VACIO,VACIO]
            ],
            'juego_terminado': False
        }
        self.assertEqual(obtener_estado_tablero_visible(estado), [
                [VACIO, VACIO,VACIO],
                [VACIO, "1",VACIO],
                [VACIO,VACIO,VACIO]
        ])

        self.assertEqual(estado['filas'], 3)
        self.assertEqual(estado['columnas'], 3)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(estado['tablero'], [
                [-1, 1,0],
                [ 1, 1,0],
                [0,0,0]
        ])
        self.assertEqual(estado['tablero_visible'], [
                [VACIO, VACIO,VACIO],
                [VACIO, "1",VACIO],
                [VACIO,VACIO,VACIO]
        ])
        self.assertFalse(estado['juego_terminado'])
    


class reiniciar_juegoTest(unittest.TestCase):
    def test_cuadrado_minimo(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        reiniciar_juego(estado)
        
        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            [VACIO, VACIO]
        ])
        
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(len(estado['tablero']), 2)
        self.assertEqual(len(estado['tablero'][0]), 2)
        self.assertFalse(estado['juego_terminado'])
        
        self.assertNotEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])

    def test_reiniciar_juego_terminado(self):
        estado: EstadoJuego = {
            'filas': 5,
            'columnas': 6,
            'minas': 6,
            'tablero': [
                [ 1, 1, 2,-1,-1, 1],
                [ 1,-1, 3, 3, 2, 1],
                [ 1, 2,-1, 2, 1, 1],
                [ 1, 2, 1, 2,-1, 1],
                [-1, 1, 0, 1, 1, 1]
            ],
            'tablero_visible': [
                ["1", "1", "2", BANDERA, BANDERA, "1"],
                ["1", BANDERA, "3", "3", "2", "1"],
                ["1", "2", BANDERA, "2", "1", "1"],
                ["1", "2", "1", "2", BANDERA, "1"],
                [BANDERA, "1", "0", "1", "1", "1"]
            ],
            'juego_terminado': True
        }
        reiniciar_juego(estado)
    
        self.assertFalse(estado["juego_terminado"])
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 6)
        self.assertEqual(estado['filas'], 5)
        self.assertEqual(estado['columnas'], 6)
        self.assertEqual(estado['minas'], 6)
        self.assertEqual(len(estado['tablero']), 5)
        self.assertEqual(len(estado['tablero'][0]), 6)
        self.assertEqual(estado["tablero_visible"], [
                [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO, VACIO, VACIO, VACIO]
            ])
        self.assertNotEqual(estado['tablero'], [
                [ 1, 1, 2,-1,-1, 1],
                [ 1,-1, 3, 3, 2, 1],
                [ 1, 2,-1, 2, 1, 1],
                [ 1, 2, 1, 2,-1, 1],
                [-1, 1, 0, 1, 1, 1]
            ])
    
    def test_juego_perdido(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [BOMBA, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        reiniciar_juego(estado)

        self.assertEqual(estado['tablero_visible'], [
            [VACIO, VACIO],
            [VACIO, VACIO]
        ])
        
        self.assertEqual(cant_minas_en_tablero(estado['tablero']), 1)
        self.assertEqual(estado['filas'], 2)
        self.assertEqual(estado['columnas'], 2)
        self.assertEqual(estado['minas'], 1)
        self.assertEqual(len(estado['tablero']), 2)
        self.assertEqual(len(estado['tablero'][0]), 2)
        self.assertFalse(estado['juego_terminado'])
        
        self.assertNotEqual(estado['tablero'], [
            [-1, 1],
            [ 1, 1]
        ])

class guardar_estadoTest(unittest.TestCase):
    def test_tablero_variado(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [ 1, -1],
                [ 1, 1]
            ],
            'tablero_visible': [
                ["1", BANDERA],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        tablero = open("./tablero.txt","r")
        contenido_tablero = tokenizar(tablero.readlines(),",")
        tablero.close()
        cambiar_tipo_tablero(contenido_tablero)
        tablero_visible = open("./tablero_visible.txt","r")
        contenido_tablero_visible = tokenizar(tablero_visible.readlines(),",")
        tablero_visible.close()
        tablero_visible_cambiado(contenido_tablero_visible)

        self.assertEqual(estado["tablero"],contenido_tablero)
        self.assertEqual(estado["tablero_visible"],contenido_tablero_visible)
        self.assertTrue(estado["filas"] == len(contenido_tablero))
        self.assertTrue(estado["filas"] == len(contenido_tablero_visible))
        self.assertTrue(estado["columnas"] == len(contenido_tablero[0]))
        self.assertTrue(estado["columnas"] == len(contenido_tablero_visible[0]))
        return
    
    def test_tablero_con_vacio(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, VACIO],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        tablero = open("./tablero.txt","r")
        contenido_tablero = tokenizar(tablero.readlines(),",")
        tablero.close()
        cambiar_tipo_tablero(contenido_tablero)
        tablero_visible = open("./tablero_visible.txt","r")
        contenido_tablero_visible = tokenizar(tablero_visible.readlines(),",")
        tablero_visible.close()
        tablero_visible_cambiado(contenido_tablero_visible)

        self.assertEqual(estado["tablero"],contenido_tablero)
        self.assertEqual(estado["tablero_visible"],contenido_tablero_visible)  
        return

class cargar_estadoTest(unittest.TestCase):
    def test_caso_True(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [BANDERA, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        estado_copia:EstadoJuego = {}
        #Vemos si se cargo correctamente el estado
        self.assertTrue(cargar_estado(estado_copia,"."))
        self.assertEqual(estado_copia["filas"],estado["filas"])
        self.assertEqual(estado_copia["columnas"],estado["columnas"])
        self.assertEqual(estado_copia["minas"],estado["minas"])
        self.assertEqual(estado_copia["tablero"],estado["tablero"])
        self.assertEqual(estado_copia["tablero_visible"],estado["tablero_visible"])
        self.assertEqual(estado_copia["juego_terminado"],estado["juego_terminado"])
        return
    
    def test_caso_distinta_dimension(self):
        estado:EstadoJuego = {
            'filas': 3,
            'columnas': 3,
            'minas': 1,
            'tablero': [
                [-1, 1, 0],
                [ 1, 1, 0],
                [ 0, 0, 0]
            ],
            'tablero_visible': [
                [VACIO, "1", VACIO],
                [VACIO, VACIO, VACIO],
                [VACIO, VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        archivo:TextIO= open("./tablero.txt","w")
        archivo.write("-1,1,0\n\n0")
        archivo.close()

        estado:EstadoJuego = {}

        self.assertFalse(cargar_estado(estado,"."))
        self.assertEqual(estado,{})
        return
    
    def test_caso_no_valores_validos(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        archivo:TextIO = open("./tablero.txt","w")
        archivo.write("10,1\n1,1")
        archivo.close()

        estado:EstadoJuego = {}

        self.assertFalse(cargar_estado(estado,"."))
        self.assertEqual(estado,{})
        return

    def test_caso_sin_minas(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        archivo:TextIO= open("./tablero.txt","w")
        archivo.write("1,1\n1,1")
        archivo.close()

        estado:EstadoJuego = {}
        
        self.assertFalse(cargar_estado(estado,"."))
        self.assertEqual(estado,{})
        return
    
    def test_caso_mal_calculados_numeros(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        archivo:TextIO = open("./tablero.txt","w")
        archivo.write("-1,1\n3,1")
        archivo.close()

        estado:EstadoJuego = {}
        
        self.assertFalse(cargar_estado(estado,"."))
        self.assertEqual(estado,{})
        return
    
    def test_caso_tablero_no_corresponde_a_tablero_visible(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        archivo:TextIO = open("./tablero_visible.txt","w")
        archivo.write("?,2\n?,?")
        archivo.close()

        estado:EstadoJuego = {}
        
        self.assertFalse(cargar_estado(estado,"."))
        self.assertEqual(estado,{})
        return
    
    def test_caso_no_existe_archivo(self):
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                [VACIO, VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        estado:EstadoJuego= {}
        self.assertFalse(cargar_estado(estado,"./no_existe.txt"))
        self.assertEqual(estado,{})
        return
    
    def test_caso_juego_terminado(self):
        #que no cumpla la condicion de que tiene que haber al menos un ? 
        #en tablero_visible en donde en misma posicion en tablero haya un numero mayor a 0
        estado: EstadoJuego = {
            'filas': 2,
            'columnas': 2,
            'minas': 1,
            'tablero': [
                [-1, 1],
                [ 1, 1]
            ],
            'tablero_visible': [
                [VACIO, "1"],
                ["1", VACIO]
            ],
            'juego_terminado': False
        }
        guardar_estado(estado,".")
        archivo:TextIO = open("./tablero_visible.txt","w")
        archivo.write("VACIO,1\n1,1")
        archivo.close()

        estado:EstadoJuego= {}
        self.assertFalse(cargar_estado(estado,"."))
        self.assertEqual(estado,{})
        return

class todas_celdas_seguras_descubiertasTest(unittest.TestCase):
    def test_todas_celdas_seguras_descubiertas(self):
        tablero = [
            [-1,2,1],
            [1,2,-1],
            [0,1,1]
        ]
        tablero_visible = [
            [BANDERA,"2","1"],
            ["1","2",VACIO],
            ["0","1","1"]
        ]
        self.assertTrue(todas_celdas_seguras_descubiertas(tablero,tablero_visible))
        self.assertEqual(tablero,[
            [-1,2,1],
            [1,2,-1],
            [0,1,1]
        ])
        self.assertEqual(tablero_visible,[
            [BANDERA,"2","1"],
            ["1","2",VACIO],
            ["0","1","1"]
        ])
    def test_no_todas_celdas_seguras_descubiertas(self):
        tablero = [
            [-1,2,1],
            [1,2,-1],
            [0,1,1]
        ]
        tablero_visible = [
            [BANDERA,"2","1"],
            ["1","2",VACIO],
            ["0",VACIO,"1"]
        ]
        self.assertFalse(todas_celdas_seguras_descubiertas(tablero,tablero_visible))
        self.assertEqual(tablero,[
            [-1,2,1],
            [1,2,-1],
            [0,1,1]
        ])
        self.assertEqual(tablero_visible,[
            [BANDERA,"2","1"],
            ["1","2",VACIO],
            ["0",VACIO,"1"]
        ])



if __name__ == '__main__':
    unittest.main(verbosity=2)
