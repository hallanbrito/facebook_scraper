import json
import os
import unicodedata
from config import DATA_JSON, KEYWORDS, OUTPUT_DIR


def normalize(text: str) -> str:
    if not text:
        return ""
    text = text.lower()
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    return text


def filter_posts():
    with open(DATA_JSON, "r", encoding="utf-8") as f:
        posts = json.load(f)

    norm_keywords = [normalize(k) for k in KEYWORDS]

    filtered = []
    for post in posts:
        text = post.get("text", "")
        ntext = normalize(text)
        if any(k in ntext for k in norm_keywords):
            filtered.append(post)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    filtered_path = os.path.join(OUTPUT_DIR, "filtered.json")
    with open(filtered_path, "w", encoding="utf-8") as f:
        json.dump(filtered, f, ensure_ascii=False, indent=2)

    print(f"Filtrados {len(filtered)} posts. Salvo em {filtered_path}")
    return filtered


if __name__ == "__main__":
    filter_posts()
