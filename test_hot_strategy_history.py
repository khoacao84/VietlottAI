from core.repository import get_all_draws

from strategies.hot_strategy import (
    generate_hot_ticket_from_draws
)

draws = get_all_draws()

history = draws[:20]

ticket = generate_hot_ticket_from_draws(
    history
)

print(ticket)