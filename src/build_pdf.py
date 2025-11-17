import os
import json
from fpdf import FPDF
from config import OUTPUT_DIR, PDF_PATH


def build_pdf():
    filtered_path = os.path.join(OUTPUT_DIR, "filtered.json")
    with open(filtered_path, "r", encoding="utf-8") as f:
        posts = json.load(f)

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)

    for post in posts:
        pdf.add_page()
        pdf.set_font("Arial", "B", 14)
        date_str = post.get("date_str") or "Data não identificada"
        pdf.cell(0, 10, date_str, ln=True)

        pdf.ln(4)
        pdf.set_font("Arial", "", 11)
        text = post.get("text", "")
        pdf.multi_cell(0, 6, text)

        # Imagens
        for img_path in post.get("images", []):
            if os.path.exists(img_path):
                pdf.ln(4)
                # largura máx. 180, altura será ajustada automaticamente
                pdf.image(img_path, w=180)

    pdf.output(PDF_PATH)
    print(f"PDF gerado em: {PDF_PATH}")


if __name__ == "__main__":
    build_pdf()
