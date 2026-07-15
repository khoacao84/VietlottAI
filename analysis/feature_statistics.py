from collections import defaultdict

import pandas as pd


def summarize(series):

    return {
        "mean": round(series.mean(), 3),
        "median": round(series.median(), 3),
        "min": round(series.min(), 3),
        "max": round(series.max(), 3),
        "std": round(series.std(), 3)
    }


def print_summary(title, stats):

    print()
    print("=" * 60)
    print(title)
    print("=" * 60)

    for k, v in stats.items():
        print(f"{k:<10}: {v}")


def main():

    df = pd.read_csv("models/training_dataset.csv")

    feature_columns = [
        c for c in df.columns
        if c != "matches"
    ]

    print()
    print("=" * 60)
    print("GLOBAL FEATURE STATISTICS")
    print("=" * 60)

    for feature in feature_columns:

        print_summary(
            feature,
            summarize(df[feature])
        )

    print()
    print("=" * 60)
    print("FEATURES BY MATCH GROUP")
    print("=" * 60)

    groups = {
        "0-1 Match": df[df.matches <= 1],
        "2 Match": df[df.matches == 2],
        "3 Match": df[df.matches == 3],
        "4+ Match": df[df.matches >= 4]
    }

    important = [
        "coverage",
        "sum",
        "avg_gap",
        "min_gap",
        "max_gap",
        "hot_score",
        "cold_score",
        "entropy"
    ]

    for name, group in groups.items():

        print()
        print("-" * 60)
        print(name)
        print("-" * 60)

        if len(group) == 0:
            print("No samples")
            continue

        for feature in important:

            print(
                f"{feature:<15}"
                f"{group[feature].mean():>10.3f}"
            )

    print()
    print("=" * 60)
    print("CORRELATION WITH MATCHES")
    print("=" * 60)

    corr = (
        df.corr(numeric_only=True)["matches"]
        .drop("matches")
        .sort_values(ascending=False)
    )

    print(corr)


if __name__ == "__main__":

    main()

    print()
    print("=" * 60)
    print("TOP FEATURE IMPORTANCE")
    print("=" * 60)

    import joblib

    model = joblib.load("models/model.pkl")

    importance = sorted(
        zip(
            model.feature_names_in_,
            model.feature_importances_
        ),
        key=lambda x: x[1],
        reverse=True
    )

    for name, score in importance:

        print(
            f"{name:<20} {score:.4f}"
        )