import csv
import sys

from research.registry import EXPERIMENTS


def run(name):

    experiment = EXPERIMENTS[name]

    print()

    print("=" * 60)

    print("RUN EXPERIMENT")

    print("=" * 60)

    print()

    print("Name       :", experiment.name)

    print("Description:", experiment.description)

    print()

    #
    # TODO
    #
    # Build dataset
    # Train
    # Evaluate
    # Backtest
    #

    with open(
        "research/results.csv",
        "a",
        newline=""
    ) as f:

        writer = csv.writer(f)

        writer.writerow([

            experiment.name,

            "",

            "",

            "",

            "",

            "",

            "",

        ])

    print()

    print("Experiment finished.")


def main():

    if len(sys.argv) < 2:

        print()

        print("Usage:")

        print()

        print("python -m research.runner baseline")

        return

    run(sys.argv[1])


if __name__ == "__main__":

    main()