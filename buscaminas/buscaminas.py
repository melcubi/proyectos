import random
from typing import Any
from typing import TextIO
import os

# Constantes para dibujar
BOMBA = chr(128163)  # simbolo de una mina
BANDERA = chr(128681)  # simbolo de bandera blanca
VACIO = " "  # simbolo vacio inicial

# Tipo de alias para el estado del juego
EstadoJuego = dict[str, Any]

def existe_archivo(ruta_directorio: str, nombre_archivo:str) -> bool:
    """
    Chequea si existe el archivo en la ruta dada
    
    Argumentos: 
        ruta_directorio: str de ruta donde esta el archivo
        nombre_archivo: str de nombre del archivo a chequear

    Returns:
        True si existe el archivo, False en caso contrario
    """
    return os.path.exists(os.path.join(ruta_directorio, nombre_archivo))

def crear_matriz(filas: int, columnas: int, valor_inicial)-> list[list]:
    """
    Crea una matriz filas X columnas, con cada elemento igual a valor_inicial
    
    Argumentos: 
        filas, columnas: entero mayor a 0
        valor_inicial: valor con el que se llenara la matriz,
            no tipado ya que podria ser int o str (valido para tablero y tablero_visible)

    Returns:
        Matriz de tamaño filas X columnas, con cada elemento igual a valor_inicial
    """
    matriz:list[list[int]] = []
    for f in range(0, filas):
        fila = []
        for c in range(0, columnas):
            fila.append(valor_inicial)
        matriz.append(fila)
    return matriz


def obtener_posiciones_aleatorias(cant:int, filas:int, columnas:int) -> list[(int,int)]:
    """
    Crea una lista en donde guarda aleatoriamente posiciones (i,j) con 0<=i<filas y 0<=j<columnas.
    El largo de la lista sera igual a cant
    
    Argumentos: 
        filas, columnas: entero mayor a 0
        cant: entero mayor a 0, cantidad de posiciones aleatorias a buscar

    Returns:
        Lista de largo cant, con las posiciones obtenidas de manera aleatoria
    """
    lista:list = []
    for i in range(0,cant):
        i = random.randint(0,filas-1)
        j = random.randint(0,columnas-1)
        while (i,j) in lista:
            i = random.randint(0,filas-1)
            j = random.randint(0,columnas-1)
        lista.append((i,j))
    return lista

def colocar_minas(filas:int, columnas: int, minas:int) -> list[list[int]]:
    """
    Crea una matriz de filas X columnas llena de 0, a la que luego se le colocaran de manera aleatoria minas
    
    Argumentos: 
        filas, columnas: entero mayor a 0
        minas: entero mayor a 0, cantidad de minas representadas en la matriz como -1

    Returns:
        Matriz de filas X columnas, con valores 0 y -1 y tantos -1 como minas
    """
    matriz:list[list[int]] = crear_matriz(filas,columnas,0)
    lista_pos_minas:list[(int,int)] = obtener_posiciones_aleatorias(minas,filas,columnas)
    for i,j in lista_pos_minas:
        matriz[i][j] = -1
    return matriz

def calcular_numeros(tablero: list[list[int]]) -> None:
    """
    Dada una matriz recibida por parametro con unicamente valores 0 y -1, modifica dicha matriz.
    En donde sea 0 sera cambiado por la cantidad de bombas a su alrededor.
    En donde sea -1 no cambiara dicho valor.
    
    Argumentos: 
        tablero: matriz con unicamente valores 0 y -1. Sera modificada.
    Returns:
        None.
        Modifica directamente tablero.
    """
    alrededor:list[(int,int)] = [(0,1),(0,-1),(1,0),(1,1),(1,-1),(-1,0),(-1,-1),(-1,1)]
    for i in range(0,len(tablero)):
        for j in range(0,len(tablero[0])):
            if tablero[i][j]!=-1:
                cont:int = 0
                for a1,a2 in alrededor:
                    pos_i:int = i + a1
                    pos_j:int = j + a2
                    if pos_i>=0 and pos_j>=0 and pos_i<len(tablero) and pos_j<len(tablero[0]):
                        if tablero[pos_i][pos_j]==-1:
                            cont+=1
                tablero[i][j]=cont
    return


