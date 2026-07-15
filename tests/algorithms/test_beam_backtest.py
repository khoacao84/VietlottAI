from core.repository import get_all_draw_objects

from core.backtest import count_matches

from core.pair import calculate_pairs

from core.optimizer import beam_search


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

    ticket, score = beam_search(
        pair_counter,
        beam_width=10,
        iterations=20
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