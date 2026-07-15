from core.repository import load_draws
from core.draw_features import average_gap

draws = load_draws()

avg = average_gap(draws)

for n in range(1, 11):

    print(
        n,
        round(avg[n], 2)
    )