def crear_juego(filas:int, columnas:int, minas:int) -> EstadoJuego:
    """
    Crea el diccionario EstadoJuego en donde se guarda la informacion correspondiente a un juego.
    Crea dos matrices:
        - tablero usando crear_matriz, colocar_numeros y calcular_numeros.
        - tablero_visible usando crear_matriz, llena de vacios.
        - filas, columnas, minas son correspondientes a lo recibido por parametro
        - juego_terminado es inicialmente False
    
    Argumentos: 
        filas,columnas: enteros mayores a 0
        minas: entero mayor a 0 y menor a filas*columnas
    Returns:
        EstadoJuego: diccionario que contiene informacion sobre el juego, contiene: 
            filas, columnas, minas, tablero_visible, tablero y juego_terminado
    """
    tablero_visible:list[list[str]] = crear_matriz(filas,columnas,' ')
    tablero:list[list[int]] = colocar_minas(filas,columnas,minas)

    calcular_numeros(tablero) 
    
    estado:dict= {"filas":filas, "columnas":columnas, "minas":minas, "tablero_visible":tablero_visible, "juego_terminado": False, "tablero": tablero} 
    return estado

def todas_celdas_seguras_descubiertas(tablero: list[list[int]], tablero_visible:list[list[str]])-> bool:
    """
    Chequea si todas las celdas que no son -1 en tablero ya estan descubiertas en tablero_visible
    
    Argumentos: 
        tablero: perteneciente a un EstadoJuego valido, matriz con numeros enteros
        tablero_visible: perteneciente a un EstadoJuego valido, matriz con str
    Returns:
        True si para cada posicion distinta a -1 en tablero es igual a la misma posicion en tablero_visible,
        o sea esta descubierta esa celda, y  si es igual a -1 en tablero_visible es igual a VACIO o BANDERA
        False en el caso contrario.
    """
    res: bool = True
    for i in range(0,len(tablero)):
        for j in range(0, len(tablero[i])):
            if tablero[i][j] == -1:
                if tablero_visible[i][j] != VACIO and tablero_visible[i][j] != BANDERA:
                    res = False
            elif tablero[i][j] != -1 and tablero_visible[i][j] != str(tablero[i][j]):
                res = False 
    return res 

def obtener_estado_tablero_visible(estado: EstadoJuego) -> list[list[str]]:
    """
    Realiza una copia de nuestro tablero_visible.
    
    Argumentos: 
        estado: diccionario EstadoJuego, nos es relevante estado[tablero_visible], no sufre cambios.
    Returns:
        Copia de estado[tablero_visible].
    """
    estado_tablero_visible:EstadoJuego = estado["tablero_visible"].copy()
    return estado_tablero_visible


def marcar_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """
    Dado un estado de juego, si el juego no esta terminado, cambia en el tablero visible 
    la posicion dada (fila,columna). Si la posicion era VACIO, la marca como BANDERA.
    Si la posicion era BANDERA, la marca como VACIO

    Argumentos:
        estado: diccionario que indica la cantidad de filas, columnas y minas que tiene el tablero de juego, 
    el tablero, el tablero visible y si el juego esta terminado. 
        fila: fila en la que se encuentra la posicion que quiero modificar.
        columna: columna en la que se encuentra la posicion que quiero modificar.

    Returns:
        None.
        Modifica directamente el estado.Mas precisamente el tablero_visible que se encuentra en el estado. 

    """
    tablero_visible = estado["tablero_visible"]
    if estado["juego_terminado"] == False:
        if tablero_visible[fila][columna] == VACIO:
            tablero_visible[fila][columna] = BANDERA
        elif tablero_visible[fila][columna] == BANDERA:
            tablero_visible[fila][columna] = VACIO
    return

