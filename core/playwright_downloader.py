from playwright.sync_api import sync_playwright


POWER655_URL = (
    "https://vietlott.vn/vi/trung-thuong/"
    "ket-qua-trung-thuong/winning-number-655"
)


class PlaywrightDownloader:

    def __init__(self):

        self._playwright = None
        self._browser = None
        self._page = None

    def open(self):

        self._playwright = sync_playwright().start()

        self._browser = self._playwright.chromium.launch(
            headless=True
        )

        self._page = self._browser.new_page()

        self._page.goto(
            POWER655_URL,
            wait_until="networkidle",
            timeout=60000
        )

    def html(self):

        return self._page.content()

    def current_table(self):

        return self._page.locator(
            "table"
        ).inner_text()

    def next(self):

        try:

            old_html = self.html()

            self._page.get_by_role(
                "link",
                name="»",
                exact=True
            ).click()

            self._page.wait_for_timeout(1500)

            new_html = self.html()

            return old_html != new_html

        except Exception:

            return False

    def close(self):

        if self._browser:
            self._browser.close()

        if self._playwright:
            self._playwright.stop()

    def __enter__(self):

        self.open()

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):

        self.close()