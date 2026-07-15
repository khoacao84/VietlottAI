import json

from core.parser import parse_draws_page
from core.importer import import_draws


with open(
    "samples/response.json",
    encoding="utf-8"
) as f:

    data = json.load(f)

html = data["value"]["HtmlContent"]

draws = parse_draws_page(html)

print(
    f"Parsed {len(draws)} draws"
)

import_draws(draws)