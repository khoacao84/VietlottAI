from core.repository import get_all_draws

from strategies.cold_strategy import (
    generate_cold_ticket_from_draws
)

draws = get_all_draws()

history = draws[:20]

ticket = generate_cold_ticket_from_draws(
    history
)

print(ticket)