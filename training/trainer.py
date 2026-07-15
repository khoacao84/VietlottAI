import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
)


MODEL_PATH = "storage/models/power655/latest.pkl"


def train(X, y):

    print()
    print("=" * 60)
    print("TRAINING RANDOM FOREST CLASSIFIER")
    print("=" * 60)
    print()

    # ============================================
    # Time-series split
    # ============================================

    split = int(len(X) * 0.8)

    X_train = X.iloc[:split]
    X_test = X.iloc[split:]

    y_train = y.iloc[:split]
    y_test = y.iloc[split:]

    print(f"Train samples : {len(X_train)}")
    print(f"Test samples  : {len(X_test)}")
    print()

    # ============================================

    model = RandomForestClassifier(
        n_estimators=300,
        random_state=42,
        n_jobs=-1,
    )

    model.fit(
        X_train,
        y_train,
    )

    prediction = model.predict(
        X_test
    )

    probability = model.predict_proba(
        X_test
    )[:, 1]

    print("=" * 60)
    print("MODEL EVALUATION")
    print("=" * 60)
    print()

    print(
        f"Accuracy  : {accuracy_score(y_test, prediction):.4f}"
    )

    print(
        f"Precision : {precision_score(y_test, prediction):.4f}"
    )

    print(
        f"Recall    : {recall_score(y_test, prediction):.4f}"
    )

    print(
        f"F1 Score  : {f1_score(y_test, prediction):.4f}"
    )

    print(
        f"ROC AUC   : {roc_auc_score(y_test, probability):.4f}"
    )

    print()

    print("=" * 60)
    print("CONFUSION MATRIX")
    print("=" * 60)
    print()

    print(
        confusion_matrix(
            y_test,
            prediction
        )
    )

    print()

    print("=" * 60)
    print("FEATURE IMPORTANCE")
    print("=" * 60)
    print()

    importance = sorted(
        zip(
            X.columns,
            model.feature_importances_,
        ),
        key=lambda x: x[1],
        reverse=True,
    )

    for name, value in importance:

        print(
            f"{name:<20} {value:.4f}"
        )

    joblib.dump(
        model,
        MODEL_PATH,
    )

    print()
    print("=" * 60)
    print("MODEL SAVED")
    print("=" * 60)
    print()

    print(MODEL_PATH)

    return model