import json
from pathlib import Path

from core.parser import parse_draws_page
from core.importer import import_draws


samples = Path("samples")

total_parsed = 0
total_inserted = 0

for file in samples.glob("response*.json"):

    print(f"Processing {file.name}")

    with open(file, encoding="utf-8") as f:

        data = json.load(f)

    html = data["value"]["HtmlContent"]

    draws = parse_draws_page(html)

    parsed = len(draws)

    inserted = import_draws(draws)

    total_parsed += parsed
    total_inserted += inserted

    print(
        f"  Parsed={parsed}  Inserted={inserted}"
    )

print()
print("=" * 40)
print("TOTAL")
print("=" * 40)
print("Parsed  :", total_parsed)
print("Inserted:", total_inserted)