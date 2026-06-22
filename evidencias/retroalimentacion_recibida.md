# Retroalimentacion recibida y aplicada

## Comentario recibido

Quien reviso mi trabajo: Docente / tutor (simulado)

Comentario tecnico recibido:

El gráfico fallaba porque el script intentaba leer un archivo con nombre distinto al que se genera en `main.py`, además de revisar si la columna usada para calcular los totales por finca era la correcta.


## Analisis del comentario

Por que ese comentario era util?

Porque señala el problema de integración: el flujo main → generación de resumen → lectura del resumen para graficar no estaba consistente en nombres de archivo y en la columna utilizada para el cálculo. Al corregir esto, el proyecto se vuelve reproducible y el gráfico representa los datos reales.

## Mejoras aplicadas a partir de la retroalimentacion


| Mejora aplicada | Motivo | Archivo o evidencia modificada |
|---|---|---|
| Ajustar lectura del resumen correcto | El gráfico no encontraba el CSV esperado | `src/generar_grafico.py` |
| Corregir columna usada para totales | El script sumaba una columna inexistente | `src/generar_grafico.py` |

