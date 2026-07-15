from core.repository import get_all_draws
from core.stats import frequency


def generate_hot_ticket():

    draws = get_all_draws()

    freq = frequency(draws)

    numbers = []

    for number, count in freq.most_common(6):
        numbers.append(number)

    numbers.sort()

    return numbers


def generate_hot_ticket_from_draws(draws):

    freq = frequency(draws)

    numbers = []

    for number, count in freq.most_common(6):
        numbers.append(number)

    numbers.sort()

    return numbers