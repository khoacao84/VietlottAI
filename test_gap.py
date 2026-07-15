from core.repository import get_all_draws
from core.gap_analysis import calculate_gaps

draws = get_all_draws()

gaps = calculate_gaps(draws)

for number, gap in gaps[:20]:
    print(
        f"{number:02d} -> {gap}"
    )