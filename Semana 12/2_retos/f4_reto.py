"""FILTRO 4 · RETO — Combine condiciones
Cargue el CSV en datos y cree:

  dos_mil     años del 2000 al 2009
  criticos    menos de 60000 nacimientos Y más de 25000 defunciones
  orillas     años anteriores a 1955 O posteriores a 2020
  intermedios desde el año 2000, con nacimientos entre 70000 y 75000

RESULTADO ESPERADO: criticos tiene 5 filas y orillas tiene 9.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py r4
"""

# Escriba TODO su código debajo de esta línea



filtro = datos["Año"].between(2000, 2009)
dos_mil = datos[filtro]

filtro = (datos["Nacimientos"] < 60000) & (datos["Defunciones"] > 25000)
criticos = datos[filtro]

filtro = (datos["Año"]<1955) | (datos["Defunciones"]>2020)
orillas = datos[filtro]

