"""FILTRO 2 · RETO — Las defunciones
Cargue el CSV en datos y cree:

  tabla_defunciones      tabla con las columnas "Año" y "Defunciones"
  total_defunciones      suma de todas las defunciones
  promedio_defunciones   promedio
  max_defunciones        valor más alto
  min_defunciones        valor más bajo

Muestre los resultados con un mensaje claro para cada uno.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r2
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd

from pathlib import Path

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

datos = pd.read_csv(RUTA)

filtro = ["Año", "Defunciones"]

tabla_defunciones = datos[filtro]
total_defunciones = datos["Defunciones"].sum()
max_defunciones = datos["Defunciones"].max()
min_defunciones = datos["Defunciones"].min()

print("Columnas :\n", datos[filtro])
print("Total de defunciones: ", total_defunciones)
print("Promedio maximo de defunciones: ", max_defunciones)
print("Promedio minimo de defunciones: ", min_defunciones)