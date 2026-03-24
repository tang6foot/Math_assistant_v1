# -*- coding: utf-8 -*-
"""
Created on Mon Mar 23 15:40:16 2026

@author: tangu
"""

import requests

OLLAMA_BASE_URL = "http://localhost:11434/api"
EMBED_MODEL = "nomic-embed-text-v2-moe"

def get_embedding(text):
    response = requests.post(
        f"{OLLAMA_BASE_URL}/embed",
        json={"model": EMBED_MODEL, "input": text}, timeout = 60)
    
    response.raise_for_status()
    data = response.json()
    if "embeddings" in data and data["embeddings"]:
        return data["embeddings"][0]
    raise ValueError("Réponse embedding innatendue")