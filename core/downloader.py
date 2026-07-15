from playwright.sync_api import sync_playwright


POWER655_URL = (
    "https://vietlott.vn/vi/trung-thuong/"
    "ket-qua-trung-thuong/winning-number-655"
)


DRAW_URL = (
    "https://vietlott.vn/vi/trung-thuong/"
    "ket-qua-trung-thuong/655?id={:05d}"
)


def _download(url: str) -> str:
    """
    Download một trang bằng Playwright.
    """

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=True
        )

        page = browser.new_page()

        page.goto(
            url,
            wait_until="networkidle",
            timeout=60000
        )

        html = page.content()

        browser.close()

        return html


def download_page(page: int = 0):
    """
    Trả về HTML trang danh sách kết quả.

    Tham số page được giữ lại để tương thích
    với code cũ.
    """

    return _download(
        POWER655_URL
    )


def download_power655():
    """
    Alias cho download_page().
    """

    return download_page()


def download_draw(draw_id: int):
    """
    Trả về HTML trang chi tiết của một kỳ quay.
    """

    return _download(
        DRAW_URL.format(draw_id)
    )