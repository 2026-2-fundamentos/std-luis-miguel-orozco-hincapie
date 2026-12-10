import pandas as pd
from pathlib import Path

def pregunta_07():
    """
    Para cada valor distinto de la segunda columna (`value`), construya la
    lista de letras de la primera columna (`letter`) que aparecen con ese
    valor. Conserve las letras repetidas y el orden en que aparecen en el
    archivo. Retorne una lista de tuplas `(valor, letras)` ordenada por el
    valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["E", "B", "E"]), (2, ["A", "E"]), ...]
    """
    ruta = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    df = pd.read_csv(ruta, sep="\t", header=None)
    df = df.rename(columns={0: "letter", 1: "value"})
    dic = {}

    # Recorrer valor y letra fila por fila al mismo tiempo
    for valor, letra in zip(df["value"], df["letter"]):
        if valor not in dic:
            dic[valor] = []
        dic[valor].append(letra)

    # Ordenar por el valor numérico y construir la lista de tuplas
    resultado = [
        (int(valor), dic[valor])
        for valor in sorted(dic.keys())
    ]

    return resultado