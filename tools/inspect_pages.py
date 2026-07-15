import json
from pathlib import Path

from core.parser import parse_draws_page


for file in Path("samples").glob("response*.json"):

    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    html = data["value"]["HtmlContent"]

    draws = parse_draws_page(html)

    print()
    print(file.name)

    for draw in draws[:2]:
        print(
            draw["draw_id"],
            draw["draw_date"]
        )