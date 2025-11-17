import json
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
from datetime import datetime
from config import FACEBOOK_PAGE_URL, YEAR_LIMIT, OUTPUT_DIR, DATA_JSON


def setup_driver():
    options = Options()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(
        options=options
    )  # no macOS, precisa ter chromedriver instalado
    return driver


def scroll_until_year(driver, year_limit=2020, max_scroll=200):
    last_height = driver.execute_script("return document.body.scrollHeight")
    for i in range(max_scroll):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)
        new_height = driver.execute_script("return document.body.scrollHeight")
        if new_height == last_height:
            break
        last_height = new_height
        # Aqui você poderia inspecionar alguma data nos posts já carregados
        # e decidir se já chegou em 2020


def parse_posts_from_html(html):
    soup = BeautifulSoup(html, "lxml")
    posts_data = []

    # ATENÇÃO: Isso é genérico; para Facebook você ajusta os seletores:
    # por exemplo, encontrar blocos de post pela classe certa.
    post_blocks = soup.select(".post")  # placeholder

    for block in post_blocks:
        text = block.get_text(separator=" ", strip=True)
        # extrair data de forma adequada (placeholder):
        date_str = (
            block.select_one(".date").get_text(strip=True)
            if block.select_one(".date")
            else None
        )

        # converter data se possível
        post_date = None
        if date_str:
            try:
                post_date = datetime.strptime(date_str, "%d %b %Y")
            except Exception:
                post_date = None

        # pegar imagens (placeholder):
        images = []
        for img in block.select("img"):
            src = img.get("src")
            if src:
                images.append(src)

        posts_data.append(
            {
                "text": text,
                "date_str": date_str,
                "date_obj": post_date.isoformat() if post_date else None,
                "images": images,
            }
        )

    return posts_data


def run_scraper():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    driver = setup_driver()
    driver.get(FACEBOOK_PAGE_URL)

    # se precisar, aqui entra login manual ou uso de cookies (sempre respeitando ToS)

    scroll_until_year(driver, YEAR_LIMIT)
    html = driver.page_source
    driver.quit()

    posts = parse_posts_from_html(html)

    with open(DATA_JSON, "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)

    print(f"Extraídos {len(posts)} posts (dados brutos).")


if __name__ == "__main__":
    run_scraper()
