from core.repository import (
    get_all_draw_objects
)

from core.backtest import (
    count_matches
)

from strategies.hybrid_strategy import (
    generate_hybrid_ticket_from_draws
)

draws = get_all_draw_objects()

total_matches = 0
tests = 0

for i in range(10, len(draws)):

    history = [
        draw["numbers"]
        for draw in draws[:i]
    ]

    ticket = generate_hybrid_ticket_from_draws(
        history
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