"""Load a summarization model from a local folder if present, otherwise
download from Hugging Face and save locally for future runs.

This script is safe to import (it won't run on import) and can also be
executed directly to summarize the contents of `input.txt` (or a file
passed as the first CLI argument).
"""

from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import os


def load_model_local_or_remote(local_path: str = "summarizeApp", hf_model: str = "sshleifer/distilbart-cnn-12-6", revision: str = "a4f8f3e"):
    """Try to load a model from `local_path`. If it doesn't exist, download
    `hf_model` from Hugging Face, save it to `local_path`, and return it.

    Returns: (model, tokenizer)
    """
    try:
        model = AutoModelForSeq2SeqLM.from_pretrained(local_path)
        tokenizer = AutoTokenizer.from_pretrained(local_path)
        print(f"Loaded model from local folder '{local_path}'")
    except OSError:
        print(f"Local model '{local_path}' not found. Downloading '{hf_model}' from Hugging Face...")
        model = AutoModelForSeq2SeqLM.from_pretrained(hf_model, revision=revision)
        tokenizer = AutoTokenizer.from_pretrained(hf_model, revision=revision)
        try:
            os.makedirs(local_path, exist_ok=True)
            model.save_pretrained(local_path)
            tokenizer.save_pretrained(local_path)
            print(f"Saved downloaded model to '{local_path}' for future runs.")
        except Exception as e:
            print(f"Warning: failed to save model locally: {e}")
    return model, tokenizer


def summarize_text(text: str, model, tokenizer) -> str:
    """Summarize `text` using the given model/tokenizer and return the summary."""
    input_ids = tokenizer.encode(text, return_tensors="pt", truncation=True, max_length=1024)
    outputs = model.generate(
        input_ids,
        max_length=150,
        min_length=40,
        num_beams=4,
        early_stopping=True,
    )
    decoded = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return decoded


if __name__ == "__main__":
    import sys

    input_path = "input.txt"
    if len(sys.argv) > 1:
        input_path = sys.argv[1]

    model, tokenizer = load_model_local_or_remote()

    # If the requested input file doesn't exist, try `text.txt` in the repo
    if not os.path.exists(input_path):
        fallback = "text.txt"
        if os.path.exists(fallback):
            print(f"Input file '{input_path}' not found — using '{fallback}' instead.")
            input_path = fallback
        else:
            print(
                "Error: no input file found. Provide a text file as the first argument,\n"
                "or create 'input.txt' in the repository root. Alternatively run 'save_model.py'\n"
                "to create a local 'summarizeApp' folder and then run this script with:\n\n"
                "    python load_model.py input.txt\n\n"
                "For quick testing you can also run 'python summarizeApp.py' which uses the pipeline-based app." 
            )
            sys.exit(1)

    # Open the input file and summarize
    with open(input_path, encoding="utf-8") as f:
        text = f.read()

    print(summarize_text(text, model, tokenizer))