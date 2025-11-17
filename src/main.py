from scraper import run_scraper
from extractor import filter_posts
from download_media import download_images
from build_pdf import build_pdf

if __name__ == "__main__":
    # 1. Extrair posts brutos da página
    run_scraper()

    # 2. Filtrar por palavras-chave
    filter_posts()

    # 3. Baixar imagens dos posts filtrados
    download_images()

    # 4. Montar PDF final
    build_pdf()
