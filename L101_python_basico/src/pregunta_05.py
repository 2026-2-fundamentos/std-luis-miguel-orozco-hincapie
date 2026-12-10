import pandas as pd 
from pathlib import Path

def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """
    ruta = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    df = pd.read_csv(ruta, sep="\t", header=None)
    df = df.rename(columns={0: "letter", 1: "value"})
    # Agrupar por letra, calcular máximo y mínimo, y ordenar alfabéticamente
    resumen = (
        df.groupby("letter")["value"]
        .agg(["max", "min"])
        .sort_index()
    )

    # Convertir a lista de tuplas (letra, máximo, mínimo) con enteros estándar de Python
    resultado = [
        (letra, int(fila["max"]), int(fila["min"]))
        for letra, fila in resumen.iterrows()
    ]

    return resultado


