import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

def build_cohort_analysis() -> pd.DataFrame:
    """
    Una tienda quiere saber si sus clientes vuelven a comprar después de su
    primera compra. Para responder, agrupe a los clientes en cohortes según
    el mes de su primera compra y mida, mes a mes, qué proporción de cada
    cohorte vuelve a comprar. Use `data/sales.csv.gz`, que tiene una fila por
    orden con su cliente (`CustomerID`) y su fecha (`OrderDate`).

    Use estas definiciones:

    - `cohort_month`: el mes de la primera compra del cliente, escrito como
      `AAAA-MM`.
    - `period_index`: los meses transcurridos desde `cohort_month`; es 0 en el
      mes de la primera compra, 1 en el mes siguiente, y así sucesivamente.
    - `active_customers`: la cantidad de clientes distintos de la cohorte que
      compraron en ese período.
    - `cohort_size`: la cantidad de clientes de la cohorte, es decir, sus
      clientes activos en el período 0.
    - `retention_rate`: `active_customers` sobre `cohort_size`.

    Genere dos archivos en `submission/`:

    1. `cohort_retention.csv`, sin el índice de Pandas, con las columnas
       `cohort_month`, `period_index`, `active_customers`, `cohort_size` y
       `retention_rate`, y una fila por cada combinación cohorte–período
       observada, ordenadas por cohorte y período.

    2. `cohort_retention_heatmap.png`, un mapa de calor de `retention_rate`
       con una fila por cohorte (eje vertical) y una columna por período
       (eje horizontal). Muestre los valores como porcentajes. Los períodos
       que todavía no se pueden observar para una cohorte no significan
       retención cero: déjelos vacíos en el mapa.

    La función también debe retornar la tabla de retención. 

    Ejemplo del formato de `cohort_retention.csv`:

        cohort_month,period_index,active_customers,cohort_size,retention_rate
        2022-01,0,100,100,1.0
        2022-01,1,26,100,0.26
        ...
    """
    ruta = Path(__file__).resolve().parent.parent / "data" / "sales.csv.gz"
    OUTFILE = Path(__file__).resolve().parent.parent / "submission"
    df = pd.read_csv(ruta)
    df["fecha"] = pd.to_datetime(df["OrderDate"])
    df["mes"] = df["fecha"].dt.to_period("M")

    df["cohorte"] = df.groupby("CustomerID")["mes"].transform("min")
    df["period_index"] = (df["mes"] - df["cohorte"]).apply(lambda x: x.n)
    df["cohort_month"] = df["cohorte"].astype(str)

    tabla = (
        df.groupby(["cohort_month", "period_index"], as_index=False)
        .agg(active_customers=("CustomerID", "nunique"))
        .sort_values(["cohort_month", "period_index"])
        .reset_index(drop=True)
    )

    tamanos = (
        tabla[tabla["period_index"] == 0]
        .set_index("cohort_month")["active_customers"]
    )
    tabla["cohort_size"] = tabla["cohort_month"].map(tamanos)
    tabla["retention_rate"] = (
        tabla["active_customers"] / tabla["cohort_size"]
    )

    query = tabla[
        [
            "cohort_month",
            "period_index",
            "active_customers",
            "cohort_size",
            "retention_rate",
        ]
    ]

    matriz = query.pivot(
        index="cohort_month",
        columns="period_index",
        values="retention_rate",
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    im = ax.imshow(matriz.values * 100, aspect="auto", cmap="Blues", vmin=0, vmax=100)

    ax.set_xticks(range(len(matriz.columns)))
    ax.set_xticklabels(matriz.columns)
    ax.set_yticks(range(len(matriz.index)))
    ax.set_yticklabels(matriz.index)
    ax.set_xlabel("period_index")
    ax.set_ylabel("cohort_month")

    for i in range(len(matriz.index)):
        for j in range(len(matriz.columns)):
            val = matriz.iloc[i, j]
            if pd.notna(val):
                color = "white" if val > 0.5 else "black"
                ax.text(j, i, f"{val * 100:.1f}%", ha="center", va="center", color=color)

    fig.colorbar(im, ax=ax, label="Retention (%)")
    plt.tight_layout()
    fig.savefig(OUTFILE / "cohort_retention_heatmap.png", dpi=150)
    plt.close(fig)

    query.to_csv(OUTFILE / "cohort_retention.csv", index=False)
