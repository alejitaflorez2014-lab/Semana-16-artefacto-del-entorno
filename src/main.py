"""
main.py - versión corregida

Este script debe generar:
- resultados/reporte_final.txt
- resultados/resumen_por_finca.csv

Lee el CSV principal desde data/produccion_final.csv.
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "produccion_final.csv"
OUTPUT_DIR = BASE_DIR / "resultados"


def cargar_datos() -> pd.DataFrame:
    """Carga el archivo CSV principal."""
    return pd.read_csv(DATA_FILE)


def generar_resumen(df: pd.DataFrame) -> pd.DataFrame:
    """Genera resumen por finca y producto."""
    return (
        df.groupby(["finca", "producto"])["cantidad_producida"]
        .agg(
            total_produccion="sum",
            promedio_produccion="mean",
            registros="count",
        )
        .reset_index()
    )


def construir_reporte(df: pd.DataFrame, resumen: pd.DataFrame) -> str:
    """Construye el texto del reporte final."""
    total_general = df["cantidad_producida"].sum()
    finca_top = resumen.sort_values("total_produccion", ascending=False).iloc[0]

    lineas = []
    lineas.append("REPORTE FINAL DE PRODUCCION RURAL")
    lineas.append("----------------------------------")
    lineas.append(f"Registros analizados: {len(df)}")
    lineas.append(f"Total general producido: {round(total_general, 2)}")
    lineas.append("")
    lineas.append("Mayor resultado por finca y producto:")
    lineas.append(f"Finca: {finca_top['finca']}")
    lineas.append(f"Producto: {finca_top['producto']}")
    lineas.append(f"Total: {round(finca_top['total_produccion'], 2)}")
    return "\n".join(lineas)


def guardar_resultados(resumen: pd.DataFrame, reporte: str) -> None:
    """Guarda el resumen y el reporte."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    resumen.to_csv(OUTPUT_DIR / "resumen_por_finca.csv", index=False)
    with open(OUTPUT_DIR / "reporte_final.txt", "w", encoding="utf-8") as archivo:
        archivo.write(reporte)


def main() -> None:
    df = cargar_datos()
    resumen = generar_resumen(df)
    reporte = construir_reporte(df, resumen)
    guardar_resultados(resumen, reporte)

    print(reporte)
    print("\nEntrega final generada.")


if __name__ == "__main__":
    main()

