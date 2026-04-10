#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Nov 22 07:08:38 2024

@author: Estudiante
"""

import random
import matplotlib.pyplot as plt


#ejercicio 1
def crear_mazo():
    mazo = [1,2,3,4,5,6,7,8,9,10,10,10,10]*4
    return mazo

#ejercicio 2
def crear_mazo_partida(n_barajas):
    mazos = crear_mazo()*n_barajas
    random.shuffle(mazos)
    return mazos

#ejericico 3
def tomar_carta(mazo):
    carta = mazo.pop(0)
    return carta
    
#ejercicio 4
def cuantos_as_hay(lista):
    cant_as = 0
    for i in (lista):
        if i == 1:
            cant_as += 1
    return cant_as
        
def contar_puntos(mano):   
    cuantos_as = cuantos_as_hay(mano)
    if cuantos_as == 0:
        puntaje = sum(mano)
    elif cuantos_as == 1:
        puntaje = sum (mano)
        if puntaje + 10 <= 21:
            puntaje += 10
    else:
        puntaje = (sum(mano)) + cuantos_as*10
    return puntaje

#ejercicio 5
def puede_tomar_carta(mano,limite):
    puede_tirar = False
    puntaje = contar_puntos(mano)
    if puntaje < limite:
        puede_tirar = True
    return puede_tirar

#ejercicio 6
def jugar_partida(n_barajas, limite_jugador):
    mazo = crear_mazo_partida(n_barajas)
    jugador = []
    crupier = []
    jugador.append(tomar_carta(mazo))
    crupier.append(tomar_carta(mazo))
    while puede_tomar_carta(jugador,limite_jugador):  
        jugador.append(tomar_carta(mazo))
    while puede_tomar_carta(crupier,17):   
        crupier.append(tomar_carta(mazo))
    puntaje_crupier = contar_puntos(crupier)
    puntaje_jugador = contar_puntos(jugador)
    return (puntaje_jugador, puntaje_crupier)

#ejercicio 7
def casino_ganador(puntaje_final_jugador,puntaje_final_crupier):    
    casino = False
    if puntaje_final_jugador <= 21 and puntaje_final_crupier <= 21:
        if puntaje_final_crupier > puntaje_final_jugador:
            casino = True
    elif puntaje_final_jugador > 21 and puntaje_final_crupier > 21:
        casino = True
    elif puntaje_final_jugador > 21:
        casino = True
    else:
        casino = False
    return casino
        

def empate(puntaje_final_jugador,puntaje_final_crupier):
    empate = False
    if puntaje_final_jugador == puntaje_final_crupier and puntaje_final_jugador <= 21:   
        empate = True
    return empate

#ejercicio 8
def apuesta(n_barajas, limite_jugador, dinero_total, dinero_apostado):
    partida = jugar_partida(n_barajas, limite_jugador)
    ganador = casino_ganador(partida[0],partida[1])
    empata = empate(partida[0],partida[1])
    dinero_post_apuesta = dinero_total - dinero_apostado   
    if empata:   
        dinero_final = dinero_total
    elif ganador:   
        dinero_final = dinero_post_apuesta
    else:
        dinero_final = dinero_post_apuesta + (dinero_apostado*2)
    return dinero_final

#ejercicio 9
def minimo(numero1, numero2):
    minimo = numero1
    if numero1 > numero2:
        minimo = numero2
    return minimo

def ruina_del_jugador(n_barajas, limite_jugador, dinero_total, dinero_apostado):
    valores_dinero = [dinero_total]     
    dinero_final = apuesta(n_barajas, limite_jugador, dinero_total, dinero_apostado)
    while dinero_final > 0:
        dinero_apostado_nuevo = minimo(dinero_final,dinero_apostado)
        dinero_final = apuesta(n_barajas, limite_jugador, dinero_final, dinero_apostado_nuevo)
        valores_dinero.append(dinero_final)
    return valores_dinero

#parte 2
#ejercicio 1
def probabilidad_ganador(n_barajas,n_partidas):
    resultados = []
    for limite in range (1,22):
        i = 1
        cant_jug_ganador = 0
        while i < n_partidas+1:
            puntaje = jugar_partida(n_barajas, limite)
            ganador = casino_ganador(puntaje[0],puntaje[1])
            if ganador == False:
                cant_jug_ganador += 1
            i += 1
        probabilidad = (cant_jug_ganador/n_partidas)*100
        resultados.append(probabilidad)
    return resultados

def grafico_calcular_probabilidad(n_barajas,n_partidas):
    x = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21]
    y = probabilidad_ganador(n_barajas,n_partidas)
    fig,ax = plt.subplots()
    ax.bar(x,y)
    ax.set_xticks(x)
    ax.set_title("Probabilidades")   
    ax.set_xlabel("topes limites")   
    ax.set_ylabel("Porcentaje de probabilidad de ganar del jugador")    
    plt.show()

def calcular_probabilidad_barajas(n_barajas_totales,n_partidas, limite):
    promedios =[]
    for baraja in range (1,n_barajas_totales+1):
        i = 1
        cant_jug_ganador = 0
        while i < n_partidas+1:
            puntaje = jugar_partida(baraja, limite)
            ganador = casino_ganador(puntaje[0],puntaje[1])
            if ganador == False:
                cant_jug_ganador += 1
            i += 1
        probabilidad = (cant_jug_ganador/n_partidas)*100
        promedios.append(probabilidad)
    return promedios
    
#ejercicio 2       
def calcular_apuesta (n_barajas,dinero_total):
    serial = ruina_del_jugador(n_barajas, 21, dinero_total, 15)
    moderado = ruina_del_jugador(n_barajas, 18, dinero_total, 10)
    reservado = ruina_del_jugador(n_barajas, 16, dinero_total, 5)
    return serial,moderado,reservado

def grafico_calcular_apuesta(n_barajas,dinero_total): 
    resultados = calcular_apuesta(n_barajas,dinero_total)
    x1 = range(1, len(resultados[0]) + 1)
    x2 = range(1, len(resultados[1]) + 1)
    x3 = range(1, len(resultados[2]) + 1)

    plt.plot(x1, resultados[0], label='Serial', color='blue',)
    plt.plot(x2, resultados[1], label='Moderado', color='green')
    plt.plot(x3, resultados[2], label='Reservado', color='red')
    plt.title('Gráfico de Calcular Apuesta')
    plt.xlabel('Número de simulaciones')
    plt.ylabel('Valores de apuesta')
    plt.legend(title='Jugadores')
    plt.show()

#ejercicio 3
def jugar_partida_crup(n_barajas, limite_jugador, limite_crupier):   
    mazo = crear_mazo_partida(n_barajas)
    jugador = []
    crupier = []
    jugador.append(tomar_carta(mazo))
    crupier.append(tomar_carta(mazo))
    while puede_tomar_carta(jugador,limite_jugador):  
        jugador.append(tomar_carta(mazo))
    while puede_tomar_carta(crupier,limite_crupier):   
        crupier.append(tomar_carta(mazo))
    puntaje_crupier= contar_puntos(crupier)
    puntaje_jugador = contar_puntos(jugador)
    return (puntaje_jugador, puntaje_crupier)

def calcular_probabilidad_crupier (n_barajas,n_partidas):
    resultados = []
    for limite_jugador in range (15,22):
        for limite_crupier in range (15,22):
            i = 1
            cant_jug_ganador = 0
            while i < n_partidas+1:
                puntaje = jugar_partida_crup(n_barajas, limite_jugador, limite_crupier)
                ganador = casino_ganador(puntaje[0],puntaje[1])
                if ganador == False:
                    cant_jug_ganador += 1
                i += 1
            probabilidad = (cant_jug_ganador/n_partidas)*100
            resultados.append(probabilidad)
    return resultados

def grafico_calcular_probabilidad_jug_crup(n_barajas,n_partidas):
    x = ["15/15","15/16","15/17","15/18","15/19","15/20","15/21",
         "16/15","16/16","16/17","16/18","16/19","16/20","16/21",
         "17/15","17/16","17/17","15/18","15/19","15/20","15/21",
         "18/15","18/16","18/17","18/18","18/19","19/20","19/21",
         "19/15","19/16","19/17","19/18","19/19","19/20","19/21",
         "20/15","20/16","20/17","20/18","20/19","20/20","20/21",
         "21/15","21/16","21/17","21/18","21/19","21/20","21/21"]
    y = calcular_probabilidad_crupier (n_barajas,n_partidas)
    fig,ax = plt.subplots()
    ax.bar(x,y)
    ax.set_title("probabilidades con limites jug y crup")
    ax.set_xlabel("Combinaciones de limites")
    ax.set_ylabel("Probabilidad del jugador de ganar")
    plt.xticks(rotation=70)
    plt.show()
    
#Ejercicio Optativo
def mano_jugadores_vacias(n_jugadores):
    listas = []
    for lista in range(n_jugadores):
        jugador = []
        listas.append(jugador)
    return listas


def tomar_carta_jugs(limite_jugadores, manos):   
    puede_agarrar = []
    for i in range(len(limite_jugadores)):
        limite = limite_jugadores[i]
        mano = manos[i]
        resultado = puede_tomar_carta(mano, limite)
        puede_agarrar.append(resultado)
    return puede_agarrar

def casino_ganador_jugs(puntaje_final_jugadores,puntaje_crup):
    ganadores = []
    for i in range(len(puntaje_final_jugadores)):
        puntajes_jug = puntaje_final_jugadores[i]
        ganador = casino_ganador(puntajes_jug, puntaje_crup)
        ganadores.append(ganador)

    return ganadores

def jugar_partida_jugadores(n_barajas, n_jugadores, limite_jugadores):
    crupier = []
    puntaje_jugadores = []
    mazo = crear_mazo_partida(n_barajas)
    manos_vacias = mano_jugadores_vacias(n_jugadores)
    for mano in manos_vacias:
        mano.append(tomar_carta(mazo))
    crupier.append(tomar_carta(mazo))

    for i in range(n_jugadores):
        while tomar_carta_jugs(limite_jugadores, manos_vacias)[i]:
            manos_vacias[i].append(tomar_carta(mazo))

    while puede_tomar_carta(crupier, 17):
        crupier.append(tomar_carta(mazo))

    for mano in manos_vacias:
        puntaje_x_jugadores = contar_puntos(mano)
        puntaje_jugadores.append(puntaje_x_jugadores)
    puntaje_crupier = contar_puntos(crupier)

    return (puntaje_crupier, puntaje_jugadores)


                
            
            