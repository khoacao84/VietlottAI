from core.repository import (
    get_all_draws
)

from core.pair import (
    calculate_pairs
)

from core.search import (
    search_best_ticket
)

draws = get_all_draws()

pair_counter = calculate_pairs(
    draws
)

ticket, score = search_best_ticket(
    pair_counter,
    iterations=50000
)

print()

print("BEST TICKET")
print(ticket)

print()

print("SCORE")
print(score)