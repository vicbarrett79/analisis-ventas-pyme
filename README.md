# Análisis de Ventas – PyME de Insumos Mineros

## Descripción del proyecto
Análisis exploratorio de datos (EDA) sobre el historial de ventas 2025–2026 de una PyME dedicada a la comercialización de insumos para perforación minera. 

El objetivo fue transformar un archivo Excel desordenado y dividido en múltiples hojas semanales en una base de datos limpia y unificada, para responder preguntas clave de negocio: estacionalidad, concentración de clientes, productos estrella, semanas críticas y días de mayor operación.

## Tecnologías utilizadas
- **Python**: Pandas (limpieza y manipulación), Matplotlib (visualización)
- **SQL**: SQLite (consultas y exploración)
- **Business Intelligence**: Apache Superset (Docker) para dashboards interactivos
- **LibreOffice Calc**: revisión y limpieza inicial

## Metodología
1. **Consolidación**: unificación de decenas de hojas semanales en una sola tabla.
2. **Limpieza**: eliminación de filas de resumen, fechas inválidas y registros atípicos.
3. **Análisis exploratorio**: cálculo de totales por cliente, producto, mes, semana y día de la semana.
4. **Visualización**: generación de gráficos de barras y series temporales.

## Hallazgos clave (datos agregados)
- **Concentración de clientes**: los 5 principales clientes representan el 61% de los ingresos totales.
- **Productos estrella**: 3 productos concentran el 40% de la facturación.
- **Estacionalidad**: los meses de mayor venta son agosto, octubre, diciembre y mayo; los más bajos, febrero y abril.
- **Operación**: el 96% de las ventas ocurre de lunes a viernes, con el martes como día principal.
- **Semana crítica**: la semana 35 (finales de agosto) es la más fuerte del año.
  
## Estructura del repositorio
- `analisis_cliente.py`: limpieza y exploración inicial de ventas.
- `analisis_estacionalidad.py`: análisis de estacionalidad mensual y semanal.
- `generar_graficos.py`: generación de los gráficos del informe.
- `diagnostico_fechas.py`: validación y corrección de fechas.
- `grafico_dias.png`, `grafico_mensual.png`, `grafico_semanas.png`: visualizaciones.
- `README.md`: este documento.

## Confidencialidad
Los datos originales y las visualizaciones que contienen nombres de clientes o productos no se incluyen en el repositorio por confidencialidad del cliente. El análisis presentado se basa en métricas agregadas.

## Autor
**Víctor Pavez Reyes** – Analista de Datos  
GitHub: [@vicbarrett79](https://github.com/vicbarrett79)
