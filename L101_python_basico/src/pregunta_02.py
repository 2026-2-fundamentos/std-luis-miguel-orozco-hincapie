from pathlib import Path
import pandas as pd

def pregunta_02():
    """
    Cuente cuántos registros hay para cada letra de la primera columna
    (`letter`). Retorne una lista de tuplas `(letra, cantidad)` ordenada
    alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 8), ("B", 7), ("C", 5), ...]
    """

    ruta_datos = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    datos = pd.read_csv(ruta_datos, sep="\t", header=None)

    conteo ={}

    for i in datos[0]:
        
        if i in conteo:
            conteo[i] +=1
        else:
            conteo[i] = 1


    
    return  sorted(conteo.items())

