import json
import time
from utils.pdf_parser import extract_sections_from_pdfs
from utils.scorer import rank_sections
from utils.summarizer import summarize_sections
from utils.output_formatter import build_output_json

# Load persona and job-to-be-done
with open("challenge_config.json", "r") as f:
    config = json.load(f)

import os

# Expand folder into list of PDFs
raw_docs = config["documents"]
documents = []

for path in raw_docs:
    if os.path.isdir(path):
        # Add all PDFs in the folder
        for file in os.listdir(path):
            if file.endswith(".pdf"):
                documents.append(os.path.join(path, file))
    elif path.endswith(".pdf"):
        documents.append(path)

if not documents:
    raise ValueError("No valid PDF documents found!")

persona = config["persona"]
job = config["job_to_be_done"]

start_time = time.time()

# Step 1: Extract sections
sections = extract_sections_from_pdfs(documents)

# Step 2: Rank sections by relevance
ranked_sections = rank_sections(sections, persona, job)

# Step 3: Summarize top 3-5 sections
summaries = summarize_sections(ranked_sections[:5])

# Step 4: Build final output
output_json = build_output_json(documents, persona, job, ranked_sections, summaries, start_time)

# Save output
with open("challenge_output.json", "w") as f:
    json.dump(output_json, f, indent=2)

print("✅ Processing Complete! Output saved to challenge_output.json")
