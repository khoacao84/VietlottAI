from training.trainer import train
from training.dataset_converter import convert
from training.dataset_builder import build_dataset


def evaluate(draws):
    """
    Build dataset + train model.

    Trả về model.
    """

    dataset = build_dataset(draws)

    X, y, _ = convert(dataset)

    model = train(X, y)

    return model