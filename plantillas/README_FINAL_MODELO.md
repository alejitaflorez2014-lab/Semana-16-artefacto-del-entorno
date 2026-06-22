# Modelo de README final

## Nombre del proyecto
Feria Rural Digital (Semana 16 - Mejora Continua)

## Problema contextual
En muchas comunidades rurales existe poca visibilidad y organización para registrar datos de producción y seguimiento. Esto dificulta la planeación y limita la mejora continua porque no se consolidan los datos en un formato estructurado.

## Solucion propuesta
Automatiza un pipeline simple en Python que:
1) Lee el CSV de producción.
2) Genera un reporte final de resultados.
3) Calcula un resumen por finca y producto.
4) Construye una gráfica para comunicar los hallazgos.
5) Valida que los archivos esperados y evidencias existan.

## Entorno utilizado
- Visual Studio Code
- Python 3.14
- Terminal integrada

## Instalacion
Ejecuta:

```bash
pip install -r requirements.txt
```

## Ejecucion
Cuando hayas corregido el proyecto, ejecutar:

```bash
python src/main.py
python src/generar_grafico.py
python src/validar_entrega_final.py
```

## Resultados generados
El proyecto debe generar:
- resultados/reporte_final.txt
- resultados/resumen_por_finca.csv
- resultados/grafico_produccion.png

## Evidencias
Revisa la carpeta `evidencias/`:
- pruebas.md (comandos y resultados de ejecución)
- bitacora_mejoras.md (mejoras aplicadas)
- reflexion_transferencia.md (reflexión final)
- retroalimentacion_recibida.md (retroalimentación y aplicación)

## Mejoras aplicadas
- Corrección de integración entre etapas para que el gráfico lea el archivo correcto y use columnas esperadas.
- Corrección de errores de ejecución (rutas/nombres consistentes e indentación) para asegurar reproducibilidad.

