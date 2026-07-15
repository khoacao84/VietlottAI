from core.repository import (
    get_all_draw_objects_desc,
)

from training.dataset_builder import (
    build_feature_vector,
)


def main():

    draws = get_all_draw_objects_desc()

    print("=" * 50)
    print("FEATURE VECTOR")
    print("=" * 50)

    print()

    for number in range(1, 11):

        feature = build_feature_vector(
            draws,
            number
        )

        print(feature)


if __name__ == "__main__":
    main()