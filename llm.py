import requests
from rag import build_context
from database import get_recent_chat_history

def generate_response(user_message):
    context, _ = build_context(user_message)
    history = get_recent_chat_history(limit=6)

    messages = [
        {
            "role": "system",
            "content": (
                "Tu es un professeur de mathématiques très pédagogique. "
                "Tu réponds toujours en français. "
                "Tu utilises le contexte de la conversation pour comprendre les relances. "
                "Tu expliques simplement, étape par étape si nécessaire."
            )
        }
    ]

    if context:
        messages.append({
            "role": "system",
            "content": f"Contexte RAG récupéré depuis la base de connaissances :\n\n{context}"
        })

    for role, message in history:
        messages.append({
            "role": role,
            "content": message
        })

    messages.append({
        "role": "user",
        "content": user_message
    })

    payload = {
        "model": "gemma3",
        "messages": messages,
        "stream": False
    }

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json=payload,
            timeout=60
        )
        response.raise_for_status()
        data = response.json()
        return data["message"]["content"]
    except requests.exceptions.RequestException as e:
        return f"Erreur LLM : {e}"
    except KeyError:
        return "Erreur LLM : réponse inattendue du serveur."