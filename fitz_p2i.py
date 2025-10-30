import fitz  # PyMuPDF
import sys

if len(sys.argv) != 2:
    print("사용법: python pdf2img.py <PDF파일경로>")
    sys.exit(1)

pdf_path = sys.argv[1]
pdf = fitz.open(pdf_path)
for page_number in range(len(pdf)):
    page = pdf.load_page(page_number)
    pix = page.get_pixmap(dpi=300)
    pix.save(f"page_{page_number+1}.png")