from core.parser import get_latest_draw_ids
import requests

url = "https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/winning-number-655"

html = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"}
).text

ids = get_latest_draw_ids(html)

print(ids)