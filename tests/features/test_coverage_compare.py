from core.repository import (
    get_all_draws
)

from core.pair import (
    calculate_pairs
)

from core.coverage import (
    weighted_coverage_score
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

pair_counter = calculate_pairs(
    draws
)

tickets = {
    "HOT": generate_hot_ticket(),
    "COLD": generate_cold_ticket(),
    "HYBRID": generate_hybrid_ticket()
}

for name, ticket in tickets.items():

    score = weighted_coverage_score(
        ticket,
        pair_counter
    )

    print(
        name,
        ticket,
        score
    )