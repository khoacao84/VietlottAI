import random




def random_ticket():
    return sorted(random.sample(range(1, 56), 6))


def is_good_ticket(ticket):

    total = sum(ticket)

    if total < 90 or total > 210:
        return False

    odd = sum(n % 2 for n in ticket)

    if odd not in (2, 3, 4):
        return False

    low = sum(n <= 28 for n in ticket)

    if low not in (2, 3, 4):
        return False

    consecutive = sum(
        1
        for i in range(5)
        if ticket[i + 1] == ticket[i] + 1
    )

    if consecutive > 2:
        return False

    return True


def generate_candidates(count=1000):

    tickets = []
    seen = set()

    while len(tickets) < count:

        ticket = random_ticket()

        key = tuple(ticket)

        if key in seen:
            continue

        if not is_good_ticket(ticket):
            continue

        seen.add(key)
        tickets.append(ticket)

    return tickets