from core.downloader import download_draw
from core.parser import parse_single_draw
from core.importer import import_draws
from core.repository import draw_exists


LATEST_DRAW = 1367


def main():

    print("=" * 60)
    print("IMPORT FULL HISTORY")
    print("=" * 60)
    print()

    inserted = 0
    skipped = 0
    failed = 0

    for draw_id in range(1, LATEST_DRAW + 1):

        if draw_exists(draw_id):
            skipped += 1
            continue

        try:

            html = download_draw(draw_id)

            draw = parse_single_draw(html)

            import_draws([draw])

            inserted += 1

        except Exception as ex:

            failed += 1

            print(f"[{draw_id:04d}] ERROR : {ex}")

        if draw_id % 50 == 0 or draw_id == LATEST_DRAW:

            print(
                f"[{draw_id:04d}] "
                f"Inserted={inserted} "
                f"Skipped={skipped} "
                f"Failed={failed}"
            )

    print()
    print("=" * 60)
    print("IMPORT COMPLETE")
    print("=" * 60)
    print()

    print(f"Inserted : {inserted}")
    print(f"Skipped  : {skipped}")
    print(f"Failed   : {failed}")


if __name__ == "__main__":
    main()