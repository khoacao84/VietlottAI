from core.repository import (
    get_all_draw_objects
)

from training.dataset_builder import (
    build_dataset
)


def main():

    draws = get_all_draw_objects()

    print()

    print("=" * 50)
    print("BUILD REAL DATASET")
    print("=" * 50)

    dataset = build_dataset(draws)

    print()

    print("Samples :", len(dataset))

    positive = sum(
        f.target
        for f in dataset
    )

    negative = len(dataset) - positive

    print("Positive :", positive)
    print("Negative :", negative)

    print()

    print("First sample")

    print(dataset[0])


if __name__ == "__main__":
    main()