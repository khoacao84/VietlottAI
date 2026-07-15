from core.browser import download_power655


def main():

    html = download_power655()

    print(len(html))

    with open(
        "browser.html",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(html)

    print("Done")


if __name__ == "__main__":
    main()