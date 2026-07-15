from core.repository import (
    get_all_draw_objects
)

from core.backtest import (
    average_matches
)

draws = get_all_draw_objects()

avg = average_matches(draws)

print(
    "Average Matches:",
    avg
)