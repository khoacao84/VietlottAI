from core.repository import (
    get_all_draws
)

from core.pair import (
    calculate_pairs
)

from core.scorer import (
    score_ticket
)

draws = get_all_draws()

pair_counter = calculate_pairs(
    draws
)

ticket = [
    4,
    6,
    21,
    22,
    29,
    34
]

print(ticket)

print(
    score_ticket(
        ticket,
        pair_counter
    )
)