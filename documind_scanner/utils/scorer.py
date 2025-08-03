from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer('all-MiniLM-L6-v2')  # CPU-friendly

def rank_sections(sections, persona, job):
    context = f"{persona}. Task: {job}"
    context_embedding = model.encode(context, convert_to_tensor=True)
    
    scored_sections = []
    for sec in sections:
        sec_text = sec["section_text"]
        sec_embedding = model.encode(sec_text, convert_to_tensor=True)
        score = util.cos_sim(context_embedding, sec_embedding).item()
        sec["score"] = score
        scored_sections.append(sec)

    # Sort and assign importance_rank
    ranked = sorted(scored_sections, key=lambda x: x["score"], reverse=True)
    for i, sec in enumerate(ranked):
        sec["importance_rank"] = i + 1
    return ranked
