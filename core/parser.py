from bs4 import BeautifulSoup
from datetime import datetime
import re


def parse_html(html):

    return BeautifulSoup(
        html,
        "html.parser"
    )


def parse_draw_row(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    cells = soup.find_all("td")

    raw_date = cells[0].get_text(strip=True)

    draw_date = datetime.strptime(
        raw_date,
        "%d/%m/%Y"
    ).strftime(
        "%Y-%m-%d"
    )

    draw_id = int(
        cells[1].get_text(strip=True)
    )

    balls = soup.select(
        "span.bong_tron"
    )

    values = [
        int(ball.get_text(strip=True))
        for ball in balls
    ]

    return {
        "draw_date": draw_date,
        "draw_id": draw_id,
        "numbers": values[:6],
        "special": values[6]
    }


def parse_draws_page(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    rows = soup.select(
        "tbody tr"
    )

    results = []

    for row in rows:

        try:

            results.append(
                parse_draw_row(str(row))
            )

        except Exception:
            pass

    return results


def get_latest_draw_ids(html):
    """
    Lấy danh sách các kỳ đã mở thưởng.

    Chỉ đọc từ bảng kết quả (<tbody>),
    không đọc từ combobox vì combobox có thể
    chứa cả kỳ chưa quay.
    """

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    ids = []

    rows = soup.select(
        "tbody tr"
    )

    for row in rows:

        cols = row.find_all("td")

        if len(cols) < 2:
            continue

        try:

            draw_id = int(
                cols[1].get_text(strip=True)
            )

            ids.append(draw_id)

        except ValueError:
            continue

    return ids


def parse_single_draw(html):

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    h5 = soup.find("h5")

    if h5 is None:
        raise ValueError(
            "Không tìm thấy thông tin kỳ quay."
        )

    text = h5.get_text(
        " ",
        strip=True
    )

    m = re.search(
        r"#(\d+).*?(\d{2}/\d{2}/\d{4})",
        text
    )

    if m is None:
        raise ValueError(
            "Không đọc được kỳ quay."
        )

    draw_id = int(
        m.group(1)
    )

    draw_date = datetime.strptime(
        m.group(2),
        "%d/%m/%Y"
    ).strftime(
        "%Y-%m-%d"
    )

    balls = soup.select(
        ".day_so_ket_qua_v2 span.bong_tron"
    )

    values = [
        int(ball.get_text(strip=True))
        for ball in balls
    ]

    if len(values) != 7:
        raise ValueError(
            "Không đọc đủ 7 số."
        )

    return {
        "draw_id": draw_id,
        "draw_date": draw_date,
        "numbers": values[:6],
        "special": values[6]
    }