from core.downloader import (
    download_power655,
    download_draw,
)
from core.parser import (
    parse_single_draw,
    get_latest_draw_ids,
)
from core.importer import import_draws
from core.repository import latest_draw_id


def main():

    print()
    print("=" * 50)
    print("VIETLOTTAI UPDATE DATABASE")
    print("=" * 50)
    print()

    latest = latest_draw_id()

    print(f"Latest draw in database : {latest}")
    print()

    print("Loading latest draws...")

    homepage = download_power655()

    draw_ids = get_latest_draw_ids(homepage)

    total_inserted = 0

    for draw_id in draw_ids:

        if draw_id <= latest:

            print(f"Reached existing draw #{draw_id}")
            break

        print(f"Downloading draw #{draw_id}...")

        html = download_draw(draw_id)

        draw = parse_single_draw(html)

        inserted = import_draws([draw])

        total_inserted += inserted

        print(f"Inserted {inserted}")
        print()

    print()
    print("=" * 50)
    print("UPDATE COMPLETE")
    print("=" * 50)
    print()

    print(f"New draws : {total_inserted}")
    print()


if __name__ == "__main__":
    main()