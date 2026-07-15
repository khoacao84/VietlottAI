import itertools
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split


def main():

    df = pd.read_csv(
        "models/training_dataset.csv"
    )

    X = df.drop(
        columns=["matches"]
    )

    y = df["matches"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    search_space = {

        "n_estimators": [200, 300, 500],

        "max_depth": [
            None,
            10,
            15
        ],

        "min_samples_leaf": [
            1,
            2,
            4
        ],

        "max_features": [
            "sqrt",
            None
        ]
    }

    results = []

    for values in itertools.product(

        search_space["n_estimators"],
        search_space["max_depth"],
        search_space["min_samples_leaf"],
        search_space["max_features"]

    ):

        trees, depth, leaf, feature = values

        model = RandomForestRegressor(

            n_estimators=trees,
            max_depth=depth,
            min_samples_leaf=leaf,
            max_features=feature,
            random_state=42,
            n_jobs=-1

        )

        model.fit(
            X_train,
            y_train
        )

        prediction = model.predict(
            X_test
        )

        mae = mean_absolute_error(
            y_test,
            prediction
        )

        results.append({

            "mae": mae,
            "trees": trees,
            "depth": depth,
            "leaf": leaf,
            "feature": feature

        })

    results = sorted(
        results,
        key=lambda x: x["mae"]
    )

    print()
    print("=" * 60)
    print("TOP 10 RANDOM FOREST")
    print("=" * 60)

    for row in results[:10]:

        print(

            f"MAE={row['mae']:.4f}"

            f" trees={row['trees']}"

            f" depth={row['depth']}"

            f" leaf={row['leaf']}"

            f" feature={row['feature']}"

        )


if __name__ == "__main__":

    main()