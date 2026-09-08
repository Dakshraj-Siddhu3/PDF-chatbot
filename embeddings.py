def embeddings(chunks,model):
    chunk_vector = model.encode(chunks)
    return chunk_vector 