def es_posicion_valida(i:int,j:int,tablero:list[list[int]],tablero_visible:list[list[str]])-> bool:
    """
    Chequea si dado un i, cumple que 0<= i < len(tablero), un j cumple que  0<= j< len(tablero).
    Y ademas si esa posicion (i,j) en el tablero no representa una BANDERA.

    Argumentos:
        i: entero que indica una fila de un tablero.
        j: entero que indica una columna en un tablero.
        tablero: matriz cuyas posiciones son enteros entre -1 y 8 inclusive 
        tablero_visible: matriz cuyas posiciones son VACIO o BANDERA 

    Returns:
        Devuelve True si se cumplen las condiciones dadas. De no ser el caso, devuelve False 
    """
    return i>=0 and j>=0 and i<len(tablero) and j<len(tablero[0]) and tablero[i][j]!=-1 and tablero_visible[i][j]!= BANDERA

def es_borde(f,c,tablero)->bool:
    """
    Chequea si la posicion en la fila y columna dada esta en los bordes de la matriz(son 0 o longitud del tablero -1)

    Argumentos:
        fila,columna: entero mayor a 0
        tablero: matriz con minas y numeros calculados de alrededor

    Returns:
        True o False segun si la posicion es parte del borde o no
    """
    return f==0 or c==0 or f==len(tablero)-1 or c==len(tablero[0])-1

def recursion(tablero:list[list[int]],tablero_visible:list[list[str]],f:int,c:int,resfinal:list[list[tuple[int,int]]],
              resparcial:list[tuple[int,int]],elementos_disponibles:list[list[bool]]):
    """"
    Dada una posicion (f,c) en tablero, toma una posicion a su alrededor y se fija si la nueva posicion es 
    valida y esta disponible. De ser asi, agrega la posicion nueva a resparcial
    y quita la disponibilidad de esta posicion en elementos_disponibles. Una vez hecho esto, 
    verifica si la nueva posicion en tablero es igual a 0.
    Si lo es, vuelve a entrar a esta funcion pero con la nueva posicion. Si la nueva posicion es distinta de 0 
    en el tablero, o es una posicion borde, agrega una copia de resparcial al resfinal. Finalmente quita esta 
    nueva  posicion de respacial para poder seguir con otra posicion que este alrededor de la posicion original.
    Todo esto se repetira, cuantos casos recusivos haya.Es decir, cada vez que una posicion de su alrededor tenga
    valor 0, se volvera a repetir la recursion.

    Argumentos:
        f: entero que indica una fila de un tablero.
        c: entero que indica una columna en un tablero.
        tablero: matriz cuyas posiciones son enteros entre -1 y 8 inclusive 
        tablero_visible: matriz cuyas posiciones son VACIO o BANDERA 
        resfinal : lista cuyos elementos son listas que indican los posibles caminos que pueden 
        realizase desde una posicion (f,c). Estos caminos son posiciones validas y adyacentes en tablero.
        resparcial: lista de posiciones, iniciado desde la posicion (f,c), que son todas validas y 
        adyacentes en el tablero, tal que todos los elementos salvo el ultimo, son posiciones en el tablero
        con valor igual a 0.Mientras que la ultima posicion tiene un valor mayor a 0 en tablero, salvo que esta
        ultima posicion sea un borde del tablero.
        elementos_disponibles: matriz de la misma dimension que tablero y tablero_visible. Donde cada elemento
        de este posee True o False. True indica que la posicion un no ha sido recorrida y esta disponible para 
        hacerlo, mientra que False indica que la posicion ya ha sido recorrida, por lo que no podemos volver 
        a usarla 

    Returns:
        None.
        Modifica directamente resfinal, resparcial y elementos_disponibles. 
    """
    pos_alrededor:list[(int,int)] = [(0,1),(1,0),(1,1),(0,-1),(1,-1),(-1,0),(-1,-1),(-1,1)]
    for a1,a2 in pos_alrededor:
        i:int = f+a1
        j:int =c+a2
        if es_posicion_valida(i,j,tablero,tablero_visible) and elementos_disponibles[i][j]==True:
            resparcial.append((i,j))
            elementos_disponibles[i][j] = False
            if tablero[i][j] == 0:
                recursion(tablero,tablero_visible,i,j,resfinal,resparcial,elementos_disponibles)
            #no esta entrando en el else en el caso de que sean todos ceros y el unico parate que tiene es el borde
            if tablero[i][j] != 0 or es_borde(i,j,tablero):
                resfinal.append(resparcial.copy())
            resparcial.pop()

