from core.repository import get_all_draws
from core.gap_analysis import (
    calculate_gaps
)


def generate_cold_ticket():

    draws = get_all_draws()

    gaps = calculate_gaps(draws)

    numbers = []

    for number, gap in gaps[:6]:

        numbers.append(number)

    numbers.sort()

    return numbers

def generate_cold_ticket_from_draws(draws):

    gaps = calculate_gaps(draws)

    numbers = []

    for number, gap in gaps[:6]:

        numbers.append(number)

    numbers.sort()

    return numbers