import subprocess
import sys
import time
from pathlib import Path


DATASET = Path("models/training_dataset.csv")
MODEL = Path("models/model.pkl")


def run_step(title, command):

    print()
    print("=" * 60)
    print(title)
    print("=" * 60)

    start = time.perf_counter()

    result = subprocess.run(command)

    elapsed = time.perf_counter() - start

    if result.returncode != 0:
        raise RuntimeError(f"FAILED: {title}")

    print()
    print(f"Completed in {elapsed:.2f} sec")


def main():

    python = sys.executable

    if DATASET.exists():

        print()
        print("=" * 60)
        print("DATASET")
        print("=" * 60)
        print("Using existing models/training_dataset.csv")

    else:

        run_step(
            "BUILD DATASET",
            [python, "run.py", "dataset"]
        )

    if MODEL.exists():

        print()
        print("=" * 60)
        print("MODEL")
        print("=" * 60)
        print("Using existing models/model.pkl")

    else:

        run_step(
            "TRAIN RANDOM FOREST",
            [python, "run.py", "train"]
        )

    run_step(
        "BENCHMARK",
        [python, "run.py", "benchmark"]
    )

    print()
    print("=" * 60)
    print("EXPERIMENT COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()