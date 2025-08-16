import requests
from bs4 import BeautifulSoup
import json
import os
from tqdm import tqdm

VALID_FILE = "valid_links.txt"
OUTPUT_FILE = "data/sources.json"

def scrape():
    if not os.path.exists(VALID_FILE):
        print(f"Файл {VALID_FILE} не найден. Сначала запусти check_links.py")
        return

    os.makedirs("data/raw", exist_ok=True)
    data = []

    with open(VALID_FILE, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    for i, url in enumerate(tqdm(urls, desc="Парсинг страниц")):
        try:
            r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "html.parser")
            text = " ".join(soup.stripped_strings)

            raw_file = f"data/raw/source_{i}.txt"
            with open(raw_file, "w", encoding="utf-8") as f_out:
                f_out.write(text)

            data.append({"id": i, "url": url, "text": text})
        except Exception as e:
            print(f"Ошибка при парсинге {url}: {e}")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"\nМатериалы сохранены в {OUTPUT_FILE}")

if __name__ == "__main__":
    scrape()
