#A continuación vamos a proceder con la creación del programa con los respectivos gráficos

#Realizo nuevamente la importación necesaria con la única diferencia de que no ingreso aún matplolib

from datos import cargar_datos, RUTA
from análisis import resumen, estadistica_tabla
from gráficos import (
    graficar_registros,
    graficar_fechas,
    graficar_recursos,
    graficar_actividades
)
datos = cargar_datos(RUTA)


if __name__ == "__main__":
    datos = cargar_datos(RUTA)

    resultados = resumen(datos)

    print(resultados)
    
#Por último se llama las funciones

continuar_programa = True

while continuar_programa:


    print("-----------------SISTEMA DE ANÁLISIS------------------")
    print("-----------------CAMPUS VIRTUAL UCYA------------------")
    print("--------------|||||MENÚ PRINCIPAL|||||-----------------")

    print("1. Consultar cantidad de registros por docente")
    print("2. Consultar días activos por docente")
    print("3. Consultar recursos utilizados por docente")
    print("4. Consultar diversidad de actividades por docente")
    print("5. Consultar Estadísticas generales por tabla")
    print("6.Salir")
    
    opcion = input("Ingresa un número de las siguientes opciones: ")
    
    if opcion == "1": 
        graficar_registros(resultados)

    elif opcion == "2":
        graficar_fechas(resultados)

    elif opcion == "3":
        graficar_recursos(resultados)

    elif opcion == "4":
        graficar_actividades(resultados)
    
    elif opcion == "5":
        tabla = estadistica_tabla(resultados)
        print(tabla)

    elif opcion == "6":
        print("----------FIN DEL PROGRAMA------------")
    
        break

    else:
        print("¡ERROR!\n"
            "Por favor ingrese un valor permitido")


    