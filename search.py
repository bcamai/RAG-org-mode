import sqlite3
import numpy as np
from fastembed import TextEmbedding
from db import get_db_connection

def search_vectors(conn, query_text: str, limit: int = 5):
    embedder = TextEmbedding(model_name="nomic-ai/nomic-embed-text-v1.5")
    
    query_embedding = list(embedder.embed([query_text]))[0]
    
    binary_query = query_embedding.astype(np.float32).tobytes()
    
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT 
            m.file_path, 
            m.heading_path, 
            m.content, 
            v.distance
        FROM chunks_vec v
        JOIN chunks_meta m ON v.chunk_id = m.id
        WHERE v.embedding MATCH ? AND k = ?
        ORDER BY v.distance
    ''', (binary_query, limit))
    
    results = cursor.fetchall()
    
    formatted_results = []
    for row in results:
        file_path, heading_path, content, distance = row
        formatted_results.append({
            "file": file_path,
            "heading": heading_path,
            "text": content,
            "distance": distance
        })
        
    return formatted_results

conn = get_db_connection('org_rag.db')
wyniki = search_vectors(conn, "What year ferrari testarosa was made?")
for w in wyniki:
    print(f"File: {w['file']} | Distance: {w['distance']:.4f}")
    print(f"Context: {w['heading']}")
    print(f"Text: {w['text']}\n")
