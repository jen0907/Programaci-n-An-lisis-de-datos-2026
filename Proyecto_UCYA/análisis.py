
from datos import cargar_datos, RUTA
import pandas as pd

# Importamos las librerías necesarias para el análisis de datos.

def contar_registros(datos):
    return datos["Nombre completo del usuario"].value_counts()

# Contamos la cantidad de registros generados por cada docente. 

def contar_fechas(datos):
    return datos.groupby("Nombre completo del usuario")["Hora"].apply(
    lambda x: x.dt.date.nunique())

# Identificamos la cantidad de días diferentes en los que cada docente registró actividad.

    
def conteo_recursos(datos):
    return datos.groupby("Nombre completo del usuario")["Componente"].nunique()

# Identificamos la diversidad de eventos registrados por cada docente.

def conteo_actividades(datos):
    return datos.groupby("Nombre completo del usuario")["Nombre evento"].nunique()

# Identificamos la diversidad de eventos registrados por cada docente.


def resumen(datos):
    resultado = {
        "registros": contar_registros(datos),
        "fechas": contar_fechas(datos),
        "recursos": conteo_recursos(datos),
        "actividades": conteo_actividades(datos)
    }
# Agrupamos los resultados de los indicadores en un diccionario.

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
# Generamos una tabla con las estadísticas generales de los docentes.

def consulta_docente(resultados, docente):
    
    if docente not in resultados["registros"]:
        print("No hay registros del docente correspondiente")
    else:
        registros = resultados["registros"][docente]
        fechas = resultados["fechas"][docente]
        recursos = resultados["recursos"][docente]
        actividades = resultados["actividades"][docente]

        print("Docente seleccionado:", docente)
        print("Registros:", registros)
        print("Días activos:", fechas)
        print("Recursos:", recursos)
        print("Actividades:", actividades)
# Consultamos los indicadores correspondientes a un docente seleccionado.


if __name__ == "__main__":
    datos = cargar_datos(RUTA)
    if datos is None:
        print("No se pudieron cargar los datos.")
        exit()
    else:
        resultados = resumen(datos)
        print(resultados) 