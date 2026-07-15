def odd_even_distribution(numbers):

    odd = 0
    even = 0

    for n in numbers:

        if n % 2 == 0:
            even += 1
        else:
            odd += 1

    return {
        "odd": odd,
        "even": even
    }
def sum_analysis(numbers):

    total = sum(numbers)

    average = total / len(numbers)

    return {
        "sum": total,
        "average": round(average, 2)
    }