def caminos_descubiertos(tablero:list[list[int]],tablero_visible:list[list[str]],f:int,c:int)->list[list[(int,int)]]:
    """
    Crea una lista con listas de tuplas (con la funcion de recursion) las cuales representan posiciones
    y cada lista es un camino para descubrir a partir de la celda dada con la fila y la columna

    Argumentos:
        tablero: lista de listas de enteros
        tablero visible: lista de listas de str
        f y c: fila y columna de la celda marcada

    Returns:
        lista de listas de tuplas con las posiciones a descubrir
    """
    res:list[list[(int,int)]] = []
    res_parcial:list[(int,int)] = [(f,c)]
    elementos_disponibles:list[list[bool]] = crear_matriz(len(tablero),len(tablero[0]),True)
    elementos_disponibles[f][c] = False
    recursion(tablero,tablero_visible,f,c,res,res_parcial,elementos_disponibles)
    return res

def mostrar_bombas(estado:EstadoJuego):
    """
    Dado un estado, modifica el tablero_visible. Por cada posicion en tablero que haya un -1, modifica 
    tablero_visible en esa posicion colocando BOMBA. Finalmente, en tablero_visible habra tantas BOMBA como 
    haya -1 en tablero.

    Argumentos:
        estado: diccionario que indica la cantidad de filas, columnas y minas que tiene el tablero de juego, 
    el tablero, el tablero visible y si el juego esta terminado.

    Returns:
        None.
        Modifica el estado, especificamente modifica el tablero_visible que se encuentra en estado.
    """
    for i in range(0,len(estado["tablero"])):
        for j in range(0,len(estado["tablero"][0])):
            if estado["tablero"][i][j] == -1:
                estado["tablero_visible"][i][j] = BOMBA

def mostrar_caminos(estado:EstadoJuego,caminos:list[list[(int,int)]]):
    """
    Modifica el estado de tablero visible con los valores del tablero en las posiciones dadas por la lista de caminos

    Argumentos:
        estado: Diccionario con los estados del juego
        caminos: lista de listas de los caminos encontrados

    Returns:
        None, se modifica el estado de tablero visible
    """
    for fila in caminos:
        for i,j in fila:
            estado["tablero_visible"][i][j] = str(estado["tablero"][i][j])
            
def descubrir_celda(estado: EstadoJuego, fila: int, columna: int) -> None:
    """
    Descubre la celda que se encuentra en la posicion fila columna. Mientras el juego no este terminado, si la celda
    es un -1 en el tablero, se termina el juego y se muestran las bombas, si la celda es un 0, descubre los caminos
    posibles, y si es otro numero entre 1 y 8 solamente lo descubre. Para terminar verifica si hay victoria o no

    Argumentos:
        estado: diccionario con los estados del juego
        fila,columna: entero mayor o igual a 0 que representan la posicion elegida 

    Returns:
        None, modifica el estado tablero visible
    """
    if estado["juego_terminado"]!=True:
        if estado["tablero"][fila][columna] == -1:
            estado["juego_terminado"] = True
            mostrar_bombas(estado)
        else:
            if estado["tablero"][fila][columna] == 0:
                caminos:list[list[(int,int)]] = caminos_descubiertos(estado["tablero"],estado["tablero_visible"],fila,columna)
                mostrar_caminos(estado,caminos)
            else:
                estado["tablero_visible"][fila][columna] = str(estado["tablero"][fila][columna])
            if verificar_victoria(estado):
                estado["juego_terminado"]= True
    return

