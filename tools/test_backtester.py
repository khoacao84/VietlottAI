from training.real_dataset_builder import (
    build_real_dataset
)

from training.dataset_converter import (
    dataset_to_dataframe
)

from training.backtester import (
    Backtester
)


def main():

    print("=" * 50)
    print("BACKTEST")
    print("=" * 50)
    print()

    dataset = build_real_dataset()

    df = dataset_to_dataframe(dataset)

    result = Backtester().run(df)

    print(result)


if __name__ == "__main__":
    main()