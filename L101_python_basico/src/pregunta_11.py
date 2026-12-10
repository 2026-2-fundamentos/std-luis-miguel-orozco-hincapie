import pandas as pd
from pathlib import Path
def pregunta_11():
    """
    La cuarta columna (`codes`) contiene letras minúsculas separadas por
    comas. Para cada una de esas letras, sume los valores de la segunda
    columna (`value`) de los registros en los que aparece. Retorne un
    diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"a": 122, "b": 49, "c": 91, ...}
    """

    ruta = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    df = pd.read_csv(ruta, sep="\t", header=None)
    df = df.rename(columns={0: "letter", 1: "value", 2: "date",3:"codes",4:"metrics"})
    query = {}

    for code, value in zip(df["codes"],df["value"]):
        new = code.split(",")

        for new_code in new:
            if new_code in query:
                query[new_code] += value

            else:
                query[new_code] = value

    return {clave:query[clave]  for clave in sorted(query.keys())}
