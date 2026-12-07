"""PROYECTO · PARTE 1 (GUIADA) — datos.py: cargar y preparar
Este módulo SOLO lee y prepara datos. No usa menú ni input.

  cargar_datos(ruta)
      Con try/except: devuelve el DataFrame del archivo.
      Si el archivo no existe (FileNotFoundError), muestra un mensaje y devuelve None.

  agregar_saldo(datos)
      Devuelve una COPIA de datos con la columna "Saldo" (nacimientos - defunciones).
      La tabla original no debe cambiar.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe ambas funciones.

Compruebe: python verificar.py datos
"""

# Escriba TODO su código debajo de esta línea


from pathlib import Path
import pandas as pd

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"


def cargar_datos(ruta):
    """Carga los datos del archivo CSV."""
    try:
        datos = pd.read_csv(ruta)
        return datos

    except FileNotFoundError:
        print("No se encontró el archivo CSV.")
        return None


def agregar_saldo(datos):
    """Devuelve una copia con la columna Saldo."""
    resultado = datos.copy()

    resultado["Saldo"] = (
        resultado["Nacimientos"] - resultado["Defunciones"]
    )

    return resultado


if __name__ == "__main__":

    datos = cargar_datos(RUTA)

    if datos is not None:
        preparados = agregar_saldo(datos)

        print(preparados.head())
