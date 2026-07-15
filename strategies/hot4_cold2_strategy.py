from strategies.hot_strategy import (
    generate_hot_ticket
)

from strategies.cold_strategy import (
    generate_cold_ticket
)


def generate_hot4_cold2_ticket():

    hot = generate_hot_ticket()

    cold = generate_cold_ticket()

    ticket = []

    ticket.extend(hot[:4])

    ticket.extend(cold[:2])

    ticket = sorted(ticket)

    return ticket