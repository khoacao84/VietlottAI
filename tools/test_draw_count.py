from core.repository import get_all_draw_objects


def main():

    draws = get_all_draw_objects()

    print("Total draws:", len(draws))
    print("First draw:", draws[0]["draw_id"])
    print("Last draw :", draws[-1]["draw_id"])


if __name__ == "__main__":
    main()