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

results = []

for _ in range(10000):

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

    results.append(
        (score, ticket)
    )

results.sort(
    reverse=True
)

print("TOP 10 TICKETS")
print("-" * 40)

for score, ticket in results[:10]:

    print(
        score,
        ticket
    )