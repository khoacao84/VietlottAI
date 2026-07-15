from benchmark.benchmark import run
from benchmark.benchmark import leaderboard
from algorithms.ai_xgboost import benchmark as ai_xgb
from algorithms.ai_extra_trees import benchmark as ai_et
from algorithms.ai_random_forest import benchmark as ai_rf
from algorithms.ai_gradient_boosting import benchmark as ai_gb


def main():

    results = []

    results.append(

        run(
            "Random Forest AI",
            ai_rf
        )
    )

    results.append(
        run(
            "XGBoost AI",
            ai_xgb
        )
    )

    results.append(
        run(
            "Extra Trees",
            ai_et
        )
    )

    results.append(
        run(
            "Gradient Boosting",
            ai_gb
        )
    )

    leaderboard(results)


if __name__ == "__main__":

    main()