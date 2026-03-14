import faiss
import numpy as np

dimension = 384
index = faiss.IndexFlatL2(dimension)

def add_vector(vector):
    index.add(np.array([vector]))

def vector_search(query_vector, k=3):
    
    query = np.array([query_vector])

    distance, ids = index.search(query, k)

    return ids[0]