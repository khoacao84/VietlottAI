import json

from core.parser import parse_draws_page


with open(
    "samples/response_page1.json",
    encoding="utf-8"
) as f:

    data = json.load(f)

html = data["value"]["HtmlContent"]

draws = parse_draws_page(html)

print("Draws:", len(draws))

for draw in draws[:3]:
    print(draw)