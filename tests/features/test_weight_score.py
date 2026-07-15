from core.repository import get_all_draws

from core.pair import calculate_pairs

from core.scorer import score_ticket


draws = get_all_draws()

pair_counter = calculate_pairs(draws)

ticket = [7, 21, 26, 29, 34, 41]

print("Default")

print(
    score_ticket(
        ticket,
        pair_counter
    )
)

print()

print("Coverage x0.5")

print(
    score_ticket(
        ticket,
        pair_counter,
        coverage_weight=0.5
    )
)

print()

print("Coverage x2")

print(
    score_ticket(
        ticket,
        pair_counter,
        coverage_weight=2.0
    )
)