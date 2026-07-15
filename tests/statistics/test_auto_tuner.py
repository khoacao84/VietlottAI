from itertools import product

from core.repository import get_all_draw_objects
from core.backtest import count_matches
from core.pair import calculate_pairs
from core.search import search_best_ticket
from core.optimizer import hill_climb
from core.scorer import score_ticket


WEIGHTS = [
    0.5,
    1.0,
    1.5,
    2.0
]


draws = get_all_draw_objects()

best = None

best_average = -1


for (
    coverage_weight,
    odd_even_weight,
    low_high_weight,
    consecutive_weight,
    sum_weight
) in product(
    WEIGHTS,
    repeat=5
):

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

        ticket, _ = search_best_ticket(
            pair_counter,
            iterations=500
        )

        ticket, _ = hill_climb(
            ticket,
            pair_counter,
            iterations=500
        )

        actual = draws[i]["numbers"]

        matches = count_matches(
            ticket,
            actual
        )

        total_matches += matches
        tests += 1

    average = total_matches / tests

    if average > best_average:

        best_average = average

        best = (
            coverage_weight,
            odd_even_weight,
            low_high_weight,
            consecutive_weight,
            sum_weight
        )

        print()

        print("NEW BEST")

        print(best)

        print(round(best_average, 3))
    