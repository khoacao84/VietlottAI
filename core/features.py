def ticket_sum(ticket):

    return sum(ticket)


def odd_even(ticket):

    odd = sum(
        1 for n in ticket
        if n % 2
    )

    even = len(ticket) - odd

    return odd, even


def low_high(ticket):

    low = sum(
        1 for n in ticket
        if n <= 27
    )

    high = len(ticket) - low

    return low, high


def consecutive_count(ticket):

    ticket = sorted(ticket)

    count = 0

    for i in range(len(ticket) - 1):

        if ticket[i + 1] - ticket[i] == 1:

            count += 1

    return count