from sklearn.metrics.pairwise import cosine_similarity

def retrieve(question, chunks, embeddings, top_k,model):
    question_embedding = model.encode([question])#[] because cosine_similarity needs [items,vector dimensions]
    similarity = cosine_similarity(question_embedding,embeddings) #it returns a 2d array
    top_indices = similarity[0].argsort()[::-1][:top_k] 

    result = [chunks[i] for i in top_indices]
    return result

