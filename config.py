from pathlib import Path
import sys

# ==========================================================
# Project Paths
# ==========================================================

if getattr(sys, "frozen", False):
    ROOT_DIR = Path(sys._MEIPASS)
else:
    ROOT_DIR = Path(__file__).resolve().parent

DATA_DIR = ROOT_DIR / "data"
MODELS_DIR = ROOT_DIR / "models"
REPORTS_DIR = ROOT_DIR / "reports"
EXPERIMENTS_DIR = ROOT_DIR / "experiments"

# ==========================================================
# Dataset
# ==========================================================

TRAINING_DATASET = MODELS_DIR / "training_dataset.csv"

# ==========================================================
# Models
# ==========================================================

RF_MODEL = MODELS_DIR / "model.pkl"

XGB_MODEL = MODELS_DIR / "xgboost.pkl"

ET_MODEL = MODELS_DIR / "extra_trees.pkl"

GB_MODEL = MODELS_DIR / "gradient_model.pkl"

# ==========================================================
# Random
# ==========================================================

RANDOM_SEED = 42

# ==========================================================
# Training
# ==========================================================

TRAIN_START_DRAW = 10

ROWS_PER_DRAW = 5000

# ==========================================================
# Prediction
# ==========================================================

CANDIDATE_COUNT = 1000