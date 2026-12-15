# Importamos las funciones necesarias de los módulos del proyecto.

# Verificamos la carga correcta de los datos antes de iniciar el sistema.

# Calculamos los indicadores generales.

# Inicializamos el menú principal del sistema.

# Mostramos las opciones disponibles para el usuario.

# Ejecutamos la función correspondiente según la opción seleccionada.

# Finalizamos el programa cuando el usuario selecciona la opción de salida.

from datos import cargar_datos, RUTA
from análisis import resumen, estadistica_tabla, consulta_docente
from gráficos import (
    graficar_registros,
    graficar_fechas,
    graficar_recursos,
    graficar_actividades
)


    
if __name__ == "__main__":
    datos = cargar_datos(RUTA)

    if datos is None:
        print("No se pudieron cargar los datos.")
        exit()
    else:
        resultados = resumen(datos)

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
            print("6. Consulta individual por docente")
            print("7. Salir")
        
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
                estadistica_tabla(resultados)
                
            
            elif opcion == "6":
                docente = input("Ingrese el nombre del docente: ")
                consulta_docente(resultados, docente)

            elif opcion == "7":
                print("----------FIN DEL PROGRAMA------------")
                
                break

            else:
                print("¡ERROR!\n"
                "Por favor ingrese un valor permitido")


    