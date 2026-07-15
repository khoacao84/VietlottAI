from core.repository import get_all_draw_objects
from core.pair import calculate_pairs
from core.backtest import count_matches
from core.search import search_best_ticket
from core.optimizer import hill_climb


draws = get_all_draw_objects()

weights = (
    1.5,  # Coverage
    2.0,  # OddEven
    1.0,  # LowHigh
    1.0,  # Consecutive
    2.0   # Sum
)

total = 0
tests = 0

for i in range(10, len(draws)):

    history = draws[:i]

    pair_counter = calculate_pairs(
        [d["numbers"] for d in history]
    )

    ticket, _ = search_best_ticket(
        pair_counter,
        iterations=1000,
        coverage_weight=weights[0],
        odd_even_weight=weights[1],
        low_high_weight=weights[2],
        consecutive_weight=weights[3],
        sum_weight=weights[4]
    )

    ticket, _ = hill_climb(
        ticket,
        pair_counter,
        iterations=1000,
        coverage_weight=weights[0],
        odd_even_weight=weights[1],
        low_high_weight=weights[2],
        consecutive_weight=weights[3],
        sum_weight=weights[4]
    )

    matches = count_matches(
        ticket,
        draws[i]["numbers"]
    )

    total += matches
    tests += 1

average = round(total / tests, 3)

print()
print("Weights :", weights)
print("Average :", average)