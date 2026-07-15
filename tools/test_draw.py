from core.downloader import download_draw

for draw_id in [1367, 1366]:

    html = download_draw(draw_id)

    filename = f"draw_{draw_id}.html"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

    print("Saved", filename)