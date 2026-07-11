import json
import os

NOMBRE_ARCHIVO_JSON = os.path.join(
    os.path.dirname(__file__),
    "alumnos.json"
)


def cargar_alumnos_desde_archivo():
    if os.path.exists(NOMBRE_ARCHIVO_JSON) == False:
        return [], False

    archivo = open(NOMBRE_ARCHIVO_JSON, "r", encoding="utf-8")
    lista_alumnos = json.load(archivo)
    archivo.close()

    return lista_alumnos, True


def guardar_alumnos_en_archivo(lista_alumnos):
    """Guarda la lista de alumnos en el archivo JSON. Devuelve True si pudo guardar."""
    archivo = open(NOMBRE_ARCHIVO_JSON, "w", encoding="utf-8")
    json.dump(lista_alumnos, archivo, indent=4, ensure_ascii=False)
    archivo.close()
    return True