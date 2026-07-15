def build_last_seen(draws):

    last_seen = {}

    total = len(draws)

    for i, draw in enumerate(draws):

        for n in draw:

            last_seen[n] = total - i

    return last_seen