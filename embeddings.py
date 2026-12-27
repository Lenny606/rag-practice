import numpy as np
from sentence_transformers import SentenceTransformer 


model = SentenceTransformer('all-MiniLM-L6-v2')

senteces = [
    "The cat sat on the mat.",
    "A feline rested upon the rug.",
    "The dog chased the ball.",
    "A canine pursued the sphere."
]

embeddings = model.encode(senteces)

# calc similarity
similarity_1_2 = np.dot(embeddings[0], embeddings[1])
similarity_1_3 = np.dot(embeddings[0], embeddings[2])
similarity_1_4 = np.dot(embeddings[0], embeddings[3])

print(f"Similarity between sentence 1 and 2: {similarity_1_2}")
print(f"Similarity between sentence 1 and 3: {similarity_1_3}")
print(f"Similarity between sentence 1 and 4: {similarity_1_4}")