from core.features import (
    ticket_sum,
    odd_even,
    low_high,
    consecutive_count,
)

ticket = [
    4,
    6,
    21,
    22,
    29,
    34
]

print("Ticket:", ticket)

print("Sum:", ticket_sum(ticket))

print("Odd/Even:", odd_even(ticket))

print("Low/High:", low_high(ticket))

print("Consecutive:", consecutive_count(ticket))