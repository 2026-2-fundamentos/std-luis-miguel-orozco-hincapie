import pandas as pd
from pathlib import Path

def pregunta_01():
    OUT_FILE = Path(__file__).resolve().parent.parent  / "submission"/"solicitudes_de_credito.csv" 
    ruta = Path(__file__).resolve().parent.parent  / "data"
    dataframe = pd.read_csv(ruta/ "solicitudes_de_credito.csv.gz",
                sep=";",
                index_col=0).reset_index(drop=True)

    comn =[
        
        "sexo",
        "tipo_de_emprendimiento",
        "idea_negocio",
        "barrio",
        "estrato",
        "comuna_ciudadano",
        "fecha_de_beneficio",
        "monto_del_credito",
        "línea_credito"
    ]
    dataframe = dataframe[comn].copy()

    columnas  = [col for col in comn if col != "comuna_ciudadano"]
    dataframe = dataframe.dropna(subset=columnas)

    cols_texto = [
        "sexo",
        "tipo_de_emprendimiento",
        "idea_negocio",
        "barrio",
        "línea_credito",
    ]
    for col in cols_texto:
        dataframe[col] = (
            dataframe[col]
            .astype(str)
            .str.lower()
            .str.replace("_", " ", regex=False)
            .str.replace("-", " ", regex=False)
            .apply(lambda x: " ".join(x.split()))
        )

# 5. Limpiar 'estrato' (convertir a entero)
    dataframe["estrato"] = dataframe["estrato"].astype(str).str.strip().astype(int)

    # 6. Limpiar 'monto_del_credito' (quitar '$', comas de miles y decimales '.00', pasar a int)
    dataframe["monto_del_credito"] = (
        dataframe["monto_del_credito"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
        .astype(float)
        .astype(int)
    )

    # 7. Estandarizar 'fecha_de_beneficio' al formato AAAA-MM-DD
    # En este dataset suelen venir mezclados formatos como 'DD/MM/AAAA' y 'AAAA/MM/DD'
    fechas_dmy = pd.to_datetime(dataframe["fecha_de_beneficio"], format="%d/%m/%Y", errors="coerce")
    fechas_ymd = pd.to_datetime(dataframe["fecha_de_beneficio"], format="%Y/%m/%d", errors="coerce")
    dataframe["fecha_de_beneficio"] = fechas_dmy.fillna(fechas_ymd).dt.strftime("%Y-%m-%d")

    # 8. Conservar 'comuna_ciudadano' como entero nullable (Int64) si viene como float (ej. 10.0 -> 10)
    # y mantener los NaN vacíos al exportar
    dataframe["comuna_ciudadano"] = pd.to_numeric(dataframe["comuna_ciudadano"], errors="coerce").astype("Int64")

    # 9. Eliminar registros duplicados DESPUÉS de haber estandarizado textos, fechas y números
    dataframe = dataframe.drop_duplicates()

    # 10. Guardar resultado con separador ';' y sin índice de Pandas
    dataframe.to_csv(OUT_FILE, sep=";", index=False)
    """
    El archivo `data/solicitudes_de_credito.csv.gz` contiene las solicitudes de
    un programa de crédito, pero llegó sucio: tiene una columna de índice que
    no pertenece a los datos, registros duplicados, registros incompletos y
    valores que representan lo mismo escritos de formas distintas en los
    campos de texto, las fechas, el estrato y el monto.

    Su tarea es limpiarlo y guardar el resultado en
    `submission/solicitudes_de_credito.csv`, usando punto y coma (`;`) como
    separador y sin el índice de Pandas.

    El archivo limpio debe cumplir lo siguiente:

    - Contiene solamente las nueve columnas `sexo`, `tipo_de_emprendimiento`,
      `idea_negocio`, `barrio`, `estrato`, `comuna_ciudadano`,
      `fecha_de_beneficio`, `monto_del_credito` y `línea_credito`, en ese
      orden.
    - Los campos de texto están en minúsculas y sus palabras separadas por
      espacios.
    - `estrato` y `monto_del_credito` son números enteros, sin símbolos ni
      separadores de miles.
    - Todas las fechas de `fecha_de_beneficio` usan un mismo formato, por
      ejemplo `AAAA-MM-DD`.
    - No hay registros incompletos. La única excepción es
      `comuna_ciudadano`: sus valores faltantes son parte de los datos
      originales y deben conservarse.
    - No hay registros duplicados.

    Ejemplo del formato del archivo:

        sexo;tipo_de_emprendimiento;idea_negocio;barrio;estrato;...
        femenino;comercio;almacen de ropa en;los cerros el vergel;2;...
        ...
    """

  