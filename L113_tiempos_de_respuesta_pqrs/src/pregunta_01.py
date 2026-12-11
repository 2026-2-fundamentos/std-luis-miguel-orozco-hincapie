import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

def pregunta_01() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Una entidad pública recibe peticiones, quejas, reclamos y sugerencias
    (PQRS) por dos canales, la página web y las cartas, y la ley le da 15 días
    hábiles para responder cada una. Su tarea es medir si la entidad cumple
    ese plazo.

    Los archivos `data/historical_requests_web.csv.gz` y
    `data/historical_requests_letter.csv.gz` tienen una fila por solicitud
    recibida entre 2016 y 2021 por cada canal, con su identificador
    (`record_id`), la fecha de entrada (`in_date`), el día de la semana de
    entrada (`day_name`) y la fecha de respuesta (`out_date`). Si `out_date`
    está vacía, la solicitud todavía no ha sido respondida.

    Tenga en cuenta lo siguiente:

    - Algunas solicitudes aparecen repetidas: elimine las filas idénticas
      dentro de cada canal, para contar cada solicitud una sola vez. Las
      filas sin `record_id` son solicitudes válidas.
    - Llame `letter` al canal de las cartas y `web` al de la página web.
    - Los días hábiles de respuesta son los días de lunes a viernes
      posteriores a la fecha de entrada, hasta la fecha de respuesta
      incluida. Por ejemplo, una solicitud que entra un viernes y se responde
      el lunes siguiente tardó 1 día hábil. No considere los festivos.
    - Los días calendario de respuesta son la diferencia entre la fecha de
      respuesta y la de entrada.
    - Una solicitud cumple el plazo si fue respondida en 15 días hábiles o
      menos. Una solicitud pendiente no ha cumplido el plazo.
    - `on_time_rate` es la proporción de solicitudes que cumplen el plazo,
      sobre el total de solicitudes, incluidas las pendientes.
    - Las medianas de días se calculan solamente con las solicitudes
      respondidas.

    Genere tres archivos en `submission/`, sin el índice de Pandas y con las
    columnas en el orden indicado:

    1. `channel_summary.csv`, con una fila por canal, en orden alfabético:
       `channel`, `requests`, `answered`, `pending`,
       `median_business_days` y `on_time_rate`.

    2. `yearly_summary.csv`, con una fila por año de entrada y canal,
       ordenada por año y luego por canal: `year`, `channel`, `requests`,
       `pending` y `on_time_rate`.

    3. `entry_day_summary.csv`, con una fila por día de entrada, de lunes a
       domingo, con los dos canales juntos: `day_name`, `requests`,
       `median_calendar_days` y `median_business_days`.

    Observe en el tercer archivo cómo cambia la lectura del tiempo de
    respuesta según se cuenten días calendario o días hábiles.

    La función también debe retornar las tres tablas, en el mismo orden.

    Ejemplo del formato de `channel_summary.csv`:

        channel,requests,answered,pending,median_business_days,on_time_rate
        letter,28138,...
        ...
    """

    RUTA_WEB = Path(__file__).resolve().parent.parent/"data"/"historical_requests_web.csv.gz"
    RUTA_LETTER = Path(__file__).resolve().parent.parent/"data"/"historical_requests_letter.csv.gz"
    FILE_OUT1 = Path(__file__).resolve().parent.parent / "submission" / "channel_summary.csv"
    FILE_OUT2 = Path(__file__).resolve().parent.parent / "submission" / "yearly_summary.csv"
    FILE_OUT3 = Path(__file__).resolve().parent.parent / "submission" / "entry_day_summary.csv"

    web = pd.read_csv(RUTA_WEB).drop_duplicates()
    letter = pd.read_csv(RUTA_LETTER).drop_duplicates()

    web["channel"] = "web"
    letter["channel"] = "letter"

    df = pd.concat([web,letter], ignore_index= True)
    df["in_date"] = pd.to_datetime(df["in_date"])
    df["out_date"] = pd.to_datetime(df["out_date"])
    df["calendar_days"] = (df["out_date"] - df["in_date"]).dt.days

    mask = df["out_date"].notna()
    df.loc[mask, "business_days"] = np.busday_count(
        df.loc[mask, "in_date"].values.astype("datetime64[D]") + np.timedelta64(1, "D"),
        df.loc[mask, "out_date"].values.astype("datetime64[D]") + np.timedelta64(1, "D"),
    )
    df["on_time"] = (df["out_date"].notna()) & (df["business_days"] <= 15)

    canal = (
        
        df.groupby("channel", as_index=False).agg(
            
            requests=("channel", "size"),
            answered=("out_date", "count"),
            median_business_days=("business_days", "median"),
            on_time_rate=("on_time", "mean"),
        )
        .sort_values("channel")
        .reset_index(drop=True)
    )

    canal["pending"] = canal["requests"] - canal["answered"]
    canal = canal[
        [
            "channel",
            "requests",
            "answered",
            "pending",
            "median_business_days",
            "on_time_rate",
        ]
    ]
    df["year"] = df["in_date"].dt.year

    anual = (
        df.groupby(["year", "channel"], as_index=False)
        .agg(
            requests=("channel", "size"),
            answered=("out_date", "count"),
            on_time_rate=("on_time", "mean"),
        )
        .sort_values(["year", "channel"])
        .reset_index(drop=True)
    )
    anual["pending"] = anual["requests"] - anual["answered"]
    anual = anual[["year", "channel", "requests", "pending", "on_time_rate"]]

    dias = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]

    entrada = (
        df.groupby("day_name")
        .agg(
            requests=("day_name", "size"),
            median_calendar_days=("calendar_days", "median"),
            median_business_days=("business_days", "median"),
        )
        .reindex(dias)
        .reset_index()
    )

    canal.to_csv(   FILE_OUT1, index=False)
    anual.to_csv(   FILE_OUT2, index=False)
    entrada.to_csv( FILE_OUT3, index=False)

    query = (canal, anual, entrada)
    return query