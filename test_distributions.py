from core.repository import get_all_draws
from core.distributions import (
    odd_even_history,
    sum_distribution,
    decade_distribution
)

draws = get_all_draws()

result = odd_even_history(draws)

for pattern, count in result.most_common():
    print(
        pattern,
        "->",
        count
    )
    
print()
print("SUM DISTRIBUTION")
print("-" * 30)

sums = sum_distribution(draws)

for rng, count in sums.most_common():
    print(
        rng,
        "->",
        count
    )

print()
print("DECADE DISTRIBUTION")
print("-" * 30)

decades = decade_distribution(draws)

for group, count in decades.items():

    print(
        group,
        "->",
        count
    )