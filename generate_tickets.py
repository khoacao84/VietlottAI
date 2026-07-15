from strategies.hot_strategy import generate_hot_ticket
from strategies.cold_strategy import generate_cold_ticket
from strategies.hybrid_strategy import generate_hybrid_ticket

print("=" * 40)
print("VIETLOTTAI TICKETS")
print("=" * 40)

print()

print("HOT")
ticket = generate_hot_ticket()

print(
    " ".join(
        f"{n:02d}"
        for n in ticket
    )
)

print()

print("COLD")
print(generate_cold_ticket())

print()

print("HYBRID")
print(generate_hybrid_ticket())