import sys

from core.repository import get_all_draw_objects
from core.ai_search import ai_search
from core.export_predictions import export_predictions


def predict():

    top_k = 5
    iterations = 100000

    if len(sys.argv) >= 3:

        try:
            top_k = max(1, int(sys.argv[2]))
        except ValueError:
            pass

    if len(sys.argv) >= 4:

        try:
            iterations = max(1000, int(sys.argv[3]))
        except ValueError:
            pass

    history = get_all_draw_objects()

    ranking = ai_search(
        history=history,
        iterations=iterations,
        top_k=top_k
    )

    print()
    print("=" * 50)
    print("VIETLOTTAI PREDICTION")
    print("=" * 50)
    print()

    print(f"Candidates : {iterations:,}")
    print(f"Predictions: {top_k}")
    print()

    for index, (ticket, score) in enumerate(ranking, start=1):

        numbers = " ".join(
            f"{n:02d}"
            for n in ticket
        )

        print(f"#{index}")
        print(numbers)
        print(f"Score : {score:.3f}")
        print()

    export_predictions(
        ranking,
        iterations
    )

def main():

    predict()


if __name__ == "__main__":

    main()