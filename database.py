import sqlite3
import re
import json

DB_NAME = "math_rag.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS knowledge_base (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        answer TEXT NOT NULL,
        topic TEXT,
        difficulty TEXT,
        embedding TEXT
        
    )
    """)
    

    conn.commit()
    conn.close()

def insert_knowledge(question, answer, topic, difficulty, embedding = None):
    conn = get_connection()
    cursor = conn.cursor()
    
    embedding_json = json.dumps(embedding) if embedding is not None else None
    

    cursor.execute("""
    INSERT INTO knowledge_base (question, answer, topic, difficulty, embedding)
    VALUES (?, ?, ?, ?, ?)
    """, (question, answer, topic, difficulty, embedding_json))

    conn.commit()
    conn.close()
    
def update_embedding(record_id, embedding):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   UPDATE knowledge_base
                   SET embedding = ?
                   WHERE id = ?
                   """, (json.dumps(embedding), record_id)
                   )
    conn.commit()
    conn.close()

def get_all_knowledge():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, question, answer, topic, difficulty, embedding
    FROM knowledge_base
    ORDER BY id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows

def get_knowledge_without_embeddings():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   SELECT id, question, answer, topic, difficulty
    FROM knowledge_base
    WHERE embedding IS NULL
    ORDER BY id ASC
    """ )
    
    rows = cursor.fetchall()
    conn.close()
    return rows

def extract_search_terms(text):
    words = re.findall(r"\b[a-zA-ZÀ-ÿ]+\b", text.lower())

    stopwords = {
        "le", "la", "les", "un", "une", "des", "de", "du", "et",
        "à", "a", "je", "tu", "il", "elle", "nous", "vous", "ils",
        "elles", "ce", "cette", "ça", "est", "suis", "es", "sont",
        "mon", "ma", "mes", "ton", "ta", "tes", "dans", "en", "pour",
        "que", "qui", "quoi", "sur", "avec", "pas", "plus", "comme",
        "faire", "comment", "explique", "moi"
    }

    return [word for word in words if word not in stopwords and len(word) > 2]

def search_knowledge(user_query):
    terms = extract_search_terms(user_query)

    if not terms:
        return []

    conn = get_connection()
    cursor = conn.cursor()

    conditions = []
    params = []

    for term in terms:
        conditions.append("(question LIKE ? OR answer LIKE ? OR topic LIKE ?)")
        like_term = f"%{term}%"
        params.extend([like_term, like_term, like_term])

    sql = f"""
    SELECT question, answer, topic, difficulty, embedding
    FROM knowledge_base
    WHERE {" OR ".join(conditions)}
    LIMIT 5
    """

    cursor.execute(sql, params)
    rows = cursor.fetchall()
    conn.close()
    return rows


def create_chat_history_table():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS chat_history (
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       role TEXT NOT NULL,
                       message TEXT NOT NULL,
                       created_at DATETIME DEFAULT CURRENT_TIMESTAMP)
                   """
                   )
    conn.commit()
    conn.close()
    
    
def save_chat_message(role, message):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   INSERT INTO chat_history (role, message)
                   VALUES (?,?)""" , (role, message)
                   )
    conn.commit()
    conn.close()
    
def get_recent_chat_history(limit = 6):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
                   SELECT role, message
                   FROM chat_history
                   ORDER BY id DESC
                   LIMIT ?
                   """, (limit,)
                   )
    rows = cursor.fetchall()
    conn.close()
    
    rows.reverse()
    
    return rows

def clear_chat_history():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM chat_history")
    
    conn.commit()
    conn.close()
    
    



    
                   