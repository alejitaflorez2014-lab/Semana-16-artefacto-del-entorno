# Guion breve para presentar la entrega final

Usa este guion si el docente solicita socializar el proyecto.

## 1. Problema contextual

En muchas comunidades rurales existe poca visibilidad y organización para registrar datos asociados a actividades productivas (producción, seguimiento y comunicación). Esto dificulta la planeación y limita la mejora continua cuando no se consolidan los datos en un formato estructurado.

## 2. Solucion final

La solución final automatiza el análisis del CSV de producción: con `src/main.py` se lee el archivo, se genera un reporte textual consolidado y un resumen por finca y producto en `resultados/resumen_por_finca.csv`. Luego, con `src/generar_grafico.py` se construye una visualización (`resultados/grafico_produccion.png`) que resume los totales para comunicar resultados de forma clara. Finalmente, `src/validar_entrega_final.py` verifica que la entrega cumpla los criterios mínimos (outputs y evidencias).

## 3. Evidencia tecnica

- Reporte final: `resultados/reporte_final.txt`
- Resumen CSV: `resultados/resumen_por_finca.csv`
- Gráfico: `resultados/grafico_produccion.png`

Las pruebas y la secuencia de ejecución están documentadas en `evidencias/pruebas.md`, incluyendo la ejecución de `python src/main.py`, `python src/generar_grafico.py` y `python src/validar_entrega_final.py`.

## 4. Mejora continua

Aplicamos mejoras enfocadas en la reproducibilidad del pipeline extremo a extremo. Dos ajustes principales fueron: (1) corregir la integración entre etapas para que el gráfico lea el archivo correcto (`resumen_por_finca.csv`) y use la columna esperada para calcular totales; y (2) corregir fallos de ejecución (consistencia de rutas/nombres e indentación) para que el flujo completo `main → resumen → gráfico` funcione sin errores.

Estas mejoras quedan registradas en `evidencias/bitacora_mejoras.md`.

## 5. Transferencia

Este aprendizaje se puede transferir a otros proyectos donde la calidad depende de la consistencia entre componentes (por ejemplo: ETL, analítica y tableros). En cualquier proyecto de datos, conviene: validar rutas y nombres de archivos, verificar columnas esperadas entre etapas, y documentar evidencias y un validador para que otra persona pueda ejecutar y verificar el resultado de manera similar.

