"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE con return. No use print ni input
dentro de ellas, ni lea el CSV aquí.

  GUIADA
  filtrar_periodo(datos, inicio, fin)
      Registros con año entre inicio y fin (incluidos).

  RETOS
  anios_saldo_menor(datos, limite)
      La tabla ya trae la columna "Saldo". Devuelve las filas con Saldo menor que limite,
      solo con las columnas "Año" y "Saldo".

  resumen(datos)
      Devuelve un diccionario con estas claves exactas:
      "anios" (cantidad de registros), "total_nacimientos",
      "total_defunciones", "promedio_nacimientos"

  anio_mayor(datos, columna)
      Devuelve una tupla (año, valor) del registro con el valor más alto en esa columna.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe sus funciones.

Compruebe: python verificar.py analisis
"""

# Escriba TODO su código debajo de esta línea


from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]

def filtrar_periodo(datos, inicio, fin):
    #Devuelve los registros entre dos años, incluidos.
    resultado = datos[
        (datos["Año"] >= inicio) &
        (datos["Año"] <= fin)
    ]

    return resultado


def anios_saldo_menor(datos, limite):
    #Devuelve los años cuyo saldo sea menor al límite.
    resultado = datos[datos["Saldo"] < limite]

    return resultado[["Año", "Saldo"]]


def resumen(datos):
    #Devuelve un resumen general de los datos.
    resultado = {
        "anios": len(datos),
        "total_nacimientos": datos["Nacimientos"].sum(),
        "total_defunciones": datos["Defunciones"].sum(),
        "promedio_nacimientos": datos["Nacimientos"].mean()
    }

    return resultado


def anio_mayor(datos, columna):
    #Devuelve el año y el valor máximo de una columna.
    registro = datos.loc[datos[columna].idxmax()]

    return (registro["Año"], registro[columna])

if __name__ == "__main__":


    print("Registros del periodo:")
    print(filtrar_periodo(datos, 2010, 2020))

    print("\nAños con saldo menor:")
    print(anios_saldo_menor(datos, 1000))

    print("\nResumen general:")
    print(resumen(datos))

    print("\nAño con mayor cantidad de nacimientos:")
    print(anio_mayor(datos, "Nacimientos"))


