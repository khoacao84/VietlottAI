import random

from core.coverage import (
    weighted_coverage_score
)

from core.pair import (
    calculate_pairs
)

from core.repository import (
    get_all_draws
)


def generate_best_ticket(
    iterations=10000
):

    draws = get_all_draws()

    pair_counter = calculate_pairs(
        draws
    )

    best_ticket = None
    best_score = -1

    for _ in range(iterations):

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

    return (
        best_ticket,
        best_score
    )