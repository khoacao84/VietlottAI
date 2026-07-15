from core.repository import get_all_draw_objects

from core.backtest import count_matches

from core.pair import calculate_pairs

from core.search import search_best_ticket


draws = get_all_draw_objects()

total_matches = 0
tests = 0


for i in range(10, len(draws)):

    history = draws[:i]

    history_numbers = [
        draw["numbers"]
        for draw in history
    ]

    pair_counter = calculate_pairs(
        history_numbers
    )

    ticket, score = search_best_ticket(
        pair_counter,
        iterations=5000
    )

    actual_draw = draws[i]

    matches = count_matches(
        ticket,
        actual_draw["numbers"]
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