def mostrar_menu_principal():
    print("\n========== SISTEMA DE EGRESADOS - UTN FRA ==========")
    print("1) Cargar alumnos")
    print("2) Mostrar egresados por plan")
    print("3) Mostrar egresados anteriores al año 2000")
    print("4) Buscar alumno por nombre o apellido")
    print("5) Salón de la fama")
    print("6) Salir")


def mostrar_submenu_carga():
    print("\n--- Cargar alumnos ---")
    print("1) Cargar desde archivo (alumnos.json)")
    print("2) Carga manual")


def mostrar_alumno(alumno):
    print("Legajo:", alumno["legajo"],
        "| Nombre:", alumno["nombre"],
        "| Apellido:", alumno["apellido"],
        "| Egreso:", alumno["egreso"],
        "| Plan:", alumno["plan"],
        "| Promedio:", alumno["nota_promedio"])


def mostrar_lista_alumnos(lista_alumnos):
    if len(lista_alumnos) == 0:
        print("No hay alumnos para mostrar.")
        return
    i = 0
    while i < len(lista_alumnos):
        mostrar_alumno(lista_alumnos[i])
        i += 1


def mostrar_mensaje(mensaje):
    print(mensaje)


def mostrar_alumno_nuevo(alumno):
    print("\n--- Resumen del nuevo alumno ---")
    mostrar_alumno(alumno)