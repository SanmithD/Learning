import nltk

nltk.download("punkt_tab")

def chunk_text(text, chunk_size=500):

    sentences = nltk.sent_tokenize(text)

    chunks = []
    current_chunk = ""

    for sentence in sentences:

        if len(current_chunk) + len(sentence) < chunk_size:
            current_chunk += " " + sentence
        else:
            chunks.append(current_chunk.strip())
            current_chunk = sentence
        
    if current_chunk:
        chunks.append(current_chunk)

    return chunks
