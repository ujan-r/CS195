import os
import random

import numpy as np
from openai import OpenAI


def embed(words: list[str]) -> np.ndarray:
    client = OpenAI(api_key=os.environ['OPENAI_KEY'])
    resp = client.embeddings.create(
        model='text-embedding-3-large',
        input=words,
    )
    return np.array([word.embedding for word in resp.data], dtype=np.float32)


def cosine_similarity(X, Y):
    return np.dot(X, Y) / (np.linalg.norm(X) * np.linalg.norm(Y))


with open('corpus.txt') as f:
    words = f.read().splitlines()

corpus = random.sample(words, k=2048)
embeddings = embed(corpus)

generated = []
while len(set(generated)) != 16:
    generated = []
    for _ in range(4):
        dimensions = random.sample(range(len(embeddings[0])), k=2)
        ids = np.argsort([np.prod(embedding[dimensions]) for embedding in embeddings])[::-1][:10]
        seed = random.choice(ids)
        words = np.argsort([cosine_similarity(embeddings[seed], embeddings[i]) for i in ids])[::-1][:4]
        generated.extend(ids[i] for i in words)

with open('site/words.txt', 'w') as f:
    for id in generated:
        print(corpus[id], file=f)
