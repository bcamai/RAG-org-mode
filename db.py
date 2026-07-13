import sqlite3
import sqlite_vec
import numpy as np

def get_db_connection(db_path="org_rag.db"):
    conn = sqlite3.connect(db_path)
    
    conn.enable_load_extension(True)
    sqlite_vec.load(conn)
    conn.enable_load_extension(False)
    
    return conn

def init_tables(conn):
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chunks_meta (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_path TEXT,
            collection TEXT,
            heading_path TEXT,
            content TEXT
        )
    ''')
    cursor.execute('''
        CREATE VIRTUAL TABLE IF NOT EXISTS chunks_vec USING vec0(
            chunk_id INTEGER PRIMARY KEY,
            embedding float[768]
        )
    ''')
    
    conn.commit()

def insert_chunk(conn, file_path, collection, heading_path, content, embedding: np.ndarray):
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO chunks_meta (file_path, collection, heading_path, content)
        VALUES (?, ?, ?, ?)
    ''', (file_path, collection, heading_path, content))
    
    chunk_id = cursor.lastrowid
    
    binary_embedding = embedding.astype(np.float32).tobytes()
    
    cursor.execute('''
        INSERT INTO chunks_vec (chunk_id, embedding)
        VALUES (?, ?)
    ''', (chunk_id, binary_embedding))
    
    conn.commit()


if __name__ == "__main__":
    conn = get_db_connection()
    init_tables(conn)
