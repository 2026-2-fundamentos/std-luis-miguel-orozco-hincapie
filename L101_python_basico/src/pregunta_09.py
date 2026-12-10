import pandas as pd
from  pathlib  import Path

def pregunta_09():
    """
    Cuente cuántas veces aparece cada clave en la quinta columna (`metrics`)
    de todo el archivo. Retorne un diccionario `{clave: cantidad}` con las
    claves en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"aaa": 13, "bbb": 16, "ccc": 23, ...}
    """
    
    ruta = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    df = pd.read_csv(ruta, sep="\t", header=None)
    df = df.rename(columns={0: "letter", 1: "value", 4:"metrics"})
    dic = {}

    for i in df["metrics"]:
        value = i.split(",")
        for m in value:
            c,v = m.split(":")
            if c in dic:
                dic[c] += 1
            else:
                dic[c] = 1

    return {clave: dic[clave] for clave in sorted(dic.keys())}


