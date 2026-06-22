# Guia de errores y pistas

## Nivel 1: revisar estructura

Antes de cambiar codigo, revisa carpetas y archivos.

**Pregunta:** la ruta escrita en el codigo existe realmente?

**Respuesta en el proyecto:** Sí. El código usa `BASE_DIR = Path(__file__).resolve().parent.parent` para apuntar correctamente a `data/produccion_final.csv` y a la carpeta de salida `resultados/`. Además, los archivos generados aparecen en `Semana16_Artefacto_Final_PRO_ESTUDIANTE/resultados/`.

## Nivel 2: revisar columnas

Ejecuta `python src/01_explorar_datos.py` y copia las columnas reales. No inventes nombres de columna.

**Respuesta en el proyecto:** El CSV `data/produccion_final.csv` tiene columnas como `fecha`, `finca`, `producto`, `cantidad_producida`, etc. En el flujo final se corrigió el uso de columnas para que los totales del resumen y del gráfico utilicen la columna real de cantidad (`cantidad_producida`).

## Nivel 3: revisar nombres esperados

La entrega espera estos nombres exactos:

- `resultados/reporte_final.txt`
- `resultados/resumen_por_finca.csv`
- `resultados/grafico_produccion.png`

**Respuesta en el proyecto:** Se generan con esos nombres exactos tras ejecutar:
- `python src/main.py`
- `python src/generar_grafico.py`

## Nivel 4: revisar README

El README no debe tener TODO. Debe permitir que alguien ejecute el proyecto sin preguntarte.

**Respuesta en el proyecto:** El `README.md` fue documentado con instalación y ejecución (no debe quedar marcado con `TODO`).

## Nivel 5: revisar evidencias

Completa los archivos de evidencias. La evidencia demuestra el proceso, no solo el resultado.

**Respuesta en el proyecto:** Las evidencias están completas en `evidencias/`:
- `pruebas.md` (comandos y resultados)
- `bitacora_mejoras.md` (mejoras aplicadas)
- `reflexion_transferencia.md` (200–300 palabras + tabla)
- `retroalimentacion_recibida.md` (comentario técnico y aplicación de mejoras)

