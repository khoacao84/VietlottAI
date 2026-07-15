import json

with open(
    "samples/response_page50.json",
    encoding="utf-8"
) as f:

    data = json.load(f)

html = data["value"]["HtmlContent"]

print(html[:500])