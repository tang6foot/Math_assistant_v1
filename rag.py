from semantic_search import search_knowledge_semantic

def build_context(user_query):
    results = search_knowledge_semantic(user_query, top_k=4)

    if not results:
        return "", []

    context = "Voici des ressources utiles issues de la base de connaissances :\n\n"
    sources = []

    for i, item in enumerate(results, start=1):
        context += f"Exemple {i}:\n"
        context += f"Question : {item['question']}\n"
        context += f"Réponse : {item['answer']}\n"
        context += f"Thème : {item['topic']}\n"
        context += f"Niveau : {item['difficulty']}\n"
        context += f"Score : {item['score']:.3f}\n\n"

        sources.append(item)

    return context, sources