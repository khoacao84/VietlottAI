from core.repository import (
    get_all_draw_objects
)

from core.backtest import (
    count_matches
)

draws = get_all_draw_objects()

current = draws[-2]
next_draw = draws[-1]

ticket = current["numbers"]

matches = count_matches(
    ticket,
    next_draw["numbers"]
)

print(
    "Current:",
    current["draw_id"]
)

print(
    "Next:",
    next_draw["draw_id"]
)

print(
    "Matches:",
    matches
)