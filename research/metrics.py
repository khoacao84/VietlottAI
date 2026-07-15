from dataclasses import dataclass


@dataclass(slots=True)
class Metrics:

    accuracy: float

    precision: float

    recall: float

    f1: float

    roc_auc: float

    average_hit: float

    best_hit: int