from core.downloader import download_draw
from core.parser import parse_single_draw

html = download_draw(1367)

draw = parse_single_draw(html)

print(draw)