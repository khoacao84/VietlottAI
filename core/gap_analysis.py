def calculate_gaps(draws):

    last_seen = {}

    for index, draw in enumerate(draws):

        for number in draw:

            if number not in last_seen:

                last_seen[number] = index

    gaps = []

    for number in range(1, 56):

        gap = last_seen.get(
            number,
            len(draws)
        )

        gaps.append(
            (number, gap)
        )

    gaps.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return gaps