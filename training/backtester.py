from dataclasses import dataclass

from training.dataset_converter import (
    dataframe_to_xy
)

from core.model_manager import (
    ModelManager
)


@dataclass
class BacktestResult:

    train_samples: int

    test_samples: int

    predictions: list

    probabilities: list


class Backtester:

    def __init__(self, model=None):

        self.model = model or ModelManager()

    def run(self, dataframe):

        X, y = dataframe_to_xy(dataframe)

        split = int(len(X) * 0.8)

        X_train = X.iloc[:split]
        y_train = y.iloc[:split]

        X_test = X.iloc[split:]
        y_test = y.iloc[split:]

        self.model.train(X_train, y_train)

        predictions = self.model.predict(X_test)

        probabilities = self.model.predict_proba(X_test)

        return BacktestResult(
            train_samples=len(X_train),
            test_samples=len(X_test),
            predictions=list(predictions),
            probabilities=list(probabilities)
        )