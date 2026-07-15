from collections import Counter

from core.features import (
    odd_even,
    low_high,
    consecutive_count,
)


def build_probability(draws):

    odd_even_counter = Counter()
    low_high_counter = Counter()
    consecutive_counter = Counter()

    total = len(draws)

    for draw in draws:

        ticket = draw["numbers"]

        odd_even_counter[
            odd_even(ticket)
        ] += 1

        low_high_counter[
            low_high(ticket)
        ] += 1

        consecutive_counter[
            consecutive_count(ticket)
        ] += 1

    return {

        "odd_even": {

            k: v / total

            for k, v in odd_even_counter.items()

        },

        "low_high": {

            k: v / total

            for k, v in low_high_counter.items()

        },

        "consecutive": {

            k: v / total

            for k, v in consecutive_counter.items()

        }

    }