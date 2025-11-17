import os
import json
import requests
from config import OUTPUT_DIR, IMAGES_DIR


def download_images():
    os.makedirs(IMAGES_DIR, exist_ok=True)
    filtered_path = os.path.join(OUTPUT_DIR, "filtered.json")

    with open(filtered_path, "r", encoding="utf-8") as f:
        posts = json.load(f)

    for idx, post in enumerate(posts):
        for j, img_url in enumerate(post.get("images", [])):
            try:
                resp = requests.get(img_url, timeout=15)
                if resp.status_code == 200:
                    ext = ".jpg"
                    filename = f"post{idx}_img{j}{ext}"
                    filepath = os.path.join(IMAGES_DIR, filename)
                    with open(filepath, "wb") as imgfile:
                        imgfile.write(resp.content)
                    post["images"][j] = filepath
            except Exception as e:
                print(f"Erro ao baixar {img_url}: {e}")

    # Atualiza o JSON com os paths locais das imagens
    with open(filtered_path, "w", encoding="utf-8") as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)

    print("Download de imagens concluído.")


if __name__ == "__main__":
    download_images()
