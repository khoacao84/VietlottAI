from domain.feature_vector import FeatureVector


def main():

    feature = FeatureVector(
        number=8,
        frequency_all=54,
        frequency_last_10=3,
        frequency_last_30=8,
        current_gap=4,
        target=1
    )

    print(feature)

    print()

    print(feature.number)
    print(feature.frequency_last_30)


if __name__ == "__main__":
    main()