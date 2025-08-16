import aiohttp
import asyncio
import os

INPUT_FILE = "links.txt"
VALID_FILE = "valid_links.txt"
INVALID_FILE = "invalid_links.txt"


async def fetch(session, url):
    try:
        async with session.get(url, timeout=10) as r:
            text = await r.text()
            ok = r.status == 200 and len(text) > 500
            return url, ok, r.status
    except Exception as e:
        return url, False, None


async def check_all(urls):
    async with aiohttp.ClientSession(headers={"User-Agent": "Mozilla/5.0"}) as session:
        tasks = [fetch(session, u) for u in urls]
        return await asyncio.gather(*tasks)


def main():
    if not os.path.exists(INPUT_FILE):
        print(f"Файл {INPUT_FILE} не найден.")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    results = asyncio.run(check_all(urls))

    valid, invalid = [], []
    for url, ok, status in results:
        if ok:
            valid.append(url)
        else:
            invalid.append(url)

    with open(VALID_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(valid))
    with open(INVALID_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(invalid))


if __name__ == "__main__":
    main()
