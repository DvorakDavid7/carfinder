import requests
import json
import random

url = "https://httpbin.org/ip"
url = "https://api.ipify.org/"

proxies = [
    '20.83.26.240:3128',
    '200.174.198.158:8888', 
    '154.0.14.116:3128', 
    '143.198.147.156:2626',
    '8.219.97.248:80', 
    '103.81.194.162:8080', 
    '62.171.159.232:8888', 
    '188.166.197.129:3128', 
    '20.27.11.248:8561', 
    '212.74.225.230:3128', 
    '47.90.205.231:33333', 
    '135.125.97.184:46107'
]

def get_data(url):
    attempts = len(proxies)
    for i in range(attempts):
        proxy = random.choice(proxies)
        try:
            r = requests.get(url, proxies={"https": proxy}, timeout=10)
            return r.json()
        except Exception:
            print(f"    request error for proxy: {proxy}, attempt: {i + 1}/{attempts}")
            continue

limit = 20
for offset in range(0, 9980 + 20, 20):
    url = f"https://www.sauto.cz/api/v1/items/search?limit={limit}&offset={offset}&category_id=838"
    print(url)
    data = get_data(url)
    with open(f"data/offset_{offset}.json", "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
