"""FILTRO 5 · RETO — Preguntas sobre la población
Cargue el CSV en datos y cree:

  columna "Razon"   nacimientos divididos entre defunciones
  pocos             filas con Razon menor que 2, solo columnas "Año" y "Razon"
  top5              los 5 años con MÁS nacimientos, solo "Año" y "Nacimientos",
                    del mayor al menor
  anio_menor_saldo  el año donde (nacimientos - defunciones) fue más pequeño

Pista para el último: investigue idxmin.
RESULTADO ESPERADO: pocos tiene 4 filas.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r5
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd

from pathlib import Path

def cargadatos(archivo = "nacimientos_defunciones.csv"):
  RUTA = Path(__file__).parent / archivo
  df = pd.read_csv(RUTA)

  return df

datos = cargadatos()

datos["Razon"] = datos["Nacimientos"] / datos["Defunciones"]

filtro = datos["Razon"] < 2 

columnas = ['Año','Razon']

pocos = datos.loc[filtro, columnas]
print("Los nacimientos con menor razón de 2: \n" , pocos)

top5 = datos.sort_values("Nacimientos",ascending=False)

print("Los 5 años con MÁS nacimientos: \n", top5.tail())

datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]

filtro = datos["Saldo"].idxmin()
anio_menor_saldo = datos.loc[filtro]

print(f"El año con donde {anio_menor_saldo["Año"]} fue el mas pequeño con saldo menor de: {anio_menor_saldo["Saldo"]}")






