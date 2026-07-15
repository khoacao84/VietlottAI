from core.repository import count_draws

print("=" * 40)
print("DATABASE SUMMARY")
print("=" * 40)

print(
    "Total Draws:",
    count_draws()
)