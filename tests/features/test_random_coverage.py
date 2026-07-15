import random

from core.repository import (
    get_all_draws
)

from core.pair import (
    calculate_pairs
)

from core.coverage import (
    weighted_coverage_score
)

draws = get_all_draws()

pair_counter = calculate_pairs(
    draws
)

best_ticket = None
best_score = -1

for _ in range(1000):

    ticket = sorted(
        random.sample(
            range(1, 56),
            6
        )
    )

    score = weighted_coverage_score(
        ticket,
        pair_counter
    )

    if score > best_score:

        best_score = score
        best_ticket = ticket

print(
    "Best Ticket:",
    best_ticket
)

print(
    "Best Score:",
    best_score
)