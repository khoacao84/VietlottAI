from core.downloader import download_draw
from core.parser import parse_single_draw

for draw_id in [1367, 1366, 1365, 1364]:

    html = download_draw(draw_id)

    draw = parse_single_draw(html)

    print(draw)