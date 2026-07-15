from collections import defaultdict

from core.repository import get_all_draw_objects

from core.backtest import count_matches

from core.features import odd_even

draws = get_all_draw_objects()

groups = defaultdict(list)

for i in range(len(draws) - 1):

    current = draws[i]

    next_draw = draws[i + 1]

    pattern = odd_even(
        current["numbers"]
    )

    matches = count_matches(
        current["numbers"],
        next_draw["numbers"]
    )

    groups[pattern].append(matches)

print()

print("ODD / EVEN CORRELATION")

print()

for pattern, values in sorted(groups.items()):

    average = sum(values) / len(values)

    print(
        pattern,
        "Count:",
        len(values),
        "Average:",
        round(average, 3)
    )