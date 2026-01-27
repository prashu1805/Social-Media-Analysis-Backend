import re

def clean_text(text: str) -> str:
    """
    Clean social media text:
    - remove URLs
    - remove special characters
    - convert to lowercase
    """
    text = re.sub(r"http\S+", "", text)      # remove URLs
    text = re.sub(r"[^a-zA-Z\s]", "", text)  # remove symbols
    text = text.lower().strip()
    return text
