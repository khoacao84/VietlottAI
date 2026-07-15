from core.playwright_downloader import (
    PlaywrightDownloader
)


with PlaywrightDownloader() as d:

    print("=" * 50)
    print("PAGE 1")
    print("=" * 50)

    print(d.current_table())

    print()

    ok = d.next()

    print("NEXT:", ok)

    print()

    print("=" * 50)
    print("PAGE 2")
    print("=" * 50)

    print(d.current_table())