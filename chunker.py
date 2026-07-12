AVG_CHARS_PER_TOKEN = 3


def estimate_token_count(text):
    return len(text)//AVG_CHARS_PER_TOKEN

def chunk_text(text, max_tokens=512, overlap=50):
    if not text.strip():
        return []

    chunk_size = max_tokens * AVG_CHARS_PER_TOKEN
    overlap_size = overlap * AVG_CHARS_PER_TOKEN

    if len(text) < chunk_size:
        return [text]

    chunks = []
    i = 0

    while i < len(text):

        end_idx = min(i + chunk_size, len(text))

        if end_idx < len(text):
            while end_idx > i and text[end_idx] not in ['\n', '\t']: # [' ', '\n', '\t']:
                end_idx -= 1

            if end_idx == i:
                end_idx = min(i + chunk_size, len(text))

        chunk = text[i:end_idx].strip()
        if chunk:
            chunks.append(chunk)

        if end_idx == len(text):
            break

        i = end_idx - overlap

    return chunks

def chunk_syntax_tree(root):
    pass
