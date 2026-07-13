from parser import OrgModeParser, MarkdownParser, printNode
from chunker import chunk_syntax_tree
from embedding import embed
from db import insert_chunk, get_db_connection
import os

def indexer(path):
    org_parser = OrgModeParser()
    md_parser = MarkdownParser()
    conn = get_db_connection()
    for e in os.scandir(path):
        if e.is_file():
            with open(e.path, "r") as f:
                root_node = None
                if e.name.endswith(".org"):
                    root_node = org_parser.parse(f)[0]
                elif e.name.endswith(".md"):
                    root_node = md_parser.parse(f)[0]
                else:
                    print(f"Skipped file {e.name}. Wrong file format")
                    continue

                if root_node:
                    chunks = chunk_syntax_tree(root_node)
                else:
                    print(f"Skipped file {e.name}. No root node")
                    continue

                text_to_embed = list(chunk["text"] for chunk in chunks)
                embedded_chunks = embed(text_to_embed)

                for embedding, chunk in zip(embedded_chunks, chunks):

                    insert_chunk(conn, file_path=e.path, collection=None, heading_path=chunk["path"], content=chunk["text"], embedding=embedding)

                print(f"Finished with file {e.name}. Total number of chunks={len(chunks)}")

    conn.close()
