#En análisis.py, daremos con las estadísticas del proyecto por lo que se realiza la importación 

from datos import cargar_datos, RUTA
import pandas as pd

#Realizamos la importación de carga de datos 

def contar_registros(datos):
    return datos["Nombre completo del usuario"].value_counts()

#Se define la primera función la cual es contar_registros, esto da el resultado 

def contar_fechas(datos):
    return datos.groupby("Nombre completo del usuario")["Hora"].apply(
    lambda x: x.dt.date.nunique())

#En contar fechas, aplico el formato lambda 
    
def conteo_recursos(datos):
    return datos.groupby("Nombre completo del usuario")["Componente"].nunique()

#En esta función, se da la función de contar los recursos ingresados al campus 

def conteo_actividades(datos):
    return datos.groupby("Nombre completo del usuario")["Nombre evento"].nunique()

#Obtenemos la cantidad de actividades 

def resumen(datos):
    resultado = {
        "registros": contar_registros(datos),
        "fechas": contar_fechas(datos),
        "recursos": conteo_recursos(datos),
        "actividades": conteo_actividades(datos)
    }

    return resultado

def estadistica_tabla(resultados):
    tabla = pd.DataFrame(resultados)
    tabla.columns = ["Registros Totales","Días Activos","Recursos diferentes","Tipos de Actividades"]
    total_registros = tabla["Registros Totales"].sum()
    promedio_dias = tabla["Días Activos"].mean().__round__(2)
    promedio_recursos = tabla["Recursos diferentes"].mean().__round__(2)
    promedio_actividades = tabla["Tipos de Actividades"].mean().__round__(2)   
    tabla.loc["Promedio / Total"] = [
    total_registros, 
    promedio_dias, 
    promedio_recursos, 
    promedio_actividades]
    
    print(tabla.to_string(formatters={
    "Registros Totales": "{:.0f}".format,
    "Días Activos": "{:.2f}".format,
    "Recursos diferentes": "{:.2f}".format,
    "Tipos de Actividades": "{:.2f}".format
}))

def consulta_docente(resultados, docente):
    registros = resultados["registros"][docente]
    fechas = resultados["fechas"][docente]
    recursos = resultados["recursos"][docente]
    actividades = resultados["actividades"][docente]
    
    print("Docente seleccionado:", docente)
    print("Registros:", registros)
    print("Días activos:", fechas)
    print("Recursos:", recursos)
    print("Actividades:", actividades)
#Creé un diccionario con palabras clave y su respectiva función 


if __name__ == "__main__":
    datos = cargar_datos(RUTA)

    resultados = resumen(datos)

    print(resultados)
    
#Se imprime el resumen con las cuatro funciones 