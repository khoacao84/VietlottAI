from core.repository import (
    get_all_draws
)

from core.pair import (
    calculate_pairs
)

from core.fitness import (
    fitness_score
)

draws = get_all_draws()

pair_counter = calculate_pairs(
    draws
)

ticket = [
    16, 21, 22,
    29, 30, 53
]

score = fitness_score(
    ticket,
    pair_counter,
    draws
)

print(
    "Fitness Score:",
    score
)