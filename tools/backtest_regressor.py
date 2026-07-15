from core.repository import get_all_draw_objects

from core.ai_search import ai_search


def hit_count(ticket, winning):

    return len(set(ticket) & set(winning))


def run():

    draws = get_all_draw_objects()

    history_window = 100

    tested = 0

    total_hit = 0

    best_hit = 0

    worst_hit = 6

    print("=" * 60)
    print("BACKTEST REGRESSOR")
    print("=" * 60)
    print()

    # chỉ test 100 kỳ gần nhất
    start = max(history_window, len(draws) - 100)

    for index in range(start, len(draws)):

        history = draws[:index]

        actual = draws[index]["numbers"]

        ranking = ai_search(
            history=history,
            iterations=100000,
            top_k=1
        )

        ticket, score = ranking[0]

        hit = hit_count(ticket, actual)

        tested += 1
        total_hit += hit

        best_hit = max(best_hit, hit)
        worst_hit = min(worst_hit, hit)

        print(
            f"Draw {draws[index]['draw_id']:5d} | "
            f"Hit={hit} | "
            f"Score={score:.3f}"
        )

    print()
    print("=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print()

    print(f"Draws tested : {tested}")
    print(f"Average hit  : {total_hit/tested:.2f}")
    print(f"Best hit     : {best_hit}")
    print(f"Worst hit    : {worst_hit}")

    return {
        "draws_tested": tested,
        "average_hit": total_hit / tested,
        "best_hit": best_hit,
        "worst_hit": worst_hit,
    }


def main():

    run()


if __name__ == "__main__":

    main()