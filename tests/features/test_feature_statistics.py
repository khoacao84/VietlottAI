from collections import Counter

from core.repository import (
    get_all_draw_objects
)

from core.features import (
    ticket_sum,
    odd_even,
    low_high,
    consecutive_count
)

draws = get_all_draw_objects()

sum_counter = Counter()
odd_even_counter = Counter()
low_high_counter = Counter()
consecutive_counter = Counter()

for draw in draws:

    ticket = draw["numbers"]

    sum_counter[ticket_sum(ticket)] += 1

    odd_even_counter[
        odd_even(ticket)
    ] += 1

    low_high_counter[
        low_high(ticket)
    ] += 1

    consecutive_counter[
        consecutive_count(ticket)
    ] += 1

print("===== ODD / EVEN =====")
for k, v in odd_even_counter.most_common():
    print(k, "->", v)

print()

print("===== LOW / HIGH =====")
for k, v in low_high_counter.most_common():
    print(k, "->", v)

print()

print("===== CONSECUTIVE =====")
for k, v in consecutive_counter.most_common():
    print(k, "->", v)

print()

print("===== SUM =====")
print("Min:", min(sum_counter))
print("Max:", max(sum_counter))

most = sum_counter.most_common(15)

for s, c in most:
    print(s, "->", c)