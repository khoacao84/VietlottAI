from core.repository import get_all_draws

from core.pair import calculate_pairs

from core.optimizer import beam_search


draws = get_all_draws()

pair_counter = calculate_pairs(draws)

ticket, score = beam_search(
    pair_counter
)

print(ticket)
print(score)