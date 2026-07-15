from strategies.hot_strategy import generate_hot_ticket
from strategies.cold_strategy import generate_cold_ticket
from core.pair import calculate_pairs

from core.stats import frequency
from core.gap import calculate_gap


from core.repository import (
    get_all_draws
)

draws = get_all_draws()

freq = frequency(draws)

print("\nTOP NUMBERS")
print("-" * 30)

for number, count in freq.most_common():
    print(f"{number:02d} -> {count}")

print("\nTOP GAP NUMBERS")
print("-" * 30)

gaps = calculate_gap(draws)

sorted_gaps = sorted(
    gaps.items(),
    key=lambda x: x[1],
    reverse=True
)

for number, gap in sorted_gaps[:20]:
    print(f"{number:02d} -> {gap}")

print("\nTOP PAIRS")
print("-" * 30)

pairs = calculate_pairs(draws)

for pair, count in pairs.most_common(20):
    print(f"{pair} -> {count}")

print("\nHOT TICKET")
print("-" * 30)

hot_ticket = generate_hot_ticket(draws)

print(hot_ticket)

print("\nCOLD TICKET")
print("-" * 30)

cold_ticket = generate_cold_ticket(draws)

print(cold_ticket)