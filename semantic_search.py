# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 15:53:43 2026

@author: tangu
"""

import json
import math
from database import get_all_knowledge
from embeddings import get_embedding

def cosine_similarity(vec1, vec2):
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot_product / (norm1 * norm2)


def search_knowledge_semantic(user_query, top_k=5):
    query_embedding = get_embedding(user_query)
    rows = get_all_knowledge()
    scored_results = []
    
    for row in rows:
        record_id, question, answer, topic, difficulty, embedding_json = row
        
        if not embedding_json:
            continue
        
        stored_embedding = json.loads(embedding_json)
        score = cosine_similarity(query_embedding, stored_embedding)
        
        scored_results.append({
            "id": record_id,
            "question": question,
            "answer": answer,
            "topic": topic,
            "difficulty": difficulty,
            "score": score
        })
        
        
    scored_results.sort(key=lambda x:x["score"], reverse = True)
    return scored_results[:top_k]
        