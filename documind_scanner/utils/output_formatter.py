import datetime

def build_output_json(docs, persona, job, ranked_sections, summaries, start_time):
    metadata = {
        "input_documents": docs,
        "persona": persona,
        "job_to_be_done": job,
        "processing_timestamp": datetime.datetime.utcnow().isoformat() + "Z"
    }

    extracted = []
    for sec in ranked_sections[:10]:  # Top 10 only
        extracted.append({
            "document": sec["document"],
            "page_number": sec["page_number"],
            "section_title": sec["section_title"],
            "importance_rank": sec["importance_rank"]
        })

    return {
        "metadata": metadata,
        "extracted_sections": extracted,
        "sub_section_analysis": summaries
    }
