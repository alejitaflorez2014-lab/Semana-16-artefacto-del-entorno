 # Evidencias de pruebas

## Prueba 1: Verificacion de entorno

Comando ejecutado:

```bash
python src/00_verificar_entorno.py
```

Resultado obtenido:

Python 3.14.3 instalado correctamente. Existen las carpetas `data` y `resultados` y el script encuentra correctamente las rutas base del proyecto.


## Prueba 2: Exploracion de datos

Comando ejecutado:

```bash
python src/01_explorar_datos.py
```

Resultado obtenido:

Se leyó `data/produccion_final.csv` con 1680 filas y 9 columnas: fecha, finca, zona, producto, cantidad_producida, unidad, costo_estimado, observacion y responsable. Se revisaron primeras 5 filas y el resumen por producto muestra totales por cada producto.


## Prueba 3: Ejecucion del proyecto final

Comando ejecutado:

```bash
python src/main.py
```

Resultado obtenido:

Ejecución exitosa. Se generaron:
- `resultados/reporte_final.txt`
- `resultados/resumen_por_finca.csv`
con el resumen agregado por finca y producto.


## Prueba 4: Generacion del grafico

Comando ejecutado:

```bash
python src/generar_grafico.py
```

Resultado obtenido:

Ejecución exitosa. Se generó `resultados/grafico_produccion.png` con un gráfico de producción total por finca.


## Prueba 5: Validacion final

Comando ejecutado:

```bash
python src/validar_entrega_final.py
```

Resultado obtenido:

El validador `python src/validar_entrega_final.py` reportó 11/12 criterios inicialmente y, tras completar los TODO pendientes, debe llegar a 12/12.

