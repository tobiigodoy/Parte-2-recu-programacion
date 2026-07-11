DIGITOS = "0123456789"
MINUSCULAS = "abcdefghijklmnopqrstuvwxyzáéíóúñ"
MAYUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZÁÉÍÓÚÑ"
LETRAS_VALIDAS = MINUSCULAS + MAYUSCULAS + " "




def quitar_espacios_extremos(cadena):
    """Elimina los espacios en blanco al principio y al final de una cadena."""
    inicio = 0
    while inicio < len(cadena) and cadena[inicio] == " ":
        inicio += 1

    fin = len(cadena) - 1
    while fin >= inicio and cadena[fin] == " ":
        fin -= 1

    resultado = ""
    i = inicio
    while i <= fin:
        resultado = resultado + cadena[i]
        i += 1
    return resultado


def es_numero_entero(cadena):
    """Valida si la cadena representa un número entero."""
    if len(cadena) == 0:
        return False
    i = 0
    while i < len(cadena):
        caracter = cadena[i]
        es_digito = False
        j = 0
        while j < len(DIGITOS):
            if DIGITOS[j] == caracter:
                es_digito = True
            j += 1
        if es_digito == False:
            return False
        i += 1
    return True


def texto_a_entero(cadena):
    """Convierte una cadena numérica a entero."""
    numero = 0
    i = 0
    while i < len(cadena):
        caracter = cadena[i]
        j = 0
        valor_digito = 0
        while j < len(DIGITOS):
            if DIGITOS[j] == caracter:
                valor_digito = j
            j += 1
        numero = numero * 10 + valor_digito
        i += 1
    return numero



def es_solo_letras(cadena):
    """Valida que la cadena contenga solo letras y espacios."""
    if len(cadena) == 0:
        return False
    i = 0
    while i < len(cadena):
        caracter = cadena[i]
        encontrada = False
        j = 0
        while j < len(LETRAS_VALIDAS):
            if LETRAS_VALIDAS[j] == caracter:
                encontrada = True
            j += 1
        if encontrada == False:
            return False
        i += 1
    return True


def a_mayusculas(cadena):
    """Convierte una cadena a mayúsculas."""
    resultado = ""
    i = 0
    while i < len(cadena):
        caracter = cadena[i]
        posicion = -1
        j = 0
        while j < len(MINUSCULAS):
            if MINUSCULAS[j] == caracter:
                posicion = j
            j += 1
        if posicion != -1:
            resultado = resultado + MAYUSCULAS[posicion]
        else:
            resultado = resultado + caracter
        i += 1
    return resultado


def es_numero_decimal(cadena):
    """Valida si la cadena representa un número decimal."""
    if len(cadena) == 0:
        return False
    cantidad_puntos = 0
    i = 0
    while i < len(cadena):
        caracter = cadena[i]
        if caracter == ".":
            cantidad_puntos += 1
        else:
            es_digito = False
            j = 0
            while j < len(DIGITOS):
                if DIGITOS[j] == caracter:
                    es_digito = True
                j += 1
            if es_digito == False:
                return False
        i += 1
    if cantidad_puntos > 1:
        return False
    return True


def texto_a_decimal(cadena):
    """Convierte una cadena numérica a decimal."""
    parte_entera = ""
    parte_decimal = ""
    encontro_punto = False
    i = 0
    while i < len(cadena):
        caracter = cadena[i]
        if caracter == ".":
            encontro_punto = True
        elif encontro_punto == False:
            parte_entera = parte_entera + caracter
        else:
            parte_decimal = parte_decimal + caracter
        i += 1

    if len(parte_entera) == 0:
        valor_entero = 0
    else:
        valor_entero = texto_a_entero(parte_entera)

    if len(parte_decimal) == 0:
        valor_decimal = 0.0
    else:
        valor_decimal = texto_a_entero(parte_decimal)
        divisor = 1
        i = 0
        while i < len(parte_decimal):
            divisor = divisor * 10
            i += 1
        valor_decimal = valor_decimal / divisor

    return valor_entero + valor_decimal


def cadena_contiene(cadena_completa, subcadena):
    """Busca una subcadena sin distinguir mayúsculas y minúsculas."""
    completa_mayus = a_mayusculas(cadena_completa)
    sub_mayus = a_mayusculas(subcadena)
    largo_completa = len(completa_mayus)
    largo_sub = len(sub_mayus)

    if largo_sub == 0 or largo_sub > largo_completa:
        return False

    i = 0
    while i <= largo_completa - largo_sub:
        coincide = True
        j = 0
        while j < largo_sub:
            if completa_mayus[i + j] != sub_mayus[j]:
                coincide = False
            j += 1
        if coincide == True:
            return True
        i += 1
    return False