from core.repository import (
    get_all_draws
)

from core.pair import (
    calculate_pairs
)

from core.coverage import (
    coverage_score,
    weighted_coverage_score
)

draws = get_all_draws()

pair_counter = calculate_pairs(
    draws
)

historical_pairs = set(
    pair_counter.keys()
)

ticket = [
    16, 21, 22,
    29, 39, 53
]

coverage = coverage_score(
    ticket,
    historical_pairs
)

weighted = weighted_coverage_score(
    ticket,
    pair_counter
)

print(
    "Coverage Score:",
    coverage
)

print(
    "Weighted Coverage Score:",
    weighted
)