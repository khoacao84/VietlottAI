from collections import Counter
from itertools import combinations


def calculate_pairs(draws):

    pairs = Counter()

    for draw in draws:

        for pair in combinations(sorted(draw), 2):
            pairs[pair] += 1

    return pairs