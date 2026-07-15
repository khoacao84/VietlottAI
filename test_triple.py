from core.repository import get_all_draws

from core.triple import (
    calculate_triples
)

draws = get_all_draws()

triples = calculate_triples(
    draws
)

for triple, count in triples.most_common(20):

    print(
        triple,
        "->",
        count
    )