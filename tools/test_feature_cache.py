from core.repository import (
    get_all_draw_objects_desc
)

from training.feature_cache import (
    FeatureCache
)


def main():

    draws = get_all_draw_objects_desc()

    cache = FeatureCache(draws)

    print()

    print("=" * 50)
    print("FEATURE CACHE")
    print("=" * 50)

    print()

    for number in range(1, 11):

        print(
            cache.feature_vector(number)
        )


if __name__ == "__main__":
    main()