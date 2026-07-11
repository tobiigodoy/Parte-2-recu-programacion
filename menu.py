from prints import (
    mostrar_menu_principal,
    mostrar_submenu_carga,
    mostrar_lista_alumnos,
    mostrar_mensaje,
    mostrar_alumno_nuevo,
)
from inputs import (
    pedir_nombre_o_apellido,
    pedir_anio_egreso,
    pedir_plan,
    pedir_nota_promedio,
    pedir_texto_busqueda,
    pedir_confirmacion,
    pedir_opcion_menu,
    pedir_opcion_plan,
)
from funciones import (
    generar_legajo_unico,
    filtrar_por_plan,
    filtrar_egresados_antes_de,
    buscar_por_nombre_o_apellido,
    filtrar_salon_de_la_fama,
    calcular_promedio_general,
    ordenar_por_promedio_descendente,
)
from archivos import cargar_alumnos_desde_archivo, guardar_alumnos_en_archivo

ANIO_LIMITE = 2000


def acceso_permitido(hay_datos_cargados):
    """Verifica que ya se hayan cargado alumnos antes de permitir consultas."""
    if hay_datos_cargados == False:
        mostrar_mensaje("Primero debe cargar los alumnos (opción 1).")
        return False
    return True


def opcion_cargar_desde_archivo(lista_alumnos):
    """Carga alumnos desde alumnos.json, combinando o sobrescribiendo según elija el usuario."""
    lista_leida, exito = cargar_alumnos_desde_archivo()
    if exito == False:
        mostrar_mensaje("No se encontró el archivo alumnos.json.")
        return lista_alumnos, len(lista_alumnos) > 0

    if len(lista_alumnos) > 0:
        mantener = pedir_confirmacion(
            "Ya hay alumnos cargados. ¿Desea mantenerlos además de los del archivo?")
        if mantener == True:
            i = 0
            while i < len(lista_leida):
                lista_alumnos.append(lista_leida[i])
                i += 1
            mostrar_mensaje("Datos del archivo agregados a la lista existente.")
            return lista_alumnos, len(lista_alumnos) > 0

    mostrar_mensaje("Lista sobrescrita con los datos del archivo.")
    return lista_leida, len(lista_leida) > 0


def opcion_carga_manual(lista_alumnos):
    nombre = pedir_nombre_o_apellido("nombre")
    apellido = pedir_nombre_o_apellido("apellido")
    egreso = pedir_anio_egreso()
    plan = pedir_plan()
    nota_promedio = pedir_nota_promedio()
    legajo = generar_legajo_unico(lista_alumnos)

    nuevo_alumno = {
        "legajo": legajo,
        "nombre": nombre,
        "apellido": apellido,
        "egreso": egreso,
        "plan": plan,
        "nota_promedio": nota_promedio,
    }

    mostrar_alumno_nuevo(nuevo_alumno)
    confirma = pedir_confirmacion("¿Confirma el alta de este alumno?")
    if confirma == True:
        lista_alumnos.append(nuevo_alumno)
        mostrar_mensaje("Alumno agregado correctamente. Legajo asignado: " + str(legajo))
        return lista_alumnos, True
    else:
        mostrar_mensaje("Operación cancelada. El alumno no fue agregado.")
        return lista_alumnos, len(lista_alumnos) > 0


def menu_cargar_alumnos(lista_alumnos, hay_datos_cargados):
    """Gestiona la carga de alumnos."""
    mostrar_submenu_carga()
    opcion = pedir_opcion_menu()

    if opcion == "1":
        lista_alumnos, hay_datos_cargados = opcion_cargar_desde_archivo(lista_alumnos)
    elif opcion == "2":
        lista_alumnos, hay_datos_cargados = opcion_carga_manual(lista_alumnos)
    else:
        mostrar_mensaje("Opción inválida.")

    return lista_alumnos, hay_datos_cargados


def menu_mostrar_por_plan(lista_alumnos):
    plan = pedir_opcion_plan()
    resultado = filtrar_por_plan(lista_alumnos, plan)
    if len(resultado) == 0:
        mostrar_mensaje("No hay alumnos recibidos del plan " + str(plan) + " todavía.")
    else:
        mostrar_lista_alumnos(resultado)


def menu_egresados_antes_de_2000(lista_alumnos):
    resultado = filtrar_egresados_antes_de(lista_alumnos, ANIO_LIMITE)
    if len(resultado) == 0:
        mostrar_mensaje("No hay egresados anteriores al año 2000.")
        return
    mostrar_lista_alumnos(resultado)
    promedio_general = calcular_promedio_general(resultado)
    mostrar_mensaje("Promedio general de estos egresados: " + str(promedio_general))


def menu_buscar_por_nombre_apellido(lista_alumnos):
    texto_busqueda = pedir_texto_busqueda()
    resultado = buscar_por_nombre_o_apellido(lista_alumnos, texto_busqueda)
    mostrar_lista_alumnos(resultado)
    mostrar_mensaje("Cantidad de alumnos encontrados: " + str(len(resultado)))


def menu_salon_de_la_fama(lista_alumnos):
    resultado = filtrar_salon_de_la_fama(lista_alumnos)
    if len(resultado) == 0:
        mostrar_mensaje("No hay ningún alumno con promedio mayor o igual a 9.")
        return
    resultado_ordenado = ordenar_por_promedio_descendente(resultado)
    mostrar_lista_alumnos(resultado_ordenado)


def iniciar_menu():
    """Ejecuta el menú principal."""
    lista_alumnos = []
    hay_datos_cargados = False

    while True:
        mostrar_menu_principal()
        opcion = pedir_opcion_menu()

        if opcion == "1":
            lista_alumnos, hay_datos_cargados = menu_cargar_alumnos(
                lista_alumnos, hay_datos_cargados)

        elif opcion == "2":
            if acceso_permitido(hay_datos_cargados) == True:
                menu_mostrar_por_plan(lista_alumnos)

        elif opcion == "3":
            if acceso_permitido(hay_datos_cargados) == True:
                menu_egresados_antes_de_2000(lista_alumnos)

        elif opcion == "4":
            if acceso_permitido(hay_datos_cargados) == True:
                menu_buscar_por_nombre_apellido(lista_alumnos)

        elif opcion == "5":
            if acceso_permitido(hay_datos_cargados) == True:
                menu_salon_de_la_fama(lista_alumnos)

        elif opcion == "6":
            if hay_datos_cargados == True:
                guardar_alumnos_en_archivo(lista_alumnos)
                mostrar_mensaje("Datos guardados en alumnos.json. Saliendo del programa...")
            else:
                mostrar_mensaje("No se cargaron datos, no se modifica el archivo. Saliendo del programa...")
            break

        else:
            mostrar_mensaje("Opción inválida, intente nuevamente.")