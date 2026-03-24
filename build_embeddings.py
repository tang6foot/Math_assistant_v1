# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 15:44:15 2026

@author: tangu
"""

from database import get_knowledge_without_embeddings, update_embedding
from embeddings import get_embedding

def main():
    rows = get_knowledge_without_embeddings()
    
    if not rows:
        print("aucune ligne à vectoriser")
        return
    
    for record_id, question, answer, topic, difficulty in rows:
        text_to_embed = f"Question: {question}\nRéponse: {answer}\nThème: {topic}\nNiveau: {difficulty}"
        embedding = get_embedding(text_to_embed)
        update_embedding(record_id, embedding)
        print(f"Embedding enregistré pour l'entrée {record_id}")
        
if __name__ == "__main__":
    main()
        