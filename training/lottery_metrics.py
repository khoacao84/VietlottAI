from dataclasses import dataclass


@dataclass
class LotteryMetrics:

    top6_hit: int
    top10_hit: int
    top15_hit: int


def top_k_hit(probabilities, winning_numbers, k):

    ranking = sorted(
        probabilities.items(),
        key=lambda x: x[1],
        reverse=True,
    )

    selected = {
        number
        for number, _ in ranking[:k]
    }

    winning = set(winning_numbers)

    return len(selected & winning)


def evaluate(probabilities, winning_numbers):

    return LotteryMetrics(

        top6_hit=top_k_hit(
            probabilities,
            winning_numbers,
            6,
        ),

        top10_hit=top_k_hit(
            probabilities,
            winning_numbers,
            10,
        ),

        top15_hit=top_k_hit(
            probabilities,
            winning_numbers,
            15,
        ),
    )