import re
import requests
url = "https://catalog.api.onliner.by/search/dram"
headers = {"User-Agent": "Mozilla/5.0"}
min_price_per_gb = 999999.0
best_name = ""
best_price = 0.0
best_volume = 0
best_link = ""
page = 1
#Запускаем бесконечный цикл, так как количество страниц заранее неизвестно
#P.S. На момент написания программы страниц - 205
while True:
    params = {"page": page}
    data = requests.get(url, params=params, headers=headers).json()
    products = data["products"]
    if not products:
        break
    for product in products:
        prices = product["prices"]
        if not prices or not prices["price_min"]:
            continue
        price = float(prices["price_min"]["amount"])
        match = re.search(r"(\d+)\s*ГБ", product["description"])
        if match:
            volume_gb = int(match.group(1))
            if volume_gb > 0:
                price_per_gb = price / volume_gb
                if price_per_gb < min_price_per_gb:
                    min_price_per_gb = price_per_gb
                    best_name = product["full_name"]
                    best_price = price
                    best_volume = volume_gb
                    best_link = product["html_url"]
    if page >= data["page"]["last"]:
        break
    page = page + 1
if best_name != "":
    print("Самая дешевая оперативная память за ГБ:")
    print("Название:", best_name)
    print("Цена:", round(best_price, 2), "BYN")
    print("Объем:", best_volume, "ГБ")
    print("Цена за ГБ:", round(min_price_per_gb, 2), "BYN/ГБ")
    print("Ссылка:", best_link)
else:
    print("Товары не найдены.")