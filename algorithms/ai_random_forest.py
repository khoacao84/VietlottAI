import random
import joblib
import pandas as pd

from core.history_context import HistoryContext
from core.feature_builder import build_features
from core.repository import get_all_draw_objects
from core.backtest import count_matches
from core.candidate_generator import generate_candidates


MODEL = joblib.load(
    "models/model.pkl"
)

random.seed(42)


def benchmark():

    draws = get_all_draw_objects()

    total = 0
    tests = 0

    for i in range(10, len(draws)):

        history = draws[:i]

        context = HistoryContext(history)

        tickets = generate_candidates(1000)

        rows = []

        for ticket in tickets:

            rows.append(
                build_features(
                    ticket,
                    context
                )
            )

        df = pd.DataFrame(rows)

        prediction = MODEL.predict(df)

        best_index = prediction.argmax()

        matches = count_matches(
            tickets[best_index],
            draws[i]["numbers"]
        )

        total += matches
        tests += 1

    return round(
        total / tests,
        3
    )