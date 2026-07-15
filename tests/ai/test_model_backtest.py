import random
import joblib
import pandas as pd


random.seed(42)

from core.repository import get_all_draw_objects
from core.pair import calculate_pairs
from core.backtest import count_matches
from core.coverage import weighted_coverage_score
from core.features import (
    odd_even,
    low_high,
    consecutive_count,
    ticket_sum
)

MODEL = joblib.load("model.pkl")

draws = get_all_draw_objects()

total_matches = 0
tests = 0

for i in range(10, len(draws)):

    history = draws[:i]

    pair_counter = calculate_pairs(
        [
            d["numbers"]
            for d in history
        ]
    )

    tickets = []
    rows = []

    for _ in range(1000):

        ticket = sorted(
            random.sample(
                range(1, 56),
                6
            )
        )

        odd, even = odd_even(ticket)
        low, high = low_high(ticket)

        rows.append(
            build_features(
                ticket,
                pair_counter,
                frequency
            )
        )

        tickets.append(ticket)

    df = pd.DataFrame(rows)

    prediction = MODEL.predict(df)

    best_index = prediction.argmax()

    best_ticket = tickets[best_index]

    matches = count_matches(
        best_ticket,
        draws[i]["numbers"]
    )

    total_matches += matches
    tests += 1

print()

print(
    "Average Match:",
    round(
        total_matches / tests,
        3
    )
)