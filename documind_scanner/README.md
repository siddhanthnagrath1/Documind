# Intelligent Document Analyst System

This system extracts and ranks the most relevant sections from a collection of PDF documents based on a defined **persona** and **job-to-be-done**, producing a structured JSON output. It is designed to work **offline**, using CPU only, with a lightweight model.

---

## 🚀 Features

* Input: 3-10 PDFs, Persona Description, Job-to-be-Done
* Output: JSON with ranked sections and summarized sub-sections
* CPU-Only | Model Size ≤ 1GB | Processing Time ≤ 60 sec (for 3-5 docs)
* No internet required during execution

---

## 📂 Project Structure

```
document_analyst/
├── main.py                      # Main execution script
├── utils/                      # Utility modules
│   ├── pdf_parser.py           # PDF text & section extractor
│   ├── scorer.py               # Relevance scorer
│   ├── summarizer.py           # Extractive summarization
│   └── output_formatter.py     # Builds output JSON
├── input_config.json           # Input configuration (user-defined)
├── challenge_output.json       # Final output JSON (generated)
├── Dockerfile                  # Lightweight Docker container
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

---

## 📝 Input Configuration: `input_config.json`

```json
{
  "documents": ["input_docs/"],
  "persona": "Financial Analyst",
  "job_to_be_done": "Summarize key financial metrics for 2023 from the provided reports",
  "settings": {
    "max_sections": 10,
    "summarize_top_n": 5
  }
}
```

### Fields:

| Field            | Description                                                     |
| ---------------- | --------------------------------------------------------------- |
| `documents`      | List of PDF file paths or folder(s) containing PDFs             |
| `persona`        | Role description (e.g., Student, Researcher, Analyst)           |
| `job_to_be_done` | Specific task the persona must complete using these documents   |
| `settings`       | *(Optional)* Control number of sections to output and summarize |

> 📌 If a folder path is given, all PDFs inside will be processed.

---

## 🛠 Installation & Execution

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the System

```bash
python main.py
```

### 3. Output

* A structured `challenge_output.json` will be created with extracted sections and analysis.

---

## 🐳 Docker Usage

### Build Docker Image

```bash
docker build -t document_analyst .
```

### Run

```bash
docker run --rm -v $(pwd):/app document_analyst
```

---

## 📤 Output Format Example

```json
{
  "metadata": {
    "input_documents": ["doc1.pdf", "doc2.pdf"],
    "persona": "Financial Analyst",
    "job_to_be_done": "Summarize key financial metrics for 2023",
    "processing_timestamp": "2025-07-28T14:30:00Z"
  },
  "extracted_sections": [
    {
      "document": "doc1.pdf",
      "page_number": 3,
      "section_title": "2023 Financial Overview",
      "importance_rank": 1
    }
  ],
  "sub_section_analysis": [
    {
      "document": "doc1.pdf",
      "refined_text": "Revenue grew by 15% compared to last year...",
      "page_number": 3
    }
  ]
}
```

---
