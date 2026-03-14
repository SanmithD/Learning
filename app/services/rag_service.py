from app.embeddings import create_embeddings
from app.vector_store import vector_search
from app.llm import generate_response
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()
client = MongoClient(os.getenv("MONGO_URI"))

db = client["learning"]
collection = db["documents"]

def retrieve_documents(query):
    query_embeddings = create_embeddings(query)

    ids = vector_search(query_embeddings)

    documents = []

    for i in ids:
        doc = collection.find_one({ "_id": int(i) })

        if doc:
            documents.append(doc["text"])
    
    return documents

def build_prompt(context, question): 

    context_text = "\n".join(context)

    prompt = f"""
Use the following context to answer the questions

Context:
{context_text}

Question: 
{question}

Answer:
"""
    return prompt

def rag_pipeline(question):
    context = retrieve_documents(question)

    prompt = build_prompt(context, question)

    response = generate_response(prompt)

    return response