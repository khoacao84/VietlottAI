from core.playwright_downloader import PlaywrightDownloader
from core.parser import parse_draws_page
from core.importer import import_draws


def main():

    print("=" * 60)
    print("IMPORT HISTORY V3")
    print("=" * 60)
    print()

    page = 1
    total_imported = 0

    visited = set()

    with PlaywrightDownloader() as d:

        while True:

            try:

                html = d.html()

                draws = parse_draws_page(html)

                if not draws:

                    print("No draws found.")
                    break

                first = draws[0]["draw_id"]

                if first in visited:

                    print()
                    print("Reached duplicated page.")
                    break

                visited.add(first)

                inserted = import_draws(draws)

                total_imported += inserted

                print(
                    f"Page {page:3d} | "
                    f"First Draw {first} | "
                    f"Draws {len(draws)} | "
                    f"Inserted {inserted}"
                )

                page += 1

                if not d.next():

                    print()
                    print("No next page or page did not change.")
                    break

            except Exception as ex:

                print()
                print(f"ERROR: {ex}")
                break

    print()
    print("=" * 60)
    print("IMPORT COMPLETE")
    print("=" * 60)
    print()

    print(f"Pages visited : {len(visited)}")
    print(f"Inserted      : {total_imported}")


if __name__ == "__main__":
    main()