import pandas as pd
from pathlib import Path
def pregunta_06():
    """
    La quinta columna (`metrics`) contiene pares `clave:valor` separados por
    comas. Para cada clave, encuentre el valor mínimo y el valor máximo que
    aparecen en todo el archivo. Retorne una lista de tuplas
    `(clave, mínimo, máximo)` ordenada alfabéticamente por la clave.

    Observe que el orden es mínimo y luego máximo, al contrario de la
    pregunta 5.

    Ejemplo del formato de la respuesta:

        [("aaa", 1, 9), ("bbb", 1, 9), ...]
    """
    ruta = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    df = pd.read_csv(ruta, sep="\t", header=None)
    df = df.rename(columns={0: "letter", 1: "value",4:"metrics"})
    dic= {}
    for value in df["metrics"]:
        value = value.split(",")
        for i in value:
            c,v = i.split(":")
            v = int(v)

            if c not in dic:
                dic[c] = [v,v]

            else:
                if v < dic[c][0]:
                    dic[c][0] = v
                if v > dic[c][1]:
                    dic[c][1]= v

    resultado= [
        (c,dic[c][0],dic[c][1]) for c in sorted(dic.keys())
        ]
            
    return resultado


