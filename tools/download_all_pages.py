import json
from pathlib import Path

from core.downloader import (
    download_page
)

samples = Path("samples")

samples.mkdir(
    exist_ok=True
)

for page in range(1, 51):

    print(
        f"Downloading page {page}"
    )

    text = download_page(page)

    filename = (
        samples /
        f"response_page{page}.json"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(text)

print()
print("DONE")