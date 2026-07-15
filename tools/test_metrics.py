from training.metrics import evaluate

y_true = [1,0,1,0,1,0,0,0]

y_pred = [1,0,0,0,1,1,0,0]

m = evaluate(
    y_true,
    y_pred
)

print(m)