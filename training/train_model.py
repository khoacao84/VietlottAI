import joblib
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
    r2_score,
)


MODEL_PATH = "models/model.pkl"


def train():

    print()
    print("=" * 50)
    print("TRAINING RANDOM FOREST REGRESSOR")
    print("=" * 50)
    print()

    df = pd.read_csv(
        "models/training_dataset.csv"
    )

    X = df.drop(
        columns=["matches"]
    )

    y = df["matches"]

    # =====================================================
    # Time Series Split (80% train - 20% test)
    # =====================================================

    split = int(len(df) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    print(f"Train samples : {len(X_train)}")
    print(f"Test samples  : {len(X_test)}")
    print()

    # =====================================================

    model = RandomForestRegressor(
        n_estimators=300,
        random_state=42,
        n_jobs=-1,
    )

    model.fit(
        X_train,
        y_train,
    )

    train_prediction = model.predict(X_train)

    prediction = model.predict(X_test)

    train_mae = mean_absolute_error(
        y_train,
        train_prediction,
    )

    test_mae = mean_absolute_error(
        y_test,
        prediction,
    )

    mse = mean_squared_error(
        y_test,
        prediction,
    )

    rmse = root_mean_squared_error(
        y_test,
        prediction,
    )

    r2 = r2_score(
        y_test,
        prediction,
    )

    print("=" * 50)
    print("MODEL EVALUATION")
    print("=" * 50)
    print()

    print(f"Train MAE : {train_mae:.4f}")
    print(f"Test  MAE : {test_mae:.4f}")
    print(f"MSE        : {mse:.4f}")
    print(f"RMSE       : {rmse:.4f}")
    print(f"R²         : {r2:.4f}")

    print()

    importance = sorted(
        zip(
            X.columns,
            model.feature_importances_,
        ),
        key=lambda item: item[1],
        reverse=True,
    )

    print("=" * 50)
    print("FEATURE IMPORTANCE")
    print("=" * 50)
    print()

    for name, value in importance:

        print(
            f"{name:<20} {value:.4f}"
        )

    joblib.dump(
        model,
        MODEL_PATH,
    )

    print()
    print("=" * 50)
    print("MODEL SAVED")
    print("=" * 50)
    print()

    print(MODEL_PATH)

    return model


def main():

    train()


if __name__ == "__main__":

    main()