from app.embeddings import create_embeddings
from app.vector_store import add_vector
from app.utils.chunker import chunk_text
from app.utils.pdf_reader import read_pdf
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

connection_string = os.getenv("MONGO_URI")
client = MongoClient(connection_string)

db = client["learning"]
collection = db["documents"]

def ingest_text(text):

    embeddings = create_embeddings(text)

    result = collection.insert_one({
        "text": text
    })

    add_vector(embeddings, result.inserted_id)

    return str(result.inserted_id)

def ingest_pdf(file_path):

    text = read_pdf(file_path)

    chunks = chunk_text(text)

    for chunk in chunks:

        embeddings = create_embeddings(chunk)

        result = collection.insert_one({
            "text": chunk
        })

        add_vector(embeddings, result.inserted_id)

    return {
        "chunk_added": len(chunks)
    }