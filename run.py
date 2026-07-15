import sys


def run_update():
    from tools.update_database import main

    main()


def run_predict():
    from training.predict_model import main

    main()
    print("\nPrediction completed successfully.")


def run_benchmark():
    from benchmark.benchmark_result import main

    main()


def run_analysis():
    from analysis.prediction_analysis import main

    main()


COMMANDS = {
    "1": ("Update Database", run_update),
    "2": ("Predict", run_predict),
    "3": ("Benchmark", run_benchmark),
    "4": ("Analysis", run_analysis),
}


def show_menu():

    print()
    print("=" * 50)
    print("        VIETLOTTAI v2.2.0-dev")
    print("=" * 50)
    print()

    for key, (title, _) in COMMANDS.items():
        print(f"{key}. {title}")

    print("0. Exit")
    print()


def menu():

    while True:

        show_menu()

        choice = input("Select: ").strip()

        if choice == "0":
            print("Bye!")
            return

        command = COMMANDS.get(choice)

        if command is None:
            print("\nInvalid selection.\n")
            continue

        print()

        try:
            command[1]()
        except Exception as e:
            print(f"\nERROR:\n{e}")

        input("\nPress ENTER to continue...")


def main():

    if len(sys.argv) > 1:

        cmd = sys.argv[1].lower()

        aliases = {
            "update": run_update,
            "predict": run_predict,
            "benchmark": run_benchmark,
            "analysis": run_analysis,
        }

        action = aliases.get(cmd)

        if action is None:
            print("Unknown command.")
            return

        action()
        return

    menu()


if __name__ == "__main__":
    main()