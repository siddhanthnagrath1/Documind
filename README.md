# 🧠 Documind: Intelligent Document Analysis Toolkit

Documind is a two-part offline toolkit for intelligent PDF analysis:

| Folder             | Description                                      |
|--------------------|--------------------------------------------------|
| `documind_parser/` | Extracts and ranks key sections based on goals   |
| `documind_scanner/`| Builds hierarchical outlines (H1–H3) from PDFs   |

## 🔍 Features Overview

- 💡 **Smart Relevance Engine** (parser): Tailors content to a specific persona and task
- 🧾 **PDF Structure Scanner** (scanner): Detects document outline using font/style/patterns
- 🐳 Docker-ready | ⚙️ CPU-only | 📦 Lightweight

## 📁 Directory Highlights

### `documind_parser/`
- Input: PDFs + Persona + Job-to-be-Done
- Output: JSON with ranked and summarized sections
- Execution:
  ```bash
  python main.py
  ```

### `documind_scanner/`
- Input: PDFs (max 50 pages each)
- Output: JSON outlines with H1, H2, H3 hierarchy
- Docker Execution:
  ```bash
  docker build --platform linux/amd64 -t pdf-outline-extractor:v1.0 .
  docker run --rm -v $(pwd)/input:/app/input -v $(pwd)/output:/app/output --network none pdf-outline-extractor:v1.0
  ```

## 📤 Sample Output Formats

**Parser JSON**:
```json
{
  "persona": "Analyst",
  "extracted_sections": [...],
  "sub_section_analysis": [...]
}
```

**Scanner JSON**:
```json
{
  "title": "Document Title",
  "outline": [
    { "level": "H1", "text": "Introduction", "page": 1 },
    { "level": "H2", "text": "Subsection", "page": 3 }
  ]
}
```

## ✅ System Requirements

- CPU-only (no GPU needed)
- Offline compatible
- Lightweight (<1GB for parser, <200MB for scanner)
- Fast performance (≤60s for parser, ≤10s for scanner)
