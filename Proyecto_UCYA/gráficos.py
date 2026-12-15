#Aquí ingresamos la función para matplolib 

import matplotlib.pyplot as plt

def graficar_registros(resultados):
    registros_totales = resultados["registros"]

    barras = plt.bar(registros_totales.index, registros_totales.values)
    plt.bar_label(barras)
    plt.xlabel("Docentes")
    plt.ylabel("Cantidad de Registros")
    plt.title("Distribución de Registros")
    plt.show()
    
def graficar_fechas(resultados):
    registros_fechas = resultados["fechas"]
    barras = plt.bar(registros_fechas.index, registros_fechas.values)
    plt.bar_label(barras)
    plt.xlabel("Docentes")
    plt.ylabel("Cantidad de días activos")
    plt.title("Días activos por docente")
    plt.show() 
    
def graficar_recursos(resultados):
    registros_recursos = resultados["recursos"]
    barras = plt.bar(registros_recursos.index, registros_recursos.values)
    plt.bar_label(barras)
    plt.xlabel("Docentes")
    plt.ylabel("Cantidad de recursos")
    plt.title("Diversidad de recursos por docente")
    plt.show()

def graficar_actividades(resultados):
    registros_actividades = resultados["actividades"]
    barras = plt.bar(registros_actividades.index, registros_actividades.values)
    plt.bar_label(barras)
    plt.xlabel("Docentes")
    plt.ylabel("Cantidad de actividades")
    plt.title("Diversidad de actividades por docente")
    plt.show()
    
    