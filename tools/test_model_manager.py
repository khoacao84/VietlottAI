from core.model_manager import (
    metadata,
    latest_trained_draw,
    needs_retrain,
)


def main():

    print("=" * 40)
    print("MODEL MANAGER TEST")
    print("=" * 40)

    print("\nMetadata:")
    print(metadata())

    print("\nLatest trained draw:")
    print(latest_trained_draw())

    print("\nNeeds retrain (1367):")
    print(needs_retrain(1367))


if __name__ == "__main__":
    main()