def verificar_victoria(estado: EstadoJuego) -> bool:
    """
    Segun un estado, utiliza la funcion todas_celdas_seguras_descubiertas sobre estado[tablero] y 
    estado[tablero_visible]

    Argumentos:
        estado: estado: diccionario que indica la cantidad de filas, columnas y minas que tiene el tablero de juego, 
    el tablero, el tablero visible y si el juego esta terminado.

    Returns:
        Devolvera True si
    todas_celdas_seguras_descubiertas(estado['tablero'],estado['tablero_visible']) devuelve True.
        En caso contrario, devuelve False.
    """
    res:bool = False
    if todas_celdas_seguras_descubiertas(estado['tablero'],estado['tablero_visible']) == True:
        res:bool = True
    return res
    
def reiniciar_juego(estado: EstadoJuego) -> None:
    """
    modifica el diccionario de estado con juego no terminado, crea un nuevo tablero con mismas dimensiones, minas en diferentes
    posiciones que el anterior, y vuelve a tablero visible con celdas vacias de nuevo.

    Argumentos:
        estado: Diccionario con los estados del juego

    Returns:
        None, modifica el diccionario con los nuevos valores
    """
    nuevo_estado:dict = crear_juego((estado['filas']),(estado['columnas']),(estado['minas']))
    while nuevo_estado['tablero'] == estado['tablero']:
        nuevo_estado = crear_juego((estado['filas']),(estado['columnas']),(estado['minas']))
    estado['tablero'] = nuevo_estado['tablero']
    estado['tablero_visible'] = nuevo_estado['tablero_visible']
    estado['juego_terminado'] = False
    return


def guardar_estado(estado: EstadoJuego, ruta_directorio: str) -> None:
    """
    Dado un estado, guarda en un archivo llamado "tablero.txt" el tablero de estado[tablero] 
    y en otro archivo llamado "tablero_visible.txt" guardda el tablero_visible de estado[tablero_visible].
    Ambos archivos se guardan en la ruta_directorio dada.

    Argumentos:
        estado: estado: estado: diccionario que indica la cantidad de filas, columnas y minas que tiene el tablero de juego, 
    el tablero, el tablero visible y si el juego esta terminado.
        ruta_directorio: ruta valida de un directorio donde guardaremos los dos archivos.
    
    Returns:
        None. Solamente guarda los archivos creados en ruta_directorio
    """
    tablero = os.path.join(ruta_directorio, "tablero.txt")
    abrir_tablero: TextIO = open(tablero, "w")
    for fila in estado['tablero']:
        for i in range(0,len(fila)):
            if i == 0:
                abrir_tablero.write(str(fila[i]))
            else:
                abrir_tablero.write(",")
                abrir_tablero.write(str(fila[i]))
        abrir_tablero.write("\n")
    abrir_tablero.close()
    tablero_visible = os.path.join(ruta_directorio, "tablero_visible.txt")
    abrir_tablero_visible: TextIO = open(tablero_visible, "w")
    for fila in estado["tablero_visible"]:
        for i in range(0,len(fila)):
            if i == 0:
                if fila[i] == BANDERA:
                    abrir_tablero_visible.write("*")
                elif fila[i] == VACIO:
                    abrir_tablero_visible.write("?")
                else:
                    abrir_tablero_visible.write(str(fila[i]))
            else:
                if fila[i] == BANDERA:
                    abrir_tablero_visible.write(",")
                    abrir_tablero_visible.write("*")
                elif fila[i] == VACIO:
                    abrir_tablero_visible.write(",")
                    abrir_tablero_visible.write("?")
                else:
                    abrir_tablero_visible.write(",")
                    abrir_tablero_visible.write(str(fila[i]))
        abrir_tablero_visible.write("\n")
    abrir_tablero_visible.close()
    return None



