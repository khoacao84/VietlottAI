from core.stats import frequency
from core.gap_analysis import calculate_gaps


def build_frequency_map(draws):

    freq = frequency(draws)

    return dict(freq)


def build_gap_map(draws):

    gaps = calculate_gaps(draws)

    return {
        number: gap
        for number, gap in gaps
    }


def score_ticket(ticket, freq_map, gap_map):

    score = 0

    for n in ticket:

        score += freq_map.get(n, 0)

        score += gap_map.get(n, 0) * 0.2

    return round(score, 2)