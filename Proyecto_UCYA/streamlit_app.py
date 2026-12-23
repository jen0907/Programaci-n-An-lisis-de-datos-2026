
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import csv

# ==========================================
# CONFIGURACION DE LA APLICACION
# ==========================================

st.set_page_config(
    page_title="UCYA Campus Virtual",
    page_icon="🎓",
    layout="wide"
)

# ==========================================
# TITULO
# ==========================================

st.title("🎓 UCYA | Campus Virtual")

st.markdown(
    "### Panel de análisis de actividad académica en Moodle"
)

st.markdown("""
Análisis de los registros de actividad del Campus Virtual
de la Universidad de las Ciencias y el Arte.
""")

st.divider()

# ==========================================
# CARGA DE DATOS
# ==========================================

@st.cache_data
def cargar_datos(archivo):

    df = pd.read_csv(
        archivo,
        encoding="utf-8-sig",
        sep=",",
        engine="python",
        on_bad_lines="warn"
    )

    columnas = df.columns.tolist()

    # Recuperar filas que fueron leídas como una sola columna
    for indice in df.index:

        fila = df.loc[indice]

        otras_columnas_vacias = fila.iloc[1:].isna().all()

        if (
            otras_columnas_vacias
            and isinstance(fila.iloc[0], str)
            and "," in fila.iloc[0]
        ):

            campos = next(
                csv.reader(
                    [fila.iloc[0]],
                    skipinitialspace=True
                )
            )

            if len(campos) == len(columnas):
                df.loc[indice, columnas] = campos

    return df


# ==========================================
# EJECUTAR CARGA DE DATOS
# ==========================================

ruta_csv = Path(__file__).parent / (
    "docentes_ucya_5_docentes_4_semanas.csv"
)

archivo_subido = st.sidebar.file_uploader(
    "Cargar archivo CSV",
    type=["csv"]
)

try:
    if archivo_subido is not None:
        df = cargar_datos(archivo_subido)

    elif ruta_csv.exists():
        df = cargar_datos(ruta_csv)

    else:
        st.warning("No se encontró el archivo CSV.")
        st.stop()

except Exception as error:
    st.error(f"Error al cargar los datos: {error}")
    st.stop()

# ==========================================
# PREPARACION DE DATOS
# ==========================================
# Anonimizar docentes en la interfaz
df.columns = df.columns.str.strip()

columnas_requeridas = [
    "Hora",
    "Nombre completo del usuario",
    "Contexto del evento",
    "Componente",
    "Nombre evento",
    "Origen"
]

faltantes = [
    columna for columna in columnas_requeridas
    if columna not in df.columns
]

if faltantes:
    st.error(f"Faltan columnas en el CSV: {faltantes}")
    st.write("Columnas disponibles:", df.columns.tolist())
    st.stop()

# Diagnóstico de fechas

# ==========================================
# PREPARACIÓN DE FECHAS
# ==========================================

df["Hora"] = pd.to_datetime(
    df["Hora"],
    errors="coerce",
    dayfirst=True,
    format="mixed"
)



# Anonimización de docentes

usuarios = sorted(
    df["Nombre completo del usuario"].dropna().unique()
)

mapa_docentes = {
    usuario: f"Docente {i:02d}"
    for i, usuario in enumerate(usuarios, start=1)
}

df["Docente"] = df[
    "Nombre completo del usuario"
].map(mapa_docentes)

docentes = ["Todos"] + sorted(
    df["Docente"].dropna().astype(str).unique()
)

# ==========================================
# FILTROS
# ==========================================

st.sidebar.header("Filtros")
docente_seleccionado = st.sidebar.selectbox(
    "Seleccionar docente",
    docentes
)

fecha_min = df["Hora"].min().date()
fecha_max = df["Hora"].max().date()

rango_fechas = st.sidebar.date_input(
    "Periodo de análisis",
    value=(fecha_min, fecha_max),
    min_value=fecha_min,
    max_value=fecha_max
)

if isinstance(rango_fechas, (tuple, list)) and len(rango_fechas) == 2:
    inicio, fin = rango_fechas

    df = df[
        (df["Hora"].dt.date >= inicio) &
        (df["Hora"].dt.date <= fin)
    ]

