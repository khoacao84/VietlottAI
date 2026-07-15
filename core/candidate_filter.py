def filter_candidates(candidates):

    result = []

    for ticket in candidates:

        s = sum(ticket)

        if s < 90 or s > 210:
            continue

        odd = sum(n % 2 for n in ticket)

        if odd not in (2, 3, 4):
            continue

        low = sum(n <= 28 for n in ticket)

        if low not in (2, 3, 4):
            continue

        consecutive = 0

        for i in range(5):

            if ticket[i + 1] == ticket[i] + 1:
                consecutive += 1

        if consecutive > 2:
            continue

        result.append(ticket)

    return result