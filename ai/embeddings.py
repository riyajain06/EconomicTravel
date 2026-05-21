from sentence_transformers import SentenceTransformer
import numpy as np
import json

model = SentenceTransformer("all-MiniLM-L6-v2")

def load_destinations(path="data/destinations.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def embed_destinations(destinations):
    texts = [
        f"{d['name']} {d['type']} {d['activities']}"
        for d in destinations
    ]
    vectors = model.encode(texts)
    return vectors

def embed_query(query):
    return model.encode([query])[0]

def semantic_search(query, destinations, vectors, top_k=3):
    q_vec = embed_query(query)

    scores = np.dot(vectors, q_vec)

    top_indices = np.argsort(scores)[::-1][:top_k]

    return [destinations[i] for i in top_indices]