from core.downloader import (
    download_page
)

text = download_page(1)

print(text[:500])