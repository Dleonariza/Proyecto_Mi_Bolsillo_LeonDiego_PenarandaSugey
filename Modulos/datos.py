import json

ruta = "/Data/datos.json"

def cargar_datos():
    try:
        with open(ruta, "r") as archivo:
            datos = json.load(archivo)
            return datos
    except FileNotFoundError:
        print("El archivo no se encontró.")
        return {}
    
def guardar_datos(datos:dict):
    try:
        with open(ruta, "w") as archivo:
            json.dump(datos, archivo)
    except Exception as e:
        print(f"Ocurrió un error al guardar los datos: {e}")