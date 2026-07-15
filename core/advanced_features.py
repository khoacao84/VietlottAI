from collections import Counter


def hot_score(ticket, frequency):

    score = 0

    for n in ticket:

        score += frequency.get(n, 0)

    return score


def cold_score(ticket, frequency):

    score = 0

    for n in ticket:

        score -= frequency.get(n, 0)

    return score


def prime_count(ticket):

    primes = {
        2,3,5,7,11,13,17,19,
        23,29,31,37,41,43,47,53
    }

    return sum(
        1
        for n in ticket
        if n in primes
    )


def fibonacci_count(ticket):

    fib = {
        1,2,3,5,8,13,21,34,55
    }

    return sum(
        1
        for n in ticket
        if n in fib
    )


def last_digit_entropy(ticket):

    digits = [
        n % 10
        for n in ticket
    ]

    return len(
        set(digits)
    )