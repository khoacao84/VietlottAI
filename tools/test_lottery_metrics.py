from training.lottery_metrics import evaluate


probabilities = {

    8: 0.95,
    39: 0.93,
    15: 0.91,
    53: 0.90,
    21: 0.89,
    29: 0.88,
    18: 0.87,
    2: 0.86,
}

# Các số còn lại

for i in range(1, 56):

    probabilities.setdefault(i, 0.01)

winning = [
    8,
    15,
    29,
    33,
    39,
    53,
]

print(

    evaluate(
        probabilities,
        winning,
    )

)