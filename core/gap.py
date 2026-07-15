def calculate_gap(draws):

    gaps = {}

    for number in range(1, 56):

        gap = 0

        for draw in draws:

            if number in draw:
                break

            gap += 1

        gaps[number] = gap

    return gaps