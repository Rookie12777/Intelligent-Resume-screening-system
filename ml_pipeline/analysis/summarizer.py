from transformers import pipeline

# --- AI Summarization Model Setup ---
# This loads a pipeline specifically designed for abstractive text summarization.
# The model 'facebook/bart-large-cnn' is excellent for professional documents.
# It will be downloaded from the Hugging Face Hub the first time it's run.
try:
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    print("[SUMMARIZER] Summarization pipeline loaded successfully.")
except Exception as e:
    print(f"[SUMMARIZER] ERROR: Could not load summarization model. Reason: {e}")
    summarizer = None

def generate_summary(full_text: str) -> str:
    """
    Generates a concise, abstractive summary of the resume text.
    """
    if not summarizer:
        return "Summary could not be generated: AI model is not available."

    # The model has a maximum input length. We must truncate the text to be safe.
    # We will feed it the first ~1000 characters, which usually contains the most critical info.
    max_chunk_length = 1024
    text_chunk = full_text[:max_chunk_length]

    try:
        # Generate the summary. We set min/max lengths for a good paragraph size.
        summary_list = summarizer(text_chunk, max_length=150, min_length=50, do_sample=False)
        return summary_list[0]['summary_text']
    except Exception as e:
        print(f"Error during summary generation: {e}")
        return "An error occurred while generating the summary."