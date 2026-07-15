from core.repository import (
    get_all_draw_objects
)

from core.backtest import (
    count_matches
)

from strategies.weighted_hybrid_strategy import (
    generate_weighted_hybrid_ticket_from_draws
)

draws = get_all_draw_objects()

configs = [
    (5, 1),
    (4, 2),
    (3, 3),
    (2, 4),
    (1, 5)
]

for hot_count, cold_count in configs:

    total_matches = 0
    tests = 0

    for i in range(10, len(draws)):

        history = [
            draw["numbers"]
            for draw in draws[:i]
        ]

        ticket = (
            generate_weighted_hybrid_ticket_from_draws(
                history,
                hot_count,
                cold_count
            )
        )

        actual_draw = draws[i]

        matches = count_matches(
            ticket,
            actual_draw["numbers"]
        )

        total_matches += matches
        tests += 1

    avg = round(
        total_matches / tests,
        2
    )

    print(
        f"{hot_count} HOT + {cold_count} COLD = {avg}"
    )