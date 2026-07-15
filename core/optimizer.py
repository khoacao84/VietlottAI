import random

from core.scorer import score_ticket


def mutate(ticket):

    ticket = ticket.copy()

    index = random.randrange(6)

    available = list(
        set(range(1, 56)) - set(ticket)
    )

    ticket[index] = random.choice(
        available
    )

    ticket.sort()

    return ticket


def hill_climb(
    ticket,
    pair_counter,
    iterations=1000,
    coverage_weight=1.0,
    odd_even_weight=1.0,
    low_high_weight=1.0,
    consecutive_weight=1.0,
    sum_weight=1.0
):

    best = ticket

    best_score = score_ticket(
        best,
        pair_counter,
        coverage_weight,
        odd_even_weight,
        low_high_weight,
        consecutive_weight,
        sum_weight
    )

    for _ in range(iterations):

        candidate = mutate(best)

        score = score_ticket(
            candidate,
            pair_counter,
            coverage_weight,
            odd_even_weight,
            low_high_weight,
            consecutive_weight,
            sum_weight
        )

        if score > best_score:

            best = candidate
            best_score = score

    return best, best_score


def beam_search(
    pair_counter,
    beam_width=10,
    iterations=30,
    coverage_weight=1.0,
    odd_even_weight=1.0,
    low_high_weight=1.0,
    consecutive_weight=1.0,
    sum_weight=1.0
):

    population = []

    for _ in range(beam_width):

        ticket = sorted(
            random.sample(range(1, 56), 6)
        )

        score = score_ticket(
            ticket,
            pair_counter,
            coverage_weight,
            odd_even_weight,
            low_high_weight,
            consecutive_weight,
            sum_weight
        )

        population.append((ticket, score))

    for _ in range(iterations):

        candidates = []

        for ticket, _ in population:

            for _ in range(10):

                child = mutate(ticket)

                child_score = score_ticket(
                    child,
                    pair_counter,
                    coverage_weight,
                    odd_even_weight,
                    low_high_weight,
                    consecutive_weight,
                    sum_weight
                )

                candidates.append(
                    (child, child_score)
                )

        candidates.sort(
            key=lambda x: x[1],
            reverse=True
        )

        population = candidates[:beam_width]

    return population[0]


def crossover(parent1, parent2):

    child = list(
        set(parent1[:3] + parent2[3:])
    )

    while len(child) < 6:

        n = random.randint(1, 55)

        if n not in child:

            child.append(n)

    child.sort()

    return child[:6]


def random_population(size=20):

    return [
        sorted(
            random.sample(range(1, 56), 6)
        )
        for _ in range(size)
    ]


def genetic_search(
    pair_counter,
    population_size=20,
    generations=50,
    coverage_weight=1.0,
    odd_even_weight=1.0,
    low_high_weight=1.0,
    consecutive_weight=1.0,
    sum_weight=1.0
):

    population = random_population(
        population_size
    )

    for _ in range(generations):

        scored = []

        for ticket in population:

            score = score_ticket(
                ticket,
                pair_counter,
                coverage_weight,
                odd_even_weight,
                low_high_weight,
                consecutive_weight,
                sum_weight
            )

            scored.append(
                (ticket, score)
            )

        scored.sort(
            key=lambda x: x[1],
            reverse=True
        )

        elites = [
            ticket
            for ticket, _ in scored[:5]
        ]

        new_population = elites.copy()

        while len(new_population) < population_size:

            p1 = random.choice(elites)
            p2 = random.choice(elites)

            child = crossover(
                p1,
                p2
            )

            child = mutate(child)

            new_population.append(child)

        population = new_population

    scored = []

    for ticket in population:

        scored.append(
            (
                ticket,
                score_ticket(
                    ticket,
                    pair_counter,
                    coverage_weight,
                    odd_even_weight,
                    low_high_weight,
                    consecutive_weight,
                    sum_weight
                )
            )
        )

    scored.sort(
        key=lambda x: x[1],
        reverse=True
    )

    return scored[0]