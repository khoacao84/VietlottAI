import random
import pandas as pd

from xgboost import XGBRegressor

from config import TRAINING_DATASET

from core.history_context import HistoryContext
from core.feature_builder import build_features
from core.repository import get_all_draw_objects
from core.backtest import count_matches

random.seed(42)


def benchmark():

    draws = get_all_draw_objects()

    # Train XGBoost từ dataset hiện tại
    from config import TRAINING_DATASET

    df_train = pd.read_csv(TRAINING_DATASET)

    X = df_train.drop(columns=["matches"])
    y = df_train["matches"]

    model = XGBRegressor(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X, y)

    total = 0
    tests = 0

    for i in range(10, len(draws)):

        history = draws[:i]

        context = HistoryContext(history)

        tickets = []
        rows = []

        for _ in range(1000):

            ticket = sorted(
                random.sample(range(1, 56), 6)
            )

            rows.append(
                build_features(ticket, context)
            )

            tickets.append(ticket)

        df = pd.DataFrame(rows)

        prediction = model.predict(df)

        best = prediction.argmax()

        matches = count_matches(
            tickets[best],
            draws[i]["numbers"]
        )

        total += matches
        tests += 1

    return round(total / tests, 3)