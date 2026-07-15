from core.repository import get_all_draws

from core.scoring import (
    build_frequency_map,
    build_gap_map,
    score_ticket
)

from strategies.hot_strategy import (
    generate_hot_ticket
)

from strategies.cold_strategy import (
    generate_cold_ticket
)

from strategies.hybrid_strategy import (
    generate_hybrid_ticket
)

draws = get_all_draws()

freq_map = build_frequency_map(draws)

gap_map = build_gap_map(draws)

hot = generate_hot_ticket()
cold = generate_cold_ticket()
hybrid = generate_hybrid_ticket()

print("HOT")
print(hot)
print(
    "Score:",
    score_ticket(
        hot,
        freq_map,
        gap_map
    )
)

print()

print("COLD")
print(cold)
print(
    "Score:",
    score_ticket(
        cold,
        freq_map,
        gap_map
    )
)

print()

print("HYBRID")
print(hybrid)
print(
    "Score:",
    score_ticket(
        hybrid,
        freq_map,
        gap_map
    )
)