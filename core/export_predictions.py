import csv
import json
from datetime import datetime
from pathlib import Path


EXPORT_DIR = Path("exports")


def export_predictions(
    ranking,
    iterations,
    model_name="Random Forest"
):

    EXPORT_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y-%m-%d_%H-%M-%S"
    )

    txt_file = EXPORT_DIR / f"prediction_{timestamp}.txt"
    csv_file = EXPORT_DIR / f"prediction_{timestamp}.csv"
    json_file = EXPORT_DIR / f"prediction_{timestamp}.json"

    # TXT

    with txt_file.open(
        "w",
        encoding="utf-8"
    ) as f:

        f.write("=" * 50 + "\n")
        f.write("VIETLOTTAI 1.0\n")
        f.write("=" * 50 + "\n\n")

        f.write(f"Model      : {model_name}\n")
        f.write(f"Candidates : {iterations:,}\n")
        f.write(f"Predictions: {len(ranking)}\n\n")

        for i, (ticket, score) in enumerate(ranking, 1):

            numbers = " ".join(
                f"{n:02d}"
                for n in ticket
            )

            f.write(f"{i:02d}. {numbers}\n")
            f.write(f"    Score : {score:.3f}\n\n")

    # CSV

    with csv_file.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            "Rank",
            "Numbers",
            "Score"
        ])

        for i, (ticket, score) in enumerate(ranking, 1):

            writer.writerow([
                i,
                " ".join(
                    map(str, ticket)
                ),
                round(score, 4)
            ])

    # JSON

    data = {

        "model": model_name,

        "iterations": iterations,

        "prediction_count": len(ranking),

        "predictions": [

            {

                "rank": i,

                "numbers": ticket,

                "score": round(score, 4)

            }

            for i, (ticket, score)
            in enumerate(ranking, 1)

        ]

    }

    with json_file.open(
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4
        )

    print()
    print("Exported:")
    print(txt_file)
    print(csv_file)
    print(json_file)