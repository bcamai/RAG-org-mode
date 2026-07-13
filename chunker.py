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

        i = end_idx - overlap_size

    return chunks

def chunk_syntax_tree(root):
    def process_node(node, parent_path="", parent_context=""):
        chunks = []
        current_path = f"{parent_path} > {node.heading}" if parent_path else f"{node.heading}"

        total_size = len(node.content) + sum(len(child.content) for child in node.children)

        if total_size < 512 * AVG_CHARS_PER_TOKEN:
            combined_text = parent_context + " " + node.content

            for child in node.children:
                combined_text += f"{child.heading} : {child.content}"

            chunks.append({"path" : current_path,
                           "text" : combined_text})

            return chunks

        content = node.content.strip()
        context_for_children = ""

        if content:
            if len(content) < 50 * AVG_CHARS_PER_TOKEN:
                context_for_children = parent_context + " " + context_for_children
            else:
                full_text = parent_context + "\n" + content
                for chunk in chunk_text(full_text):
                    chunks.append({"path" : current_path,
                                   "text" : chunk})

        for child in node.children:
            chunks.extend(process_node(child, current_path, context_for_children))

        return chunks

    return process_node(root)





