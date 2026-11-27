import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Configuración general de la página
st.set_page_config(
    page_title="Esperanza de Vida Global (OMS) - Dashboard",
    layout="wide"
)

sns.set_theme(style="whitegrid")
PALETA_STATUS = {"Desarrollado": "#1f77b4", "En desarrollo": "#ff7f0e"}

# 1. TÍTULO DESCRIPTIVO DEL ANÁLISIS Y DEL DATASET (TAREA 3)
st.title("Análisis Exploratorio de la Esperanza de Vida Global (2000 - 2015)")
st.markdown(
    "Dashboard interactivo basado en el dataset **Life Expectancy Data (OMS)**, "
    "con indicadores sanitarios, educativos y económicos de 193 países."
)

# Carga, limpieza básica y traducción de categorías
@st.cache_data
def cargar_datos():
    df = pd.read_csv("Life Expectancy Data.csv")
    df.columns = df.columns.str.strip()
    df["Status"] = df["Status"].replace({
        "Developed": "Desarrollado",
        "Developing": "En desarrollo"
    })
    return df

df = cargar_datos()

# 2. SIDEBAR CON FILTROS INTERACTIVOS (1 CATEGÓRICA + 1 NUMÉRICA)
with st.sidebar:
    st.header("Filtros de exploración")

    # Variable categórica: Status
    opciones_status = sorted(df["Status"].dropna().unique())
    status_sel = st.multiselect(
        "Nivel de desarrollo del país:",
        options=opciones_status,
        default=opciones_status
    )

    # Variable numérica: Year
    anio_min = int(df["Year"].min())
    anio_max = int(df["Year"].max())
    rango_anios = st.slider(
        "Rango de años:",
        min_value=anio_min,
        max_value=anio_max,
        value=(anio_min, anio_max)
    )

# Filtrado dinámico
df_filtrado = df[
    (df["Status"].isin(status_sel)) &
    (df["Year"].between(rango_anios[0], rango_anios[1]))
]

if df_filtrado.empty:
    st.warning("No hay registros para los filtros seleccionados. Elige al menos una categoría en la barra lateral.")
    st.stop()

st.divider()

# 3. SECCIÓN 'EXPLORACIÓN DE DATOS'
st.header("Exploración de datos")

col1, col2, col3 = st.columns(3)
col1.metric("Conteo de registros", f"{len(df_filtrado):,}")
col2.metric("Media (Esperanza de vida)", f"{df_filtrado['Life expectancy'].mean():.2f} años")
col3.metric("Desviación estándar", f"{df_filtrado['Life expectancy'].std():.2f} años")

st.dataframe(
    df_filtrado,
    use_container_width=True,
    height=300,
    column_config={
        "Country": "País",
        "Year": st.column_config.NumberColumn("Año", format="%d"),
        "Status": "Nivel de desarrollo",
        "Life expectancy": st.column_config.NumberColumn("Esperanza de vida (años)", format="%.1f"),
        "Adult Mortality": "Mortalidad adulta (por 1.000)",
        "infant deaths": "Muertes infantiles",
        "Alcohol": "Consumo de alcohol (L)",
        "percentage expenditure": "Gasto en salud (% PIB)",
        "Hepatitis B": "Cobertura Hepatitis B (%)",
        "Measles": "Casos de sarampión",
        "BMI": "IMC promedio",
        "under-five deaths": "Muertes menores de 5 años",
        "Polio": "Cobertura Polio (%)",
        "Total expenditure": "Gasto total en salud (%)",
        "Diphtheria": "Cobertura Difteria (%)",
        "HIV/AIDS": "Muertes por VIH/SIDA",
        "GDP": st.column_config.NumberColumn("PIB per cápita (USD)", format="$%.2f"),
        "Population": st.column_config.NumberColumn("Población", format="%d"),
        "thinness  1-19 years": "Delgadez 10-19 años (%)",
        "thinness 5-9 years": "Delgadez 5-9 años (%)",
        "Income composition of resources": "Índice de desarrollo de ingresos",
        "Schooling": st.column_config.NumberColumn("Escolaridad (años)", format="%.1f")
    }
)

st.divider()

# 4. SECCIÓN 'VISUALIZACIONES' (3 GRÁFICOS DE TAREA 3 PARTE 3)
st.header("Visualizaciones")

col_g1, col_g2 = st.columns(2)

