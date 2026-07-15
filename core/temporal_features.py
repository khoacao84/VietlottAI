def build_last_seen(draws):
    """
    Trả về gap hiện tại của từng số.

    Ví dụ:

        0 = vừa xuất hiện kỳ gần nhất
        1 = cách 1 kỳ
        5 = cách 5 kỳ
    """

    total = len(draws)

    gap = {
        number: total
        for number in range(1, 56)
    }

    # duyệt từ kỳ mới nhất về cũ nhất
    for distance, draw in enumerate(reversed(draws)):

        for number in draw:

            if gap[number] == total:
                gap[number] = distance

    return gap


def average_gap(ticket, last_seen):
    """
    Gap trung bình của bộ số.
    """

    gaps = [
        last_seen.get(n, len(last_seen))
        for n in ticket
    ]

    return sum(gaps) / len(gaps)


def max_gap(ticket, last_seen):
    """
    Gap lớn nhất của bộ số.
    """

    return max(
        last_seen.get(n, len(last_seen))
        for n in ticket
    )


def min_gap(ticket, last_seen):
    """
    Gap nhỏ nhất của bộ số.
    """

    return min(
        last_seen.get(n, len(last_seen))
        for n in ticket
    )