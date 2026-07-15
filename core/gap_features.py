def average_gap(ticket, last_seen):

    gaps = []

    for n in ticket:

        gaps.append(
            last_seen.get(n, 0)
        )

    return sum(gaps) / len(gaps)


def max_gap(ticket, last_seen):

    return max(
        last_seen.get(n, 0)
        for n in ticket
    )


def min_gap(ticket, last_seen):

    return min(
        last_seen.get(n, 0)
        for n in ticket
    )