# Gráfico 1: Scatter plot Escolaridad vs Esperanza de vida
with col_g1:
    st.subheader("Escolaridad vs. Esperanza de vida")
    fig1, ax1 = plt.subplots(figsize=(7, 5))
    datos_g1 = df_filtrado.dropna(subset=["Schooling", "Life expectancy"])
    sns.scatterplot(
        data=datos_g1,
        x="Schooling",
        y="Life expectancy",
        hue="Status",
        palette=PALETA_STATUS,
        alpha=0.55,
        ax=ax1
    )
    if len(datos_g1) > 1:
        sns.regplot(
            data=datos_g1,
            x="Schooling",
            y="Life expectancy",
            scatter=False,
            color="#2c3e50",
            line_kws={"linewidth": 2},
            ax=ax1
        )
    ax1.set_title("Relación entre años de estudio y esperanza de vida")
    ax1.set_xlabel("Años promedio de escolaridad")
    ax1.set_ylabel("Esperanza de vida (años)")
    ax1.legend(title="Nivel de desarrollo")
    st.pyplot(fig1)
    plt.close(fig1)

# Gráfico 2: Boxplot por nivel de desarrollo
with col_g2:
    st.subheader("Distribución por nivel de desarrollo")
    fig2, ax2 = plt.subplots(figsize=(7, 5))
    datos_g2 = df_filtrado.dropna(subset=["Life expectancy", "Status"])
    sns.boxplot(
        data=datos_g2,
        x="Status",
        y="Life expectancy",
        hue="Status",
        palette=PALETA_STATUS,
        legend=False,
        ax=ax2
    )
    ax2.set_title("Comparación de esperanza de vida por categoría")
    ax2.set_xlabel("Nivel de desarrollo")
    ax2.set_ylabel("Esperanza de vida (años)")
    st.pyplot(fig2)
    plt.close(fig2)

# Gráfico 3: Evolución temporal (2000 - 2015)
st.subheader("Evolución temporal de la esperanza de vida")
fig3, ax3 = plt.subplots(figsize=(12, 4.5))
datos_g3 = df_filtrado.dropna(subset=["Year", "Life expectancy", "Status"])
sns.lineplot(
    data=datos_g3,
    x="Year",
    y="Life expectancy",
    hue="Status",
    palette=PALETA_STATUS,
    marker="o",
    linewidth=2.5,
    ax=ax3
)
ax3.set_title("Promedio anual de esperanza de vida según el periodo seleccionado")
ax3.set_xlabel("Año")
ax3.set_ylabel("Esperanza de vida promedio (años)")
ax3.legend(title="Nivel de desarrollo")
st.pyplot(fig3)
plt.close(fig3)

st.divider()

# 5. SECCIÓN 'VALIDACIÓN ESTADÍSTICA' (T-TEST DE TAREA 3 PARTE 1)
st.header("Validación estadística")

datos_rango = df[df["Year"].between(rango_anios[0], rango_anios[1])].dropna(subset=["Life expectancy", "Status"])
desarrollados = datos_rango[datos_rango["Status"] == "Desarrollado"]["Life expectancy"]
en_desarrollo = datos_rango[datos_rango["Status"] == "En desarrollo"]["Life expectancy"]

if len(desarrollados) > 1 and len(en_desarrollo) > 1:
    t_stat, p_val = stats.ttest_ind(desarrollados, en_desarrollo, equal_var=False)
    diferencia = desarrollados.mean() - en_desarrollo.mean()
    p_texto = "< 0.0001" if p_val < 0.0001 else f"{p_val:.4f}"

    c1, c2, c3 = st.columns(3)
    c1.metric("Promedio Países Desarrollados", f"{desarrollados.mean():.2f} años")
    c2.metric("Promedio Países en Desarrollo", f"{en_desarrollo.mean():.2f} años")
    c3.metric("Diferencia entre grupos", f"{diferencia:.2f} años")

    st.write(f"**Resultado de la prueba comparativa (t-test):** Estadístico t = {t_stat:.2f} | Valor p {p_texto}")
    st.info(
        f"En el periodo seleccionado ({rango_anios[0]} - {rango_anios[1]}), una mayor esperanza de vida "
        f"**está fuertemente asociada** con el nivel de desarrollo del país: en promedio, las naciones desarrolladas "
        f"registran **{diferencia:.1f} años más** que los países en desarrollo. "
        "La comparación muestra con muy alta confianza que esta diferencia es un patrón consistente en los datos "
        "y no el resultado de una variación casual."
    )
else:
    st.warning("Se requieren registros de ambos grupos en el rango seleccionado para calcular la comparación.")

st.divider()

# ==============================================================================
# 6. SECCIÓN 'HALLAZGOS' (COMPONENTE 2: NARRATIVA PARA AUDIENCIA NO TÉCNICA)
# ==============================================================================
st.header("Hallazgos y recomendaciones")

