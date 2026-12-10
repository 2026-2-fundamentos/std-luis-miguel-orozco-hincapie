import pandas as pd
from pathlib import Path
def pregunta_08():
    """
    Repita la pregunta 7, pero ahora cada lista de letras debe contener cada
    letra una sola vez y estar ordenada alfabéticamente. Retorne una lista de
    tuplas `(valor, letras)` ordenada por el valor.

    Ejemplo del formato de la respuesta:

        [(0, ["C"]), (1, ["B", "E"]), (2, ["A", "E"]), ...]
    """

    ruta = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    df = pd.read_csv(ruta, sep="\t", header=None)
    df = df.rename(columns={0: "letter", 1: "value"})

    dic = {}

    for valor, letra in zip(df["value"], df["letter"]):
        if valor not in dic:
            dic[valor] = set()
        dic[valor].add(letra)

    resultado = [
        (int(valor), sorted(dic[valor]))
        for valor in sorted(dic.keys())
    ]

    return resultado


