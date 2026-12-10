import pandas as pd
from pathlib import Path

def pregunta_01():
    """
    Las frases de este laboratorio no están en una tabla, sino en miles de
    archivos de texto organizados en carpetas. Dentro de `data/` hay dos
    carpetas, `train/` y `test/`, y cada una contiene las carpetas
    `negative/`, `neutral/` y `positive/`. Cada archivo `.txt` contiene una
    frase, y la carpeta donde se encuentra indica su sentimiento.

    Su tarea es construir un dataset para cada división y guardarlo en:

    - `submission/train_dataset.csv`
    - `submission/test_dataset.csv`

    Cada archivo debe tener dos columnas: `phrase`, con el texto de la frase,
    y `target`, con el nombre de la carpeta de sentimiento (`negative`,
    `neutral` o `positive`). Recorra las carpetas y los archivos en orden
    alfabético, de modo que el resultado sea siempre el mismo. No guarde el
    índice de Pandas en el CSV.

    Ejemplo del formato de cada archivo:

        phrase,target
        "The real estate company posted a net loss ...",negative
        ...
        "Cardona slowed her vehicle , turned around ...",neutral
        ...
    """
    base_dir = Path("data")
    output_dir = Path("submission")
    output_dir.mkdir(parents=True, exist_ok=True)
    splits = ["train", "test"]
    sentiments = sorted(["negative", "neutral", "positive"])

    for split in splits:
        records = []

        for sentiment in sentiments:
            sentiment_dir = base_dir / split / sentiment
            txt_files = sorted(sentiment_dir.glob("*.txt"), key=lambda p: p.name)

            for file_path in txt_files:
                phrase = file_path.read_text(encoding="utf-8").strip()
                records.append({
                    "phrase": phrase,
                    "target": sentiment,
                })

        df = pd.DataFrame(records, columns=["phrase", "target"])
        output_file = output_dir / f"{split}_dataset.csv"
        df.to_csv(output_file, index=False)
