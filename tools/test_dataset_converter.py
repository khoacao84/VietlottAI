from domain.feature_vector import FeatureVector

from training.dataset_converter import convert


def main():

    features = [

        FeatureVector(
            number=1,
            frequency_all=40,
            frequency_last_10=2,
            frequency_last_30=5,
            current_gap=4,
            target=1
        ),

        FeatureVector(
            number=2,
            frequency_all=38,
            frequency_last_10=1,
            frequency_last_30=3,
            current_gap=7,
            target=0
        )

    ]

    X, y, df = convert(features)

    print("=" * 50)
    print("DATAFRAME")
    print("=" * 50)

    print(df)

    print()

    print("=" * 50)
    print("X")
    print("=" * 50)

    print(X)

    print()

    print("=" * 50)
    print("y")
    print("=" * 50)

    print(y)
    

if __name__ == "__main__":
    main()