from collections import defaultdict


def numbers_of(draw):
    """
    Trả về 6 số của một kỳ quay.

    Hỗ trợ cả hai dạng dữ liệu:

    dict:
        {
            "numbers": [...]
        }

    list/tuple:
        [1, 2, 3, 4, 5, 6]
    """

    if isinstance(draw, dict):
        return draw["numbers"]

    return draw


def draw_id_of(draw):
    """
    Trả về draw_id nếu có.

    Nếu dữ liệu chỉ là list thì trả về None.
    """

    if isinstance(draw, dict):
        return draw.get("draw_id")

    return None


def frequency(draws):
    """
    Tần suất xuất hiện của từng số.
    """

    freq = defaultdict(int)

    for draw in draws:

        for number in numbers_of(draw):

            freq[number] += 1

    return dict(freq)


def current_gap(draws):
    """
    Gap hiện tại của từng số.

    Gap = số kỳ kể từ lần xuất hiện gần nhất.
    """

    total = len(draws)

    gap = {
        number: total
        for number in range(1, 56)
    }

    for index, draw in enumerate(draws):

        for number in numbers_of(draw):

            if gap[number] == total:
                gap[number] = index

    return gap


def last_seen(draws):
    """
    draw_id gần nhất của từng số.

    Chỉ hoạt động khi dữ liệu có draw_id.
    """

    seen = {
        number: None
        for number in range(1, 56)
    }

    for draw in draws:

        draw_id = draw_id_of(draw)

        if draw_id is None:
            continue

        for number in numbers_of(draw):

            if seen[number] is None:
                seen[number] = draw_id

    return seen


def frequency_window(draws, window):
    """
    Tần suất trong N kỳ gần nhất.
    """

    freq = defaultdict(int)

    for draw in draws[:window]:

        for number in numbers_of(draw):

            freq[number] += 1

    return dict(freq)


def hot_numbers(draws, window=20):
    """
    Danh sách số nóng.
    """

    freq = frequency_window(draws, window)

    return sorted(
        freq.items(),
        key=lambda item: item[1],
        reverse=True
    )


def cold_numbers(draws, window=20):
    """
    Danh sách số lạnh.
    """

    freq = frequency_window(draws, window)

    result = []

    for number in range(1, 56):

        result.append(
            (
                number,
                freq.get(number, 0)
            )
        )

    return sorted(
        result,
        key=lambda item: item[1]
    )


def average_gap(draws):
    """
    Khoảng cách trung bình giữa các lần xuất hiện của từng số.
    Có tính luôn khoảng cách từ lần xuất hiện cuối cùng tới hiện tại.
    """

    positions = defaultdict(list)

    total = len(draws)

    for index, draw in enumerate(draws):

        for number in numbers_of(draw):

            positions[number].append(index)

    result = {}

    for number in range(1, 56):

        pos = positions[number]

        if not pos:
            result[number] = float(total)
            continue

        gaps = []

        # khoảng cách giữa các lần xuất hiện
        for i in range(1, len(pos)):

            gaps.append(
                pos[i] - pos[i - 1]
            )

        # khoảng cách từ lần cuối đến hiện tại
        gaps.append(
            total - 1 - pos[-1]
        )

        result[number] = (
            sum(gaps) / len(gaps)
        )

    return result

def overdue_ratio(draws):
    """
    current_gap / average_gap
    """

    current = current_gap(draws)

    average = average_gap(draws)

    ratio = {}

    for number in range(1, 56):

        avg = average[number]

        if avg <= 0:
            ratio[number] = 0.0
        else:
            ratio[number] = (
                current[number] / avg
            )

    return ratio