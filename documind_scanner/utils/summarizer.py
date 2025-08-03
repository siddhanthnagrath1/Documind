from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

def summarize_sections(top_sections):
    summarizer = TextRankSummarizer()
    summaries = []
    for sec in top_sections:
        parser = PlaintextParser.from_string(sec["section_text"], Tokenizer("english"))
        summary_sentences = summarizer(parser.document, 2)  # Top 2 sentences
        refined_text = " ".join(str(s) for s in summary_sentences)
        summaries.append({
            "document": sec["document"],
            "refined_text": refined_text,
            "page_number": sec["page_number"]
        })
    return summaries
