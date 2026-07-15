from core.repository import (
    get_all_draw_objects
)

from core.probability import (
    build_probability
)

draws = get_all_draw_objects()

prob = build_probability(draws)

print()

print("ODD / EVEN")

for k, v in sorted(

    prob["odd_even"].items(),

    key=lambda x: x[1],

    reverse=True

):

    print(

        k,

        round(v, 3)

    )

print()

print("LOW / HIGH")

for k, v in sorted(

    prob["low_high"].items(),

    key=lambda x: x[1],

    reverse=True

):

    print(

        k,

        round(v, 3)

    )

print()

print("CONSECUTIVE")

for k, v in sorted(

    prob["consecutive"].items(),

    key=lambda x: x[1],

    reverse=True

):

    print(

        k,

        round(v, 3)

    )