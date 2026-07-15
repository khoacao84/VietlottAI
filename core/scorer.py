from core.coverage import (
    weighted_coverage_score
)

from core.features import (
    odd_even,
    low_high,
    consecutive_count,
    ticket_sum
)


def score_ticket(
    ticket,
    pair_counter,
    coverage_weight=1.0,
    odd_even_weight=1.0,
    low_high_weight=1.0,
    consecutive_weight=1.0,
    sum_weight=1.0
):

    score = 0

    #
    # Coverage
    #

    score += (
        weighted_coverage_score(
            ticket,
            pair_counter
        )
        * coverage_weight
    )

    #
    # Odd / Even
    #

    odd, even = odd_even(ticket)

    if (odd, even) == (3, 3):

        score += 10 * odd_even_weight

    elif (odd, even) in [
        (2, 4),
        (4, 2)
    ]:

        score += 8 * odd_even_weight

    #
    # Low / High
    #

    low, high = low_high(ticket)

    if (low, high) == (3, 3):

        score += 10 * low_high_weight

    elif (low, high) in [
        (2, 4),
        (4, 2)
    ]:

        score += 8 * low_high_weight

    #
    # Consecutive
    #

    consecutive = consecutive_count(ticket)

    if consecutive == 0:

        score += 6 * consecutive_weight

    elif consecutive == 1:

        score += 5 * consecutive_weight

    #
    # Sum
    #

    total = ticket_sum(ticket)

    if 120 <= total <= 190:

        score += 8 * sum_weight

    return score