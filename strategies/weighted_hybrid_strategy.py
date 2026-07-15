from strategies.hot_strategy import (
    generate_hot_ticket_from_draws
)

from strategies.cold_strategy import (
    generate_cold_ticket_from_draws
)


def generate_weighted_hybrid_ticket_from_draws(
    draws,
    hot_count,
    cold_count
):

    hot = generate_hot_ticket_from_draws(
        draws
    )

    cold = generate_cold_ticket_from_draws(
        draws
    )

    numbers = []

    numbers.extend(
        hot[:hot_count]
    )

    numbers.extend(
        cold[:cold_count]
    )

    numbers = sorted(
        list(set(numbers))
    )

    return numbers[:6]