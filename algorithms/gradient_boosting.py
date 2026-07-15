import joblib
import pandas as pd

from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error


def train():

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

    model = GradientBoostingRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=3,
        random_state=42
    )

    model.fit(
        X_train,
        y_train
    )

    prediction = model.predict(
        X_test
    )

    print(
        "MAE:",
        round(
            mean_absolute_error(
                y_test,
                prediction
            ),
            3
        )
    )

    joblib.dump(
        model,
        "gradient_model.pkl"
    )

if __name__ == "__main__":
    train()