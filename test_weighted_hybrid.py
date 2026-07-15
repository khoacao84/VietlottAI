from core.repository import (
    get_all_draws
)

from strategies.weighted_hybrid_strategy import (
    generate_weighted_hybrid_ticket_from_draws
)

draws = get_all_draws()

ticket = (
    generate_weighted_hybrid_ticket_from_draws(
        draws,
        4,
        2
    )
)

print(ticket)