#ej 10
def tablero_visible_cambiado(contenido:list[list[str]]) -> None:
    """
    Dado el tablero guardado como archivo, modifica los "?" por VACIO y los "*" por BANDERA

    Argumentos:
        contenido: lista de listas de str

    Returns:
        None, modifica el contenido dado como parametro
    """
    for fila in contenido:
        for i in range (len(fila)):
            if fila[i] == "*":
                fila[i] = BANDERA
            elif fila[i] == "?":
                fila[i] = VACIO 

def es_matriz(lista)-> bool:
    """
    Chequea que las filas tienen la misma dimension para todas las listas dentro de la matriz

    Argumentos:
        lista: no tipado ya que lo usamos para cualquier lista de listas

    Returns:
        True o False segun si el parametro es una matriz o no
    """
    columnas:int= len(lista[0])
    res:bool = True 
    for i in lista:
        if len(i) != columnas:
            res = False
    return res

def son_matriz_y_misma_dimension(t1,t2)->bool:
    """
    Chequea si dos matrices dadas son matrices validas y si tienen las mismas filas y columnas.

    Argumentos:
        t1: matriz, no tiene tipo pues asi es valida para distintos tipos de datos.
        t2: matriz, no tiene tipo pues asi es valida para distintos tipos de datos.

    Returns:
        Devuelve True si t1 y t2 son matrices validas con la misma dimension. 
        De no ser asi, devuelve False.
    """
    return es_matriz(t1) and es_matriz(t2) and len(t1)==len(t2) and len(t1[0])==len(t2[0])

def quitar_salto_a_pal(p:str)-> str:
    """
    Toma una palabra y si ésta termina en un salto de linea, se lo quita. Sino, no modifica la palabra.

    Argumentos:
        p: string.
    
    Return:
        Si p termina en un salto de linea, devuelve p sin el. Si p no termina con dicho salto, 
        devulve a p sin modificar.
    """
    res:str= ""
    if p[len(p)-1] == "\n" :
        for i in range(0,(len(p))-1):
            res += p[i]
    else:
        res = p
    return res 

def tokenizar(lista:list[str],token:str)->list[list[str]]:
    """
    Dada una lista de str y un token, crea una lista de listas de str con los mismos valores pero 
    separados por el token, sin salto de linea y divididos segun filas

    Argumentos:
        lista: lista de str del tablero
        token: str el cual va a dividir los strings

    Returns:
        Lista de listas de str resultado de hacer las separaciones con el token
    """
    res:list[list[str]] = []
    res_aux:list[str] = []
    for linea in lista:
        pal:str = ""
        for char in linea:
            if char!=token:
                pal += char
            elif char==token and len(pal)>0:
                res_aux.append(pal)
                pal=""
        if len(pal)>0 and pal!="\n":
            sin_salto:str = quitar_salto_a_pal(pal)
            res_aux.append(sin_salto)
        if len(res_aux)>0:
            res.append(res_aux.copy())
        res_aux = []
    return res

def tiene_valores_validos(mat:list[list[str]],valores_validos:list[str])->bool:
    """
    Chequea que la matriz dada tenga dentro valores que estan contenidos en la lista de valores validos

    Argumentos:
        mat: Matriz(lista de listas de str) 
        valores_validos: lista de str de valores

    Returns:
        True si todos los elementos pertenecen y False en caso contrario
    """
    res:bool = True
    for fila in mat:
        for i in fila:
            if i not in valores_validos:
            #if not pertenece(valores_validos,i):
                res = False
    return res

