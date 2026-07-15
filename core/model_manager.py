import json
from datetime import datetime
from pathlib import Path
import shutil


MODEL_DIR = Path("models")
HISTORY_DIR = MODEL_DIR / "history"

LATEST_MODEL = MODEL_DIR / "latest.pkl"
METADATA_FILE = MODEL_DIR / "metadata.json"


def initialize():

    MODEL_DIR.mkdir(exist_ok=True)
    HISTORY_DIR.mkdir(exist_ok=True)


def metadata():

    initialize()

    if not METADATA_FILE.exists():

        return {
            "version": "2.2.0",
            "trained_draw": 0,
            "trained_at": None,
            "model_file": None
        }

    with open(
        METADATA_FILE,
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def save_metadata(data):

    initialize()

    with open(
        METADATA_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )


def latest_trained_draw():

    return metadata()["trained_draw"]


def needs_retrain(current_draw):

    return current_draw > latest_trained_draw()


def register_model(model_path, draw_id):

    initialize()

    model_path = Path(model_path)

    history_file = HISTORY_DIR / f"model_{draw_id}.pkl"

    shutil.copy2(
        model_path,
        history_file
    )

    shutil.copy2(
        model_path,
        LATEST_MODEL
    )

    save_metadata(
        {
            "version": "2.2.0",
            "trained_draw": draw_id,
            "trained_at": datetime.now().isoformat(
                timespec="seconds"
            ),
            "model_file": str(history_file)
        }
    )


def latest_model():

    initialize()

    if not LATEST_MODEL.exists():
        return None

    return LATEST_MODEL