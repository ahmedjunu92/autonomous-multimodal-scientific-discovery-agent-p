import re

def clean_text(text): return re.sub(r"\s+"," ",str(text or "")).strip()
def tokenize(text): return re.findall(r"[a-zA-Z][a-zA-Z'-]{2,}",clean_text(text).lower())