st.markdown("""
### ¿Qué analicé?
Los registros públicos de la Organización Mundial de la Salud (OMS) correspondientes al periodo **2000 a 2015**, 
los cuales reúnen información anual de **193 países** sobre salud pública, educación, vacunación y condiciones económicas. 
El propósito del estudio fue comprender qué condiciones sociales y sanitarias están asociadas con una vida más larga y cómo 
ha evolucionado el bienestar de la población mundial durante esos dieciséis años.

### ¿Qué encontré?
* **Una brecha persistente de más de una década:** En promedio, las personas que viven en países desarrollados alcanzan los 
  **79 años de vida**, mientras que en los países en desarrollo el promedio se ubica alrededor de los **67 años** (una diferencia de 12 años).
* **La educación va de la mano con una vida más larga:** Los países donde la población permanece más años en el sistema educativo 
  tienden a registrar una esperanza de vida considerablemente mayor. Cuando un país supera los 12 años promedio de estudio, 
  su esperanza de vida suele mantenerse por encima de los 75 años.
* **Avance sostenido, pero sin cerrar la distancia:** Entre 2000 y 2015 ambos grupos de países lograron ganar entre 4 y 5 años 
  adicionales de esperanza de vida gracias a mejores coberturas de vacunación y menor mortalidad infantil; sin embargo, la brecha 
  entre países desarrollados y en desarrollo se mantuvo prácticamente igual.

### ¿Qué significa?
Para un directivo o responsable de políticas públicas, estos resultados muestran que mejorar la longevidad de una población no 
depende únicamente de construir hospitales o atender enfermedades graves. La esperanza de vida refleja el bienestar integral del 
entorno: el acceso continuo a la educación, la prevención temprana mediante vacunación y la estabilidad económica están 
estrechamente vinculados con la capacidad de las personas para vivir más y en mejores condiciones.

### ¿Qué se recomendaría?
1. **Integrar la educación como prioridad en las estrategias de salud:** Invertir en permanencia escolar básica y media se asocia 
   con mejores hábitos de cuidado familiar, mayor prevención y un aumento sostenido en los años de vida de la población.
2. **Concentrar recursos en prevención primaria e inmunización:** En los países en desarrollo, asegurar esquemas completos de 
   vacunación infantil y reducir la mortalidad adulta prevenible ofrece el mayor impacto social por cada dólar invertido.
3. **Focalizar intervenciones en las regiones más rezagadas:** Dado que dentro de los países en desarrollo existen diferencias 
   muy marcadas entre regiones, los presupuestos deben priorizar las zonas con menor acceso a educación y servicios básicos, en 
   lugar de guiarse solo por promedios nacionales.
""")

# Dos visualizaciones en lenguaje no técnico (requisito Componente 2)
col_h1, col_h2 = st.columns(2)

with col_h1:
    fig_h1, ax_h1 = plt.subplots(figsize=(7, 4.5))
    promedios_grupo = df.groupby("Status", as_index=False)["Life expectancy"].mean()
    promedios_grupo["Grupo"] = promedios_grupo["Status"].replace({
        "Desarrollado": "Países Desarrollados",
        "En desarrollo": "Países en Desarrollo"
    })
    barras1 = sns.barplot(
        data=promedios_grupo,
        x="Grupo",
        y="Life expectancy",
        hue="Grupo",
        palette={"Países Desarrollados": "#1f77b4", "Países en Desarrollo": "#ff7f0e"},
        legend=False,
        ax=ax_h1
    )
    for p in barras1.patches:
        ax_h1.annotate(
            f"{p.get_height():.1f} años",
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha="center", va="bottom", fontweight="bold", fontsize=11
        )
    ax_h1.set_ylim(0, 92)
    ax_h1.set_title("Promedio de años de vida según nivel de desarrollo (2000-2015)")
    ax_h1.set_xlabel("")
    ax_h1.set_ylabel("Años de vida esperados")
    st.pyplot(fig_h1)
    plt.close(fig_h1)

with col_h2:
    fig_h2, ax_h2 = plt.subplots(figsize=(7, 4.5))
    df_educ = df.dropna(subset=["Schooling", "Life expectancy"]).copy()
    df_educ["Nivel educativo"] = pd.cut(
        df_educ["Schooling"],
        bins=[0, 8, 12, 25],
        labels=["Menos de 8 años", "Entre 8 y 12 años", "Más de 12 años"]
    )
    resumen_educ = df_educ.groupby("Nivel educativo", observed=False, as_index=False)["Life expectancy"].mean()
    barras2 = sns.barplot(
        data=resumen_educ,
        x="Nivel educativo",
        y="Life expectancy",
        hue="Nivel educativo",
        palette="Blues",
        legend=False,
        ax=ax_h2
    )
    for p in barras2.patches:
        ax_h2.annotate(
            f"{p.get_height():.1f} años",
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha="center", va="bottom", fontweight="bold", fontsize=11
        )
    ax_h2.set_ylim(0, 92)
    ax_h2.set_title("A más años de estudio, mayor esperanza de vida")
    ax_h2.set_xlabel("Promedio de años de escolaridad del país")
    ax_h2.set_ylabel("Años de vida esperados")
    st.pyplot(fig_h2)
    plt.close(fig_h2)