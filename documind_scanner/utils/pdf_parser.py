import fitz  # PyMuPDF

def extract_sections_from_pdfs(doc_paths):
    sections = []
    for doc_path in doc_paths:
        doc = fitz.open(doc_path)
        for page_num, page in enumerate(doc, start=1):
            text = page.get_text()
            # Heuristic: split by section headings
            lines = text.split("\n")
            for i, line in enumerate(lines):
                if line.strip() and line.isupper():
                    section_title = line.strip()
                    section_text = "\n".join(lines[i+1:i+5])  # Get next 4 lines
                    sections.append({
                        "document": doc_path,
                        "page_number": page_num,
                        "section_title": section_title,
                        "section_text": section_text
                    })
    return sections
