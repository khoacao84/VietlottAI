from collections import Counter

import joblib
import pandas as pd

from core.backtest import count_matches
from core.candidate_generator import generate_candidates
from core.feature_builder import build_features
from core.history_context import HistoryContext
from core.repository import get_all_draw_objects


MODEL = joblib.load("models/model.pkl")


def analyze():

    draws = get_all_draw_objects()

    statistics = Counter()

    best_predictions = []

    total_match = 0
    total_test = 0

    for i in range(10, len(draws)):

        history = draws[:i]

        context = HistoryContext(history)

        candidates = generate_candidates(1000)

        rows = [
            build_features(ticket, context)
            for ticket in candidates
        ]

        df = pd.DataFrame(rows)

        prediction = MODEL.predict(df)

        best_index = prediction.argmax()

        ticket = candidates[best_index]

        actual = draws[i]["numbers"]

        matches = count_matches(
            ticket,
            actual
        )

        statistics[matches] += 1

        total_match += matches
        total_test += 1

        if matches >= 4:

            best_predictions.append({

                "draw_index": i + 1,

                "matches": matches,

                "prediction": ticket,

                "actual": actual,

                "prediction_score":
                round(
                    float(prediction[best_index]),
                    4
                ),

                "features":
                rows[best_index]

            })

    print()
    print("=" * 60)
    print("Prediction Analysis")
    print("=" * 60)
    print()

    print(
        f"Average Match : {round(total_match / total_test,3)}"
    )

    print()

    print("Distribution")
    print("-" * 60)

    for m in range(7):

        print(
            f"{m} match : {statistics[m]}"
        )

    print()

    print("=" * 60)
    print("BEST PREDICTIONS (>=4 MATCH)")
    print("=" * 60)

    if not best_predictions:

        print()
        print("No prediction with >=4 matches.")
        return

    best_predictions.sort(
        key=lambda x: (
            x["matches"],
            x["prediction_score"]
        ),
        reverse=True
    )

    for item in best_predictions:

        print()

        print("-" * 60)

        print(
            f"Draw        : {item['draw_index']}"
        )

        print(
            f"Prediction  : {item['prediction']}"
        )

        print(
            f"Actual      : {item['actual']}"
        )

        print(
            f"Matches     : {item['matches']}"
        )

        print(
            f"RF Score    : {item['prediction_score']}"
        )

        print()

        print("Features")

        for key, value in item["features"].items():

            print(
                f"  {key:<18} {value}"
            )


def main():

    analyze()


if __name__ == "__main__":

    main()