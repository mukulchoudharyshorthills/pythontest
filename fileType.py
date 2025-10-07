import mimetypes
import os

import fitz  # PyMuPDF

def extract_text_from_pdf_pymupdf(pdf_path):
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text() + "\n"
        doc.close()
        return text

    # Example usage:
pdf_file = "sample1.doc"  # Replace with your PDF file name
extracted_content = extract_text_from_pdf_pymupdf(pdf_file)
print(extracted_content)

    # To save to a text file:
with open("output_pymupdf.txt", "w", encoding="utf-8") as f:
        f.write(extracted_content)
