from core.gap_analysis import calculate_gaps
from core.repository import (
    get_all_draws,
    get_latest_draw,
    get_all_draw_objects
)
from core.stats import frequency
from core.pair import calculate_pairs
from core.statistics import (
    odd_even_distribution,
    sum_analysis
)

def generate_report():

    draws = get_all_draws()
    latest_draw = get_latest_draw()
    odd_even = odd_even_distribution(
    latest_draw["numbers"]
)
    sum_stats = sum_analysis(
    latest_draw["numbers"]
)

    freq = frequency(draws)

    pairs = calculate_pairs(draws)
    gaps = calculate_gaps(draws)

    print("=" * 50)

    print("VIETLOTTAI REPORT")

    print("=" * 50)

    print()

    print("Total Draws:", len(draws))
    all_draws = get_all_draw_objects()

    print(
        "Date Range :",
        all_draws[-1]["draw_date"],
        "->",
        all_draws[0]["draw_date"]
    )

    print()
    

    print()
    print("Latest Draw")

    print("-" * 30)

    print(
        "Draw ID :",
        latest_draw["draw_id"]
    )

    print(
        "Date    :",
        latest_draw["draw_date"]
    )

    numbers_text = " ".join(
        f"{n:02d}"
        for n in latest_draw["numbers"]
    )

    special_text = f"{latest_draw['special']:02d}"

    print(
        "Numbers :",
        f"{numbers_text} | {special_text}"
    )

    print()
    print("Odd / Even Analysis")

    print("-" * 30)

    print(
        "Odd  :",
        odd_even["odd"]
    )

    print(
        "Even :",
        odd_even["even"]
    )

    print()
    print("Sum Analysis")

    print("-" * 30)

    print(
        "Total Sum :",
        sum_stats["sum"]
    )

    print(
        "Average   :",
        sum_stats["average"]
    )

    print()

    print("Top 20 Numbers")

    for number, count in freq.most_common(20):
        print(f"{number:02d} -> {count}")

    print()

    print("Top 20 Pairs")

    for pair, count in pairs.most_common(20):
        print(pair, "->", count)
    print()

    print("Top 10 Gap Numbers")

    print("-" * 30)

    for number, gap in gaps[:10]:

        print(
            f"{number:02d} -> {gap}"
        )