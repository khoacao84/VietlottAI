from core.repository import (
    get_all_draw_objects
)

from core.pair import (
    calculate_pairs
)

from core.backtest import (
    count_matches
)

from core.dataset import (
    build_row
)

draws = get_all_draw_objects()

history = draws[:-1]

pair_counter = calculate_pairs(
    [
        d["numbers"]
        for d in history
    ]
)

ticket = [
    8,
    16,
    22,
    33,
    38,
    51
]

matches = count_matches(
    ticket,
    draws[-1]["numbers"]
)

row = build_row(
    ticket,
    pair_counter,
    matches
)

for k, v in row.items():

    print(f"{k}: {v}")