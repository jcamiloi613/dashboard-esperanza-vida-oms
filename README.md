# Análisis Exploratorio de la Esperanza de Vida Global (2000 - 2015)

## Descripción del proyecto
Este proyecto presenta un dashboard interactivo desarrollado en Python y Streamlit para comunicar los resultados del Análisis Exploratorio de Datos (EDA) realizado sobre los indicadores globales de salud, educación y economía de la Organización Mundial de la Salud (OMS). Su objetivo es transformar el análisis técnico en una herramienta visual accesible para tomadores de decisiones y audiencias no especializadas.

Se utilizó el conjunto de datos **Life Expectancy Data (OMS)**, compuesto por 2.938 registros anuales de 193 países entre los años 2000 y 2015. Este dataset fue seleccionado porque permite evaluar de forma integral cómo factores sociales —como los años de escolaridad, las coberturas de vacunación y el nivel de desarrollo económico— se asocian con la longevidad de las poblaciones a nivel mundial.

## Enlace al dashboard publicado
* **Aplicación interactiva:** [https://dashboard-esperanza-vida-oms-ad4bkokab3mi3hmov9pqgx.streamlit.app/](https://dashboard-esperanza-vida-oms-ad4bkokab3mi3hmov9pqgx.streamlit.app/)

## Captura de pantalla del dashboard
![Vista general del dashboard](dashboard.png)

## Hallazgos principales del EDA
* **Brecha estructural por nivel de desarrollo:** Los países desarrollados registran una esperanza de vida promedio de **79,2 años**, frente a **67,1 años** en los países en desarrollo, evidenciando una diferencia consistente de aproximadamente **12 años**.
* **Fuerte asociación con la educación:** A mayor promedio de años de escolaridad en un país, mayor es su esperanza de vida; las naciones que superan los 12 años de estudio mantienen promedios por encima de los 75 años.
* **Crecimiento paralelo sin cierre de brecha:** Entre 2000 y 2015 tanto los países desarrollados como aquellos en desarrollo incrementaron su esperanza de vida entre 4 y 5 años, impulsados por la inmunización y la reducción de la mortalidad infantil, aunque la distancia entre ambos grupos se mantuvo estable.
* **Mayor desigualdad interna en países en desarrollo:** Mientras los países desarrollados muestran valores homogéneos y concentrados cerca de los 80 años, los países en desarrollo presentan una dispersión mucho más amplia con registros extremos inferiores a los 45 años.

## Instrucciones de instalación y ejecución local
Para ejecutar este proyecto en un entorno local:

1. Clonar este repositorio en su equipo:
   ```bash
   git clone [https://github.com/jcamiloi613/dashboard-esperanza-vida-oms.git](https://github.com/jcamiloi613/dashboard-esperanza-vida-oms.git)
   cd dashboard-esperanza-vida-oms
   ```
2. Instalar las dependencias requeridas:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecutar la aplicación de Streamlit:
   ```bash
   streamlit run app.py
   ```
4. Abrir el navegador en `http://localhost:8501`.

---
**Autor:** Juan Camilo Idárraga Henao  
**Curso:** Programación para el análisis de datos (203008069) — Grupo 14  
**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)  
**Fecha:** 06 diciembre de 2026
