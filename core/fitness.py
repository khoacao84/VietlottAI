from core.coverage import (
    weighted_coverage_score
)

from core.gap_analysis import (
    calculate_gaps
)


def fitness_score(
    ticket,
    pair_counter,
    draws
):

    coverage = (
        weighted_coverage_score(
            ticket,
            pair_counter
        )
    )

    gaps = dict(
        calculate_gaps(draws)
    )

    gap_score = 0

    for number in ticket:

        gap_score += gaps.get(
            number,
            0
        )

    return (
        coverage +
        gap_score
    )