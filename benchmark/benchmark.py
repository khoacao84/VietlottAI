import csv
import time
from datetime import datetime
from pathlib import Path


HISTORY_FILE = Path("experiments/history.csv")


def save_history(results):

    HISTORY_FILE.parent.mkdir(exist_ok=True)

    new_file = not HISTORY_FILE.exists()

    with HISTORY_FILE.open(
        "a",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.writer(f)

        if new_file:

            writer.writerow([
                "datetime",
                "model",
                "average_match",
                "elapsed_sec"
            ])

        now = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        for name, score, elapsed in results:

            writer.writerow([
                now,
                name,
                round(score, 3),
                round(elapsed, 2)
            ])


def run(name, func):

    print()
    print("=" * 50)
    print(name)
    print("=" * 50)

    start = time.perf_counter()

    average = func()

    elapsed = time.perf_counter() - start

    print()
    print(f"Average Match : {average:.3f}")
    print(f"Elapsed Time  : {elapsed:.2f} sec")

    return (
        name,
        average,
        elapsed
    )


def leaderboard(results):

    print()
    print("=" * 50)
    print("LEADERBOARD")
    print("=" * 50)

    results.sort(
        key=lambda x: x[1],
        reverse=True
    )

    for i, (name, score, elapsed) in enumerate(results, 1):

        print(
            f"{i:2}. {name:25} {score:.3f}   ({elapsed:.2f}s)"
        )

    save_history(results)

    print()
    print(
        f"History saved -> {HISTORY_FILE}"
    )