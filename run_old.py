import sys


def main():

    if len(sys.argv) < 2:

        print("Usage:")
        print("  python run.py dataset")
        print("  python run.py train")
        print("  python run.py benchmark")
        print("  python run.py predict")
        print("  python run.py experiment")
        return

    command = sys.argv[1].lower()

    if command == "dataset":

        from training.build_training_dataset import main
        main()

    elif command == "train":

        from training.train_model import main
        main()

    elif command == "search":

        from training.hyperparameter_search import main

        main()

    elif command == "benchmark":

        from benchmark.benchmark_result import main
        main()

    elif command == "predict":

        from training.predict_model import main
        main()

    elif command == "experiment":

        from training.experiment import main
        main()

    elif command == "analysis":

        from analysis.prediction_analysis import main

        main()

    elif command == "stats":

        from analysis.feature_statistics import main

        main()

    else:

        print(f"Unknown command: {command}")


if __name__ == "__main__":

    main()