def copiar_minas(tablero:list[list[int]]) -> list[list[int]]:
    """
    Crea una matriz de la misma dimension de tablero, con todos sus elementos iguales a 0. 
    Luego coloca en la nueva matriz todos los -1 que haya en tablero, en la misma posicion. 

    Argumentos:
        tablero: matriz cuyos valores se encuentran entre -1 y 8 inclusive.
    
    Returns:
        retorna una nueva matriz de la misma dimension que tablero, con la misma cantidad de -1 que tablero
        y en las mismas posiciones. El resto de las posiciones tendran un valor igual a 0.
    """
    res:list[list[int]] = crear_matriz(len(tablero),len(tablero[0]),0)
    for i in range(0,len(tablero)):
        for j in range(0,len(tablero[0])):
            if tablero[i][j] == -1:
                res[i][j] = -1
    return res

def corresponden_numeros(tablero:list[list[int]],tablero_visible:list[list[str]]) -> bool:
    """
    Chequea que en cada posicion valida (i,j) en tablero_visible en donde haya un numero,
    sea igual al numero en la posicion valida (i,j) en tablero.

    Argumentos: 
        tablero: perteneciente a un diccionario del tipo EstadoJuego, con valores validos.
        tablero_visible: perteneciente a un diccionario del tipo EstadoJuego, con valores validos.

    Returns:
        True en el caso donde cada numero en tablero_visible corresponda con el numero en la misma posicion en tablero.
        False en el caso contrario.
    """
    res:bool = True
    for i in range (0,len(tablero)):
        for j in range (0,len(tablero[0])):
            if tablero_visible[i][j] != "*" and tablero_visible[i][j] != "?":
                if int(tablero_visible[i][j]) != tablero[i][j]:
                    res = False
    return res

def cambiar_tipo_tablero(tablero:list[list[str]]):
    """
    Modifica los valores de str del tablero a los mismos valores pero en enteros

    Argumentos:
        tablero: lista de listas de str

    Returns:
        None, Modifica el tablero dado como parametro
    """
    for i in range(0,len(tablero)):
        for j in range(0,len(tablero[0])):
            tablero[i][j] = int(tablero[i][j])

def pertenece_matriz(tablero:list[list[int]], x:int) -> bool:
    """
    Chequea si x pertenece a la matriz o no, mirando en sus filas

    Argumentos:
        tablero: lista de listas de enteros
        x: valor a chequear si pertenece

    Returns:
        True si x pertenece o False en caso contrario
    """
    res:bool = False
    for fila in tablero:
        if x in fila:
            res = True
    return res    

def tiene_al_menos_un_espacio_no_bomba(tablero:list[list[int]],tablero_visible:list[list[str]]):
    """
    Chequea si en tablero visible hay al menos un "?" en la misma posicion en donde en tablero haya un numero mayor a 0.
    Ultima modificacion del enunciado.

    Argumentos:
        tablero: lista de listas cuyos valores son int
        tablero_visible: lista de listas cuyos valores son string
    
    Returns:
        Devuelve True si hay al menos un "?" en la misma posicion en donde en tablero haya un numero mayor a 0. 
        False en caso contrario.
    """
    res:bool = False
    if pertenece_matriz(tablero_visible,"?"):
        for i in range(0, len(tablero_visible)):
            for j in range(0, len(tablero_visible[0])):
                if tablero_visible[i][j] == "?" and tablero[i][j] > 0:
                    res = True
    return res

