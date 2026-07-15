from core.playwright_downloader import (
    PlaywrightDownloader
)

with PlaywrightDownloader() as d:

    print()

    print("Page :", d.page_number())

    print("Draw :", d.first_draw_id())

    print()

    d.next()

    print("Page :", d.page_number())

    print("Draw :", d.first_draw_id())