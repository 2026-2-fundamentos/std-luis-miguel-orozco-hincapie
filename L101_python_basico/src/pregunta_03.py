import pandas as pd
from pathlib  import Path
def pregunta_03():
    """
    Sume los valores de la segunda columna (`value`) para cada letra de la
    primera columna (`letter`). Retorne una lista de tuplas `(letra, suma)`
    ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 53), ("B", 36), ("C", 27), ...]
    """

    data = pd.read_csv(Path(__file__).resolve().parent.parent /"data"/"data.csv.gz",sep ="\t", header =None)


    # Agrupa por la columna 0 (letra), suma la columna 1 (valor) y ordena alfabéticamente
    suma_por_letra = data.groupby(data.columns[0])[data.columns[1]].sum().sort_index()

    # Retorna una lista de tuplas con tipos nativos de Python (str, int)
    return [(str(letra), int(total)) for letra, total in suma_por_letra.items()]    


