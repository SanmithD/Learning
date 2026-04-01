from app.embeddings import create_embeddings
from app.vector_store import vector_search
from app.llm import generate_response
from pymongo import MongoClient
from dotenv import load_dotenv
from app.services.memory_service import get_history, save_message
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

    keyword = search_keyword(query)

    combined = documents + keyword
    
    return combined

def build_prompt(context, question, history): 

    context_text = "\n".join(context)

    prompt = f"""
Use the following context to answer the questions

Context:
{context_text}

Chat History:
{history}

Question: 
{question}

Answer:
"""
    return prompt

def rag_pipeline(question, session_id):

    history = get_history(session_id)

    context = retrieve_documents(question)

    prompt = build_prompt(context, question, history)

    response = generate_response(prompt)

    save_message(session_id, "user", question)
    save_message(session_id, "assistant", response)

    return response


def search_keyword(text):

    result = collection.find({
        "$text": {
            "$search": text
        }
    }).limit(3)

    docs = []

    for r in result:

        docs.append(r["text"])

    return docs