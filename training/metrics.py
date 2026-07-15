from dataclasses import dataclass

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)


@dataclass
class Metrics:

    accuracy: float
    precision: float
    recall: float
    f1: float


def evaluate(y_true, y_pred):

    return Metrics(

        accuracy=accuracy_score(
            y_true,
            y_pred
        ),

        precision=precision_score(
            y_true,
            y_pred,
            zero_division=0
        ),

        recall=recall_score(
            y_true,
            y_pred,
            zero_division=0
        ),

        f1=f1_score(
            y_true,
            y_pred,
            zero_division=0
        ),
    )