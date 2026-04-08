import os
import faiss
import numpy as np

dimension = 384
index_file = "vector.index"

if os.path.exists(index_file):
    index = faiss.read_index(index_file)
    print("FAISS index loaded")
else: 
    index = faiss.IndexFlatL2(dimension)
    print("FAISS index created")

def add_vector(vector, doc_id):
    global index

    vec = np.array([{
        "id": doc_id,
        "vector": vector
    }]).astype("float32")

    index.add(vec)

    save_index()

def vector_search(query_vector, k=3):
    
    query = np.array([query_vector]).astype("float32")

    distance, ids = index.search(query, k)

    return ids[0]

def save_index():
    faiss.write_index(index, index_file)