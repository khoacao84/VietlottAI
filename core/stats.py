from collections import Counter


def number_frequency(draws):

    counter = Counter()

    for draw in draws:
        counter.update(draw)

    return counter