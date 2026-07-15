from playwright.sync_api import sync_playwright

URL = (
    "https://vietlott.vn/vi/trung-thuong/"
    "ket-qua-trung-thuong/winning-number-655"
)

with sync_playwright() as p:

    browser = p.chromium.launch(headless=False)

    page = browser.new_page()

    page.goto(URL, wait_until="networkidle")

    print("PAGE 1")
    print(page.locator("table").inner_text()[:200])

    page.get_by_role("link", name="»", exact=True).click()
    page.wait_for_timeout(2000)

    print("\nPAGE 2")
    print(page.locator("table").inner_text()[:200])

    print("\n===== PAGINATION =====")

    links = page.locator("ul.pagination a")

    for i in range(links.count()):

        print(i, links.nth(i).inner_text())

    input("\nENTER để thoát...")

    browser.close()