if docente_seleccionado != "Todos":
    df = df[
        df["Docente"] == docente_seleccionado
    ]

# ==========================================
# INDICADORES
# ==========================================

total_registros = len(df)

total_docentes = df["Docente"].nunique()

dias_activos = df.groupby(
    "Docente"
)["Hora"].apply(
    lambda fechas: fechas.dt.date.nunique()
)

promedio_dias = (
    dias_activos.mean() if not dias_activos.empty else 0
)

recursos = df["Contexto del evento"].nunique()

actividades = df["Nombre evento"].nunique()

# ==========================================
# PANEL DE INDICADORES
# ==========================================

st.subheader("📌 Indicadores generales")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="📊 Total de registros",
        value=f"{total_registros:,}"
    )

with col2:
    st.metric(
        label="👨‍🏫 Docentes analizados",
        value=total_docentes
    )

with col3:
    st.metric(
        label="📅 Promedio de días activos",
        value=f"{promedio_dias:.1f}"
    )

with col4:
    st.metric(
        label="📝 Eventos diferentes",
        value=actividades
    )

st.divider()

# ==========================================
# GRAFICO DE PARTICIPACION
# ==========================================

st.header("📊 Participación por docente")

registros_docente = df.groupby(
    "Docente"
).size().sort_values(ascending=False)

if not registros_docente.empty:

    fig, ax = plt.subplots(figsize=(11, 5))

    barras = registros_docente.plot(
        kind="bar",
        ax=ax,
        width=0.65
    )

    # Título y etiquetas
    ax.set_title(
        "Cantidad de registros por docente",
        fontsize=14,
        fontweight="bold",
        pad=15
    )

    ax.set_xlabel("Docentes", fontsize=11)
    ax.set_ylabel("Cantidad de registros", fontsize=11)

    ax.tick_params(axis="x", rotation=0)

    # Mostrar valores encima de cada barra
    for barra in barras.patches:

        altura = barra.get_height()

        ax.annotate(
            f"{int(altura):,}",
            (barra.get_x() + barra.get_width() / 2, altura),
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold"
        )

    # Diseño
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.3
    )

    ax.set_axisbelow(True)

    fig.tight_layout()

    st.pyplot(fig, width="stretch")

    plt.close(fig)



# ==========================================
# CONSULTA DE ACTIVIDAD
# ==========================================

st.header("🔎 Consulta de actividad")

consulta = st.text_input(
    "Buscar componente, contexto o evento"
)

if consulta:

    resultados = df[
        df["Componente"].astype(str).str.contains(
            consulta, case=False, na=False
        )
        |
        df["Contexto del evento"].astype(str).str.contains(
            consulta, case=False, na=False
        )
        |
        df["Nombre evento"].astype(str).str.contains(
            consulta, case=False, na=False
        )
    ]

    st.write(
        f"Resultados encontrados: {len(resultados)}"
    )
    st.caption(
        "Detalle de los registros que coinciden con la búsqueda."
    )
    
    st.divider()
    
    st.dataframe(
        resultados[
            [
                "Hora",
                "Docente",
                "Componente",
                "Contexto del evento",
                "Nombre evento"
            ]
        ],
        width="stretch",
        hide_index=True
    )

# ==========================================
# CONCLUSIONES
# ==========================================

st.divider()

st.header("💡 Conclusiones")

if not registros_docente.empty:

    docente_mayor = registros_docente.idxmax()

    st.write(
        f"El docente con mayor cantidad de registros "
        f"es {docente_mayor}, con "
        f"{registros_docente.max():,} registros."
    )

    st.write(
        f"Se analizaron {total_registros:,} registros "
        f"correspondientes a {total_docentes} docentes."
    )

    st.write(
        f"El promedio de días activos fue de "
        f"{promedio_dias:.1f} por docente."
    )

    st.info(
        "Los registros permiten explorar el uso del "
        "Campus Virtual. La cantidad de interacciones "
        "no representa por sí sola la calidad educativa."
    )

st.caption(
    "Proyecto de análisis de datos | UCYA | Python y Streamlit"
)
