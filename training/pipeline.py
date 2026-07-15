from tools.train_power655 import run as train_classifier
from training.train_model import train as train_regressor
from tools.backtest_regressor import run as backtest


def run():

    print()
    print("=" * 60)
    print("VIETLOTTAI PIPELINE")
    print("=" * 60)

    print()
    print("[1/3] Train Classifier")
    classifier = train_classifier()

    print()
    print("[2/3] Train Regressor")
    regressor = train_regressor()

    print()
    print("[3/3] Backtest")
    result = backtest()

    print()
    print("=" * 60)
    print("PIPELINE COMPLETED")
    print("=" * 60)

    return {
        "classifier": classifier,
        "regressor": regressor,
        "backtest": result,
    }


def main():

    run()


if __name__ == "__main__":

    main()