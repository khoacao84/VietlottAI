from core.backtest import count_matches

ticket = [
    16, 21, 22, 29, 39, 53
]

draw = [
    21, 22, 30, 40, 50, 53
]

print(
    count_matches(
        ticket,
        draw
    )
)