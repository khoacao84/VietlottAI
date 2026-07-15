from core.repository import get_all_draw_objects

from training.dataset_builder import build_dataset
from training.dataset_converter import convert
from training.trainer import train


def run():

    print("=" * 50)
    print("TRAIN POWER655")
    print("=" * 50)
    print()

    draws = get_all_draw_objects()

    print(f"Draws : {len(draws)}")

    dataset = build_dataset(draws)

    print(f"Samples : {len(dataset)}")

    X, y, df = convert(dataset)

    model = train(X, y)

    return model


def main():

    run()


if __name__ == "__main__":

    main()