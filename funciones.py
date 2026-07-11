import random
from algoritmia import (
    es_numero_entero,
    texto_a_entero,
    es_solo_letras,
    es_numero_decimal,
    texto_a_decimal,
    cadena_contiene,
)

PLANES_VALIDOS = [1991, 2003, 2024]
ANIO_MINIMO_EGRESO = 1991
ANIO_MAXIMO_EGRESO = 2026
NOTA_MINIMA = 6
NOTA_MAXIMA = 10
PROMEDIO_SALON_DE_LA_FAMA = 9


def validar_nombre_apellido(cadena):
    """Valida nombre o apellido."""
    if len(cadena) < 3:
        return False
    if es_solo_letras(cadena) == False:
        return False
    return True


def validar_anio_egreso(texto):
    if es_numero_entero(texto) == False:
        return False, 0
    valor = texto_a_entero(texto)
    if valor < ANIO_MINIMO_EGRESO or valor > ANIO_MAXIMO_EGRESO:
        return False, 0
    return True, valor


def validar_plan(texto):
    if es_numero_entero(texto) == False:
        return False, 0
    valor = texto_a_entero(texto)
    es_valido = False
    i = 0
    while i < len(PLANES_VALIDOS):
        if PLANES_VALIDOS[i] == valor:
            es_valido = True
        i += 1
    if es_valido == False:
        return False, 0
    return True, valor


def validar_nota_promedio(texto):
    if es_numero_decimal(texto) == False:
        return False, 0
    valor = texto_a_decimal(texto)
    if valor < NOTA_MINIMA or valor > NOTA_MAXIMA:
        return False, 0
    return True, valor


def legajo_existe(lista_alumnos, legajo):
    i = 0
    while i < len(lista_alumnos):
        if lista_alumnos[i]["legajo"] == legajo:
            return True
        i += 1
    return False


def generar_legajo_unico(lista_alumnos):
    """Genera un legajo único de seis cifras."""
    legajo_generado = random.randint(100000, 999999)
    while legajo_existe(lista_alumnos, legajo_generado) == True:
        legajo_generado = random.randint(100000, 999999)
    return legajo_generado


def filtrar_por_plan(lista_alumnos, plan):
    resultado = []
    i = 0
    while i < len(lista_alumnos):
        if lista_alumnos[i]["plan"] == plan:
            resultado.append(lista_alumnos[i])
        i += 1
    return resultado


def filtrar_egresados_antes_de(lista_alumnos, anio):
    resultado = []
    i = 0
    while i < len(lista_alumnos):
        if lista_alumnos[i]["egreso"] < anio:
            resultado.append(lista_alumnos[i])
        i += 1
    return resultado


def buscar_por_nombre_o_apellido(lista_alumnos, texto_busqueda):
    resultado = []
    i = 0
    while i < len(lista_alumnos):
        alumno = lista_alumnos[i]
        coincide_nombre = cadena_contiene(alumno["nombre"], texto_busqueda)
        coincide_apellido = cadena_contiene(alumno["apellido"], texto_busqueda)
        if coincide_nombre == True or coincide_apellido == True:
            resultado.append(alumno)
        i += 1
    return resultado


def filtrar_salon_de_la_fama(lista_alumnos):
    resultado = []
    i = 0
    while i < len(lista_alumnos):
        if lista_alumnos[i]["nota_promedio"] >= PROMEDIO_SALON_DE_LA_FAMA:
            resultado.append(lista_alumnos[i])
        i += 1
    return resultado


def calcular_promedio_general(lista_alumnos):
    """Calcula el promedio general de los alumnos."""
    if len(lista_alumnos) == 0:
        return 0
    acumulador = 0
    i = 0
    while i < len(lista_alumnos):
        acumulador = acumulador + lista_alumnos[i]["nota_promedio"]
        i += 1
    return acumulador / len(lista_alumnos)


def ordenar_por_promedio_descendente(lista_alumnos):
    """Ordena la lista por promedio de mayor a menor."""
    lista_ordenada = lista_alumnos.copy()
    n = len(lista_ordenada)
    i = 0
    while i < n:
        j = 0
        while j < n - i - 1:
            promedio_actual = lista_ordenada[j]["nota_promedio"]
            promedio_siguiente = lista_ordenada[j + 1]["nota_promedio"]
            if promedio_actual < promedio_siguiente:
                auxiliar = lista_ordenada[j]
                lista_ordenada[j] = lista_ordenada[j + 1]
                lista_ordenada[j + 1] = auxiliar
            j += 1
        i += 1
    return lista_ordenada