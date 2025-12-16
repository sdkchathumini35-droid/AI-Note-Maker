from transformers import pipeline

# Pretrained summarization pipeline (T5-small)
_summarizer = pipeline("summarization", model="t5-small", tokenizer="t5-small")

def summarize_text(text: str, max_tokens=160, min_tokens=60) -> str:
    """Generate concise notes from long text."""
    text = "summarize: " + text
    result = _summarizer(text, max_length=max_tokens, min_length=min_tokens, do_sample=False)
    return result[0]["summary_text"]
