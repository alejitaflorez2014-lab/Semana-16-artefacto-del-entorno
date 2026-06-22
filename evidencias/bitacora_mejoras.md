# Bitacora de mejora continua

Completa esta tabla con minimo cuatro registros.

| No. | Error, debilidad o mejora detectada | Evidencia | Ajuste aplicado | Resultado despues del ajuste |
|---:|---|---|---|---|
| 1 | Error en ruta/ nombre del archivo de resumen para graficar | El gráfico fallaba al no encontrar `resumen_finca.csv` | Ajusté `src/generar_grafico.py` para leer `resultados/resumen_por_finca.csv` | El script genera correctamente `resultados/grafico_produccion.png` |
| 2 | Error de nombre de columna en el cálculo de totales | El script esperaba una columna `total` | Cambié el uso de columnas a `total_produccion` | El ranking por finca funciona y el gráfico refleja totales reales |
| 3 | Problema de indentación que rompía la ejecución | El archivo `src/main.py` tenía una indentación incorrecta | Reescribí `construir_reporte` y `guardar_resultados` respetando la indentación | `python src/main.py` genera reporte y CSV sin errores |
| 4 | Documentación con campos incompletos (TODO) | README y evidencias tenían placeholders | Completé el README y documenté ejecución en `evidencias/pruebas.md` | La validación final mejora y la entrega queda sustentada con resultados reales |


## Version final

Explica brevemente que cambio entre la primera version y la version final:

En la primera versión el proyecto no era 100% reproducible porque había errores intencionales de integración: (1) el gráfico intentaba leer un archivo con nombre distinto al que genera el `main.py`, (2) el cálculo de totales usaba una columna equivocada, y (3) existía un problema de indentación que rompía la ejecución del script principal.

En la versión final corregí estos puntos para que el flujo completo funcionara de extremo a extremo: `python src/main.py` genera el reporte y el CSV, `python src/generar_grafico.py` lee el resumen correcto (`resumen_por_finca.csv`) y produce `resultados/grafico_produccion.png`. Además, completé README y evidencias para que quedara sustentada con resultados medibles y una validación final del proyecto.

