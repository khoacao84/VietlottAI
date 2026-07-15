from core.repository import get_all_draws

from strategies.hybrid_strategy import (
    generate_hybrid_ticket_from_draws
)

draws = get_all_draws()

history = draws[:20]

ticket = generate_hybrid_ticket_from_draws(
    history
)

print(ticket)