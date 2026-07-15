def count_matches(ticket, draw):

    return len(
        set(ticket) &
        set(draw)
    )

def average_matches(draws):

    total_matches = 0
    tests = 0

    for i in range(len(draws) - 1):

        current = draws[i]
        next_draw = draws[i + 1]

        matches = count_matches(
            current["numbers"],
            next_draw["numbers"]
        )

        total_matches += matches
        tests += 1

    return round(
        total_matches / tests,
        2
    )