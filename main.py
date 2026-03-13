from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Example documents
documents = [
    "Cats are small domesticated animals.",
    "Dogs are loyal pets often kept by humans.",
    "Pizza is a popular Italian dish made with cheese and tomato sauce.",
    "Basketball is a sport played with a ball and a hoop."
]

# Search query
query = "food with cheese"

# Generate embeddings
doc_embeddings = model.encode(documents)
query_embedding = model.encode([query])

# Compute similarity scores
scores = cosine_similarity(query_embedding, doc_embeddings)[0]

# Find best match
best_index = scores.argmax()

print("Query:", query)
print()
print("Most similar document:")
print(documents[best_index])
print()
print("Similarity score:", scores[best_index])