import random

from core.scorer import (
    score_ticket
)


def random_ticket():

    return sorted(
        random.sample(
            range(1, 56),
            6
        )
    )


def search_best_ticket(
    pair_counter,
    iterations=10000,
    coverage_weight=1.0,
    odd_even_weight=1.0,
    low_high_weight=1.0,
    consecutive_weight=1.0,
    sum_weight=1.0
):

    best_ticket = None
    best_score = -1

    for _ in range(iterations):

        ticket = random_ticket()

        score = score_ticket(
            ticket,
            pair_counter,
            coverage_weight,
            odd_even_weight,
            low_high_weight,
            consecutive_weight,
            sum_weight
        )

        if score > best_score:

            best_score = score
            best_ticket = ticket

    return (
        best_ticket,
        best_score
    )