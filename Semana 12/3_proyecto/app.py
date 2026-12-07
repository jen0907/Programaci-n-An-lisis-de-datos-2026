"""PROYECTO · PARTE 3 (GUIADA) — app.py: menú y gráfico
Aquí se unen sus módulos: importe lo necesario de datos y de analisis.

  graficar(datos, archivo)
      Con datos.plot dibuje "Nacimientos" y "Defunciones" según "Año", con título.
      Etiquete el eje Y, guarde la imagen en "archivo" (plt.savefig)
      y devuelva el resultado de datos.plot.
      Necesita:  import matplotlib.pyplot as plt

  main()
      Cargue los datos (si es None, termine) y agregue el saldo. Repita este menú:
        1. Resumen general
        2. Ver un periodo           (pide año inicial y final)
        3. Años con saldo menor que un límite
        4. Año récord de nacimientos y de defunciones
        5. Gráfico                  (graficar y luego plt.show())
        0. Salir
      Si escriben letras donde va un número, el programa no debe caerse (try/except ValueError).
      Si la opción no existe, avise.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Llame a main() dentro de  if __name__ == "__main__":

Ejecute: python 3_proyecto/app.py
Compruebe: python verificar.py app
"""

# Escriba TODO su código debajo de esta línea


from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from datos import cargar_datos, agregar_saldo
from analisis import (
    filtrar_periodo,
    anios_saldo_menor,
    resumen,
    anio_mayor
)

RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

def graficar(datos, archivo):
    #Genera un gráfico de nacimientos y defunciones.

    resultado = datos.plot(
        x="Año",
        y=["Nacimientos", "Defunciones"],
        title="Nacimientos y defunciones por año"
    )

    resultado.set_ylabel("Cantidad de personas")

    plt.savefig(archivo)

    return resultado


def main():
    #Ejecuta el menú principal del proyecto.

    datos = cargar_datos(RUTA)

    if datos is None:
        return

    datos = agregar_saldo(datos)
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Resumen general")
        print("2. Ver un periodo")
        print("3. Años con saldo menor que un límite")
        print("4. Año récord de nacimientos y de defunciones")
        print("5. Gráfico")
        print("0. Salir")

        try:
            opcion = int(input("Seleccione una opción: "))

            if opcion == 1:
                print("\nResumen general:")
                print(resumen(datos))

            elif opcion == 2:
                inicio = int(input("Ingrese el año inicial: "))
                fin = int(input("Ingrese el año final: "))

                print(filtrar_periodo(datos, inicio, fin))

            elif opcion == 3:
                limite = int(input("Ingrese el límite de saldo: "))

                print(anios_saldo_menor(datos, limite))

            elif opcion == 4:
                print(
                    "Año con más nacimientos:",
                    anio_mayor(datos, "Nacimientos")
                )

                print(
                    "Año con más defunciones:",
                    anio_mayor(datos, "Defunciones")
                )

            elif opcion == 5:
                graficar(datos, "grafico.png")
                plt.show()

            elif opcion == 0:
                print("Saliendo del programa...")
                break

            else:
                print("Opción no válida. Intente nuevamente.")

        except ValueError:
            print("Error: debe ingresar un número válido.")


if __name__ == "__main__":
    main()
