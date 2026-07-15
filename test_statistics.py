from core.statistics import (
    odd_even_distribution,
    sum_analysis
)

numbers = [
    3, 12, 18,
    29, 41, 55
]

print("ODD EVEN")
print(
    odd_even_distribution(numbers)
)

print()

print("SUM ANALYSIS")
print(
    sum_analysis(numbers)
)