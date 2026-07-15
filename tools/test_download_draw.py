import requests

url = "https://vietlott.vn/vi/trung-thuong/ket-qua-trung-thuong/655?id=01367"

r = requests.get(
    url,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30
)

print(r.status_code)

with open("draw1367.html", "w", encoding="utf-8") as f:
    f.write(r.text)

print("Done")