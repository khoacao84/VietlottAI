from core.repository import get_all_draw_objects
from core.pair import calculate_pairs
from core.backtest import count_matches
from core.search import search_best_ticket
from core.optimizer import hill_climb


VALUES = [
    0.5,
    1.0,
    1.5,
    2.0
]


draws = get_all_draw_objects()


def evaluate(weights):

    total = 0
    tests = 0

    start = max(
        10,
        len(draws) - 100
    )

    for i in range(start, len(draws)):

        history = draws[:i]

        pair_counter = calculate_pairs(
            [
                d["numbers"]
                for d in history
            ]
        )

        ticket, _ = search_best_ticket(
            pair_counter,
            iterations=500,
            coverage_weight=weights[0],
            odd_even_weight=weights[1],
            low_high_weight=weights[2],
            consecutive_weight=weights[3],
            sum_weight=weights[4]
        )

        ticket, _ = hill_climb(
            ticket,
            pair_counter,
            iterations=500,
            coverage_weight=weights[0],
            odd_even_weight=weights[1],
            low_high_weight=weights[2],
            consecutive_weight=weights[3],
            sum_weight=weights[4]
        )

        matches = count_matches(
            ticket,
            draws[i]["numbers"]
        )

        total += matches
        tests += 1

    return round(
        total / tests,
        3
    )


weights = [
    1.0,
    1.0,
    1.0,
    1.0,
    1.0
]


names = [
    "Coverage",
    "OddEven",
    "LowHigh",
    "Consecutive",
    "Sum"
]


for index in range(5):

    best_value = weights[index]

    best_score = -1

    print()

    print(
        "====",
        names[index],
        "===="
    )

    for value in VALUES:

        trial = weights.copy()

        trial[index] = value

        score = evaluate(
            trial
        )

        print(
            value,
            "->",
            score
        )

        if score > best_score:

            best_score = score

            best_value = value

    weights[index] = best_value

    print()

    print(
        "BEST",
        names[index],
        "=",
        best_value
    )

    print(
        "Average =",
        best_score
    )


print()

print("=" * 40)

print("FINAL")

print(weights)