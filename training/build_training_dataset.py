import random
from collections import defaultdict

import pandas as pd

from core.backtest import count_matches
from core.dataset import build_row
from core.history_context import HistoryContext
from core.repository import get_all_draw_objects


ROWS_PER_DRAW = 5000

LIMIT = {
    4: 30,
    3: 50,
    2: 70,
    1: 30,
    0: 20
}


def build_dataset():

    draws = get_all_draw_objects()

    dataset = []

    for i in range(10, len(draws)):

        history = draws[:i]
        context = HistoryContext(history)

        actual = draws[i]["numbers"]

        groups = defaultdict(list)

        for _ in range(ROWS_PER_DRAW):

            ticket = sorted(
                random.sample(range(1, 56), 6)
            )

            matches = count_matches(
                ticket,
                actual
            )

            row = build_row(
                ticket,
                context,
                matches
            )

            key = min(matches, 4)

            groups[key].append(row)

        for key in LIMIT:

            random.shuffle(groups[key])

            dataset.extend(
                groups[key][:LIMIT[key]]
            )

    df = pd.DataFrame(dataset)

    print(df.head())
    print()

    print("Rows:", len(df))
    print()

    print(
        df["matches"].value_counts().sort_index()
    )

    from config import TRAINING_DATASET

    df.to_csv(
        TRAINING_DATASET,
        index=False
    )

    print()
    print("Saved models/training_dataset.csv")


def main():

    build_dataset()


if __name__ == "__main__":

    main()