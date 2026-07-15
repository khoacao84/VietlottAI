from itertools import combinations


def pair_coverage(ticket):

    return set(
        combinations(
            sorted(ticket),
            2
        )
    )


def coverage_score(
    ticket,
    historical_pairs
):

    pairs = pair_coverage(
        ticket
    )

    score = 0

    for pair in pairs:

        if pair in historical_pairs:

            score += 1

    return score

def weighted_coverage_score(
    ticket,
    pair_counter
):

    score = 0

    pairs = pair_coverage(ticket)

    for pair in pairs:

        score += pair_counter.get(
            pair,
            0
        )

    return score