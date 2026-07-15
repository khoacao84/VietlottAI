from itertools import product

from core.repository import get_all_draw_objects
from core.pair import calculate_pairs
from core.backtest import count_matches
from core.search import search_best_ticket
from core.optimizer import hill_climb


WEIGHTS = [
    0.5,
    1.0,
    1.5,
    2.0
]

draws = get_all_draw_objects()

best_average = -1
best_weights = None

for weights in product(WEIGHTS, repeat=5):

    (
        coverage_weight,
        odd_even_weight,
        low_high_weight,
        consecutive_weight,
        sum_weight
    ) = weights

    total_matches = 0
    tests = 0

    # chỉ test 100 kỳ gần nhất để tăng tốc
    start = max(10, len(draws) - 100)

    for i in range(start, len(draws)):

        history = draws[:i]

        pair_counter = calculate_pairs(
            [
                d["numbers"]
                for d in history
            ]
        )

        ticket, _ = search_best_ticket(
            pair_counter,
            iterations=500,
            coverage_weight=coverage_weight,
            odd_even_weight=odd_even_weight,
            low_high_weight=low_high_weight,
            consecutive_weight=consecutive_weight,
            sum_weight=sum_weight
        )

        ticket, _ = hill_climb(
            ticket,
            pair_counter,
            iterations=500,
            coverage_weight=coverage_weight,
            odd_even_weight=odd_even_weight,
            low_high_weight=low_high_weight,
            consecutive_weight=consecutive_weight,
            sum_weight=sum_weight
        )

        matches = count_matches(
            ticket,
            draws[i]["numbers"]
        )

        total_matches += matches
        tests += 1

    average = total_matches / tests

    if average > best_average:

        best_average = average
        best_weights = weights

        print("--------------------------------")
        print("NEW BEST")
        print("Weights :", weights)
        print("Average :", round(best_average, 3))

print()
print("========== FINAL ==========")
print(best_weights)
print(round(best_average, 3))