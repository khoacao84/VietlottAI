from core.repository import get_all_draw_objects

from core.backtest import count_matches

from core.pair import calculate_pairs

from core.search import search_best_ticket

from core.optimizer import hill_climb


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

    ticket, score = search_best_ticket(
        pair_counter,
        iterations=1000
    )

    ticket, score = hill_climb(
        ticket,
        pair_counter,
        iterations=1000
    )

    actual = draws[i]["numbers"]

    matches = count_matches(
        ticket,
        actual
    )

    total_matches += matches
    tests += 1

print()

print(
    "Average Match:",
    round(
        total_matches / tests,
        2
    )
)