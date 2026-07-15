from core.repository import get_all_draw_objects_desc
from core.draw_features import *


def main():

    draws = get_all_draw_objects_desc()

    print("=" * 50)
    print("DRAW FEATURES")
    print("=" * 50)

    freq = frequency(draws)
    gap = current_gap(draws)

    print("\nFrequency")

    for n in range(1, 11):
        print(n, freq.get(n, 0))

    print("\nGap")

    for n in range(1, 11):
        print(n, gap[n])

    print("\nTop 10 Hot")

    for item in hot_numbers(draws, 30)[:10]:
        print(item)

    print("\nTop 10 Cold")

    for item in cold_numbers(draws, 30)[:10]:
        print(item)


if __name__ == "__main__":
    main()