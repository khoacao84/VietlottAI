from algorithms.ai_random_forest import benchmark as rf
from algorithms.ai_xgboost import benchmark as xgb


MODELS = [

    {
        "name": "Random Forest AI",
        "benchmark": rf
    },

    {
        "name": "XGBoost AI",
        "benchmark": xgb
    }

]