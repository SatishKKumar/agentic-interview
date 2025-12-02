
from chromadb import Client
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

embedder = SentenceTransformer("all-MiniLM-L6-v2")

chroma = Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory="./chroma"))

collection = chroma.get_or_create_collection("interview")

def add_transcript_chunks(chunks):
    embeddings = embedder.encode(chunks).tolist()
    ids = [f"chunk_{i}" for i in range(len(chunks))]
    collection.add(documents=chunks, embeddings=embeddings, ids=ids)