def cumple_condiciones(tablero:list[list[str]],tablero_visible:list[list[str]])->bool:
    """
    Chequea si se cumplen una serie de condiciones. Que tablero y tablero_visible sean matrices y tengan
    misma dimension. Chequea si tablero y tablero_visible tienen valores que son validos y de ser asi cambia 
    el tipo de cada  elemento de tablero de string a integer. 
    Una vez chequeado eso se fija si -1 pertenece al tablero y de ser asi crea un nuevo tablero para poder 
    compararlo a tablero.Copia las minas que tiene yluego modificando la matriz con calcular_numeros.
    Si el tablero original y el creado para comparar son iguales, chequea si corresponden los numeros
    entre tablero y tablero visible con la funcion corresponden_numeros.

    Argumentos:
        tablero: lista de listas cuyos valores son string
        tablero_visible: lista de listas cuyos valores son string
    
    Returns:
        Devuelve True si se cumplen todas las condiciones. Si tan solo una no se cumple devuelve False
    """
    res:bool = False
    if son_matriz_y_misma_dimension(tablero,tablero_visible):
        validos_tablero:list[int] = ["-1","0","1","2","3","4","5","6","7","8"]
        validos_tablero_visible:list[str] = ["0","1","2","3","4","5","6","7","8","*","?"]
        if tiene_valores_validos(tablero,validos_tablero) and tiene_valores_validos(tablero_visible,validos_tablero_visible):
            cambiar_tipo_tablero(tablero)
            if pertenece_matriz(tablero,-1):
                tablero_para_comparar:list[list[int]] = copiar_minas(tablero)
                calcular_numeros(tablero_para_comparar)
                if tablero_para_comparar==tablero:
                    if corresponden_numeros(tablero,tablero_visible):
                        if tiene_al_menos_un_espacio_no_bomba(tablero,tablero_visible):
                            res = True
    return res

def cant_apariciones(tablero:list[list[int]],x:int)-> int:
    """
    Cuenta cuantas apariciones tiene un elemento dado en un tablero.

    Argumentos:
        tablero: matriz cuyos elementos son integers
        x: entero 
    Returns:
        devuelve la cantidad de veces que aparece x en tablero.
    """
    cont:int = 0
    for fila in tablero:
        for e in fila:
            if e == x:
                cont += 1
    return cont

def cargar_estado(estado: EstadoJuego, ruta_directorio: str) -> bool:
    """
    Carga desde un directorio pasado como parametros el contenido de los archivos "tablero.txt" y "tablero_visible.txt" 
    creando de esta forma un nuevo estado. Todo esto siempre y cuando existan tales archivos y
    su contenido sea el valido para crear un nuevo estado. A traves del uso de funciones auxiliares se encarga de corroborar
    cumplan todas las condiciones antes de cargar la informacion en el estado
    
    Argumentos: 
        estado: diccionario de tipo EstadoJuego, no nos importa su contenido, solo nos es relevante para almacenar alli el estado,
            para la salida.
        ruta_directorio: ruta donde se buscaran los archivos antes mencionados.
    Returns:
        True si existen los archivos y cumplen las condiciones necesarias para crear el estado, False en el caso contrario.
    """
    estado.clear() #no nos importa que trae estado, borramos su contenido

    res:bool = False
    if not existe_archivo(ruta_directorio,'tablero.txt') or not existe_archivo(ruta_directorio,'tablero_visible.txt'):
        res:bool = False
    else:
        archivo_tablero:TextIO=open(ruta_directorio+'/tablero.txt',"r")
        contenido_tablero:list[str] = archivo_tablero.readlines()
        archivo_tablero.close()

        archivo_tablero_visible:TextIO = open(ruta_directorio+'/tablero_visible.txt',"r")
        contenido_tablero_visible:list[str] = archivo_tablero_visible.readlines()
        archivo_tablero_visible.close()

        tablero_tokenizado:list[list[str]] = tokenizar(contenido_tablero,",")
        tablero_visible_tokenizado:list[list[str]] = tokenizar(contenido_tablero_visible,",")

        if cumple_condiciones(tablero_tokenizado, tablero_visible_tokenizado):
            estado['filas'] = len(tablero_tokenizado)
            estado['columnas'] = len(tablero_tokenizado)
            estado['minas'] = cant_apariciones(tablero_tokenizado,-1)
            estado['juego_terminado'] = False
            estado['tablero'] = tablero_tokenizado

            tablero_visible_cambiado(tablero_visible_tokenizado)
            estado['tablero_visible'] = tablero_visible_tokenizado

            res:bool = True
    return res 
