import json
import faiss
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def embed_texts(texts):
    resp = client.embeddings.create(model="text-embedding-3-small", input=texts)
    return np.array([d.embedding for d in resp.data], dtype="float32")


def build_index(source_file="data/sources.json", index_file="data/embeddings.faiss"):
    with open(source_file, "r", encoding="utf-8") as f:
        sources = json.load(f)
    texts = [s["text"] for s in sources]
    vectors = embed_texts(texts)

    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)
    faiss.write_index(index, index_file)
    return sources


def search(query, top_k=3, source_file="data/sources.json", index_file="data/embeddings.faiss"):
    with open(source_file, "r", encoding="utf-8") as f:
        sources = json.load(f)

    index = faiss.read_index(index_file)
    query_vec = embed_texts([query])
    D, I = index.search(query_vec, top_k)
    return [sources[i] for i in I[0]]
