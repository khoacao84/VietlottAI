from collections import Counter
from itertools import combinations


def calculate_triples(draws):

    triples = Counter()

    for draw in draws:

        for triple in combinations(
            sorted(draw),
            3
        ):
            triples[triple] += 1

    return triples