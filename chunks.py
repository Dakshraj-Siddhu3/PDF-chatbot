def chunkmaker(text,chunk_size,overlap):
    words = text.split()
    n = len(words)
    steps = 0
    chunks =[]
    while(steps<n):
        chunk = words[steps:steps+chunk_size]
        chunks.append(" ".join(chunk))
        steps += chunk_size-overlap

    return chunks



    
