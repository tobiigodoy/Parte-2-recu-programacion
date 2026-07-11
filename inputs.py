from funciones import (
    validar_nombre_apellido,
    validar_anio_egreso,
    validar_plan,
    validar_nota_promedio,
    PLANES_VALIDOS,
)
from algoritmia import es_solo_letras, quitar_espacios_extremos


def pedir_nombre_o_apellido(etiqueta):
    """Pide nombre o apellido, quitando espacios de sobra antes de validar."""
    valido = False
    valor = ""
    while valido == False:
        valor = input("Ingrese " + etiqueta + ": ")
        valor = quitar_espacios_extremos(valor)
        if validar_nombre_apellido(valor) == False:
            print("Dato inválido: debe tener mínimo 3 caracteres y solo letras/espacios.")
        else:
            valido = True
    return valor


def pedir_anio_egreso():
    valido = False
    valor = 0
    while valido == False:
        texto = input("Ingrese el año de egreso (1991-2026): ")
        es_valido, valor = validar_anio_egreso(texto)
        if es_valido == False:
            print("Dato inválido: debe ser un año entre 1991 y 2026.")
        else:
            valido = True
    return valor


def pedir_plan():
    valido = False
    valor = 0
    while valido == False:
        texto = input("Ingrese el plan de estudios " + str(PLANES_VALIDOS) + ": ")
        es_valido, valor = validar_plan(texto)
        if es_valido == False:
            print("Dato inválido: el plan debe ser uno de", PLANES_VALIDOS)
        else:
            valido = True
    return valor


def pedir_nota_promedio():
    valido = False
    valor = 0
    while valido == False:
        texto = input("Ingrese la nota promedio (6 a 10): ")
        es_valido, valor = validar_nota_promedio(texto)
        if es_valido == False:
            print("Dato inválido: la nota debe estar entre 6 y 10.")
        else:
            valido = True
    return valor


def pedir_texto_busqueda():
    valido = False
    valor = ""
    while valido == False:
        valor = input("Ingrese nombre o apellido a buscar (mínimo 3 letras): ")
        if len(valor) < 3 or es_solo_letras(valor) == False:
            print("Dato inválido: debe ingresar al menos 3 letras (sin números ni símbolos).")
        else:
            valido = True
    return valor


def pedir_confirmacion(mensaje):
    """Solicita una confirmación (S/N)."""
    while True:
        respuesta = input(mensaje + " (S/N): ")
        if respuesta == "S" or respuesta == "s":
            return True
        if respuesta == "N" or respuesta == "n":
            return False
        print("Respuesta inválida, ingrese S o N.")


def pedir_opcion_menu():
    return input("Seleccione una opción: ")


def pedir_opcion_plan():
    valido = False
    valor = 0
    while valido == False:
        texto = input("Ingrese el plan a consultar " + str(PLANES_VALIDOS) + ": ")
        es_valido, valor = validar_plan(texto)
        if es_valido == False:
            print("Dato inválido: el plan debe ser uno de", PLANES_VALIDOS)
        else:
            valido = True
    return valor