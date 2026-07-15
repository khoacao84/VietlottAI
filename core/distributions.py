from collections import Counter


def odd_even_history(draws):

    counter = Counter()

    for draw in draws:

        odd = 0
        even = 0

        for number in draw:

            if number % 2 == 0:
                even += 1
            else:
                odd += 1

        key = f"{odd}-{even}"

        counter[key] += 1

    return counter

def sum_distribution(draws):

    counter = Counter()

    for draw in draws:

        total = sum(draw)

        start = (total // 20) * 20
        end = start + 19

        key = f"{start}-{end}"

        counter[key] += 1

    return counter

def decade_distribution(draws):

    counter = Counter()

    for draw in draws:

        for number in draw:

            if number <= 10:
                counter["01-10"] += 1

            elif number <= 20:
                counter["11-20"] += 1

            elif number <= 30:
                counter["21-30"] += 1

            elif number <= 40:
                counter["31-40"] += 1

            elif number <= 50:
                counter["41-50"] += 1

            else:
                counter["51-55"] += 1

    return counter