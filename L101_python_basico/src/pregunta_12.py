import pandas as pd
from pathlib import Path
def pregunta_12():
    """
    Para cada letra de la primera columna (`letter`), sume todos los valores
    numéricos de los pares `clave:valor` de la quinta columna (`metrics`).
    Retorne un diccionario `{letra: suma}` con las letras en orden alfabético.

    Ejemplo del formato de la respuesta:

        {"A": 177, "B": 187, "C": 114, ...}
    """
    
    ruta = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    df = pd.read_csv(ruta, sep="\t", header=None)
    df = df.rename(columns={0: "letter", 1: "value", 2: "date",3:"codes",4:"metrics"})
    query = {}

    for l,m in zip(df["letter"],df["metrics"]):
        pares = m.split(",")
        
        suma_fila = 0
        for par in pares:
            valor = int(par.split(":")[1])
            suma_fila += valor

        if l not in query:
            query[l] = 0
        query[l] += suma_fila

    # Retornar el diccionario ordenado alfabéticamente por letra
    resultado = {letra: query[letra] for letra in sorted(query.keys())}

    return resultado
