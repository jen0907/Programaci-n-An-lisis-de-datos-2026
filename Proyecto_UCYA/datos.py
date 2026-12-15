# PROYECTO DE FUNDAMENTOS DE PYTHON
# El proyecto tiene como objetivo el análisis del Campus Virtual (Moodle)
# de la Universidad de las Ciencias y el Arte.

#A continuación el código para datos.py

import pandas as pd
from pathlib import Path
from io import StringIO

#Realizamos las importaciones necesarias para la carga de datos 

RUTA = Path(__file__).parent / "docentes_ucya_5_docentes_4_semanas.csv"

def cargar_datos(ruta):
    try:
        with open(ruta, encoding="utf-8-sig") as archivo:
            lineas = archivo.readlines()
#Lo que sucedió fue que se debían de realizar corecciones con las líneas ya que habían registros que tenían datos no válidos 
        lineas_corregidas = []

        for linea in lineas:
            if linea.startswith('"') and linea.rstrip().endswith('"') and ',""' in linea:
                linea = linea.rstrip("\r\n")
                linea = linea[1:-1].replace('""', '"') + "\n"

            lineas_corregidas.append(linea)

        contenido = StringIO("".join(lineas_corregidas))
        datos = pd.read_csv(contenido)
        datos["Hora"] = pd.to_datetime(
    datos["Hora"],
    format="%d/%m/%y %H:%M:%S"
)
        return datos
#Se realizó la corección con la fecha ya que la fecha estaba en formato str y no en date time 
    except FileNotFoundError:
        print(f"Error: El archivo {ruta} no existe.")
        return None
    
if __name__ == "__main__":
    datos = cargar_datos(RUTA)
    
    if datos is None:
        print("No se pudieron cargar los datos.")
        exit()
    else:
                
        print(datos.info())
        print(datos.isnull().sum())
        print(datos[datos["Origen"].isnull()])
        print(datos["Nombre completo del usuario"].unique())

#Se finaliza la corección 