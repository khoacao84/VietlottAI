from core.repository import (
    get_latest_draw,
    get_draw_by_id
)

print("LATEST DRAW")
print("----------------")

print(
    get_latest_draw()
)

print()

print("DRAW 1360")
print("----------------")

print(
    get_draw_by_id(1360)
)