from pathlib import Path

from core.parser import parse_draws_page
from core.importer import import_draws


html_file = Path(
    "samples/page1.html"
)

html = html_file.read_text(
    encoding="utf-8"
)

draws = parse_draws_page(
    html
)

print(
    "Parsed:",
    len(draws)
)

import_draws(draws)