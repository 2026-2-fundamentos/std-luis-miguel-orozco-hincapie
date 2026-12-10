import pandas as pd
from pathlib import Path
def pregunta_01():
    """
    Calcule la suma de los valores de la segunda columna (`value`) del
    archivo `data/data.csv.gz` y retorne el resultado como un número entero.

    Ejemplo del formato de la respuesta:

        214
    """
    ruta_datos = Path(__file__).resolve().parent.parent / "data" / "data.csv.gz"
    datos = pd.read_csv(ruta_datos, sep="\t", header=None)
    return int(datos[1].sum())

  