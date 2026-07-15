from core.downloader import download_draw
from core.parser import parse_single_draw

TEST_IDS = [1, 2, 10, 100, 500, 900, 955]


def main():

    for draw_id in TEST_IDS:

        print("=" * 50)
        print(f"Request ID: {draw_id}")

        try:
            html = download_draw(draw_id)

            draw = parse_single_draw(html)

            print(draw)

        except Exception as ex:
            print("ERROR:", ex)


if __name__ == "__main__":
    main()