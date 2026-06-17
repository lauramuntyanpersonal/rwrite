import pdfplumber
from ai_stub import modify_text
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from PyPDF2 import PdfReader
import os

def get_page_sizes(pdf_path):
    reader = PdfReader(pdf_path)
    sizes = []
    for p in reader.pages:
        w = float(p.mediabox.width)
        h = float(p.mediabox.height)
        sizes.append((w, h))
    return sizes


def extract_text_by_page(pdf_path):
    texts = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            texts.append(page.extract_text() or "")
    return texts


def render_text_to_pdf(text_pages, sizes, out_path):
    c = canvas.Canvas(out_path)
    for i, text in enumerate(text_pages):
        if i < len(sizes):
            # reportlab default coords use points; set page size
            w, h = sizes[i]
            c.setPageSize((w, h))
        else:
            c.setPageSize(letter)
        c.setFont('Helvetica', 10)
        lines = text.split('\n')
        y = h - 40
        for line in lines:
            if y < 40:
                c.showPage()
                if i < len(sizes):
                    c.setPageSize((w, h))
                else:
                    c.setPageSize(letter)
                c.setFont('Helvetica', 10)
                y = h - 40
            c.drawString(40, y, line[:120])
            y -= 12
        c.showPage()
    c.save()


def process_resume(pdf_path, job_title='', company='', job_description=''):
    try:
        sizes = get_page_sizes(pdf_path)
        pages = extract_text_by_page(pdf_path)
        full_text = '\n\n'.join(pages)
        modified = modify_text(full_text, job_description=job_description, job_title=job_title, company=company)
        # split modified back into same number of pages approximately
        parts = []
        if len(pages) == 0:
            parts = [modified]
        else:
            words = modified.split()
            per_page = max(1, len(words) // len(pages))
            for i in range(len(pages)):
                start = i * per_page
                end = (i + 1) * per_page if i < len(pages) - 1 else len(words)
                parts.append(' '.join(words[start:end]))
        out_dir = os.path.join(os.path.dirname(__file__), '..', 'outputs')
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, 'modified_resume.pdf')
        render_text_to_pdf(parts, sizes, out_path)
        return out_path
    except Exception as e:
        print('Error processing:', e)
        return None
