from strategies.hot_strategy import (
    generate_hot_ticket
)

from strategies.cold_strategy import (
    generate_cold_ticket
)


def generate_hybrid_ticket():

    hot = generate_hot_ticket()

    cold = generate_cold_ticket()

    numbers = []

    numbers.extend(hot[:3])

    numbers.extend(cold[:3])

    numbers.sort()

    return numbers

def generate_hybrid_ticket_from_draws(draws):

    from strategies.hot_strategy import (
        generate_hot_ticket_from_draws
    )

    from strategies.cold_strategy import (
        generate_cold_ticket_from_draws
    )

    hot = generate_hot_ticket_from_draws(
        draws
    )

    cold = generate_cold_ticket_from_draws(
        draws
    )

    numbers = []

    numbers.extend(hot[:3])

    numbers.extend(cold[:3])

    numbers = sorted(
        list(set(numbers))
    )

    return numbers[:6]