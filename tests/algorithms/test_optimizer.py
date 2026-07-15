from core.repository import get_all_draws

from core.pair import calculate_pairs

from core.search import search_best_ticket

from core.optimizer import hill_climb


draws = get_all_draws()

pair_counter = calculate_pairs(
    draws
)

ticket, score = search_best_ticket(
    pair_counter,
    iterations=5000
)

print()

print("SEARCH")

print(ticket)

print(score)

print()

ticket, score = hill_climb(
    ticket,
    pair_counter,
    iterations=5000
)

print("OPTIMIZED")

print(ticket)

print(score)