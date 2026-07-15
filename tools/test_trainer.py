from pathlib import Path

from domain.feature_vector import FeatureVector

from training.dataset_converter import convert
from training.trainer import train


def main():

    Path(
        "storage/models/power655"
    ).mkdir(
        parents=True,
        exist_ok=True
    )

    features = [

        FeatureVector(
            1,
            40,
            2,
            5,
            4,
            1
        ),

        FeatureVector(
            2,
            38,
            1,
            3,
            7,
            0
        ),

        FeatureVector(
            3,
            45,
            4,
            9,
            1,
            1
        ),

        FeatureVector(
            4,
            22,
            0,
            2,
            18,
            0
        )

    ]

    X, y, _ = convert(features)

    train(X, y)


if __name__ == "__main__":
    main()