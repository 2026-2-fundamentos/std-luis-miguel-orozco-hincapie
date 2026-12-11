import pandas as pd
from pathlib import Path    
def pregunta_01():
    """
    ¿Cuántos registros tiene la tabla `data/tbl0.tsv`? Retorne la cantidad
    como un número entero.

    Ejemplo del formato de la respuesta:

        40
    """

    df = pd.read_csv(Path("data/tbl0.tsv"),sep="\t")
    return (df.shape[0])


