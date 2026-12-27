import chromadb
import redis

client = chromadb.Client() #this client is not persistent
# persist client.PersistentClient("path/to/chroma_db")

# create collection in dTB
collection = client.create_collection("my_new_collection")

# add data
data = [
    'This is a sentence.',
    'This is another sentence.',
    'And yet another sentence.'
]


def chunk_text_data(text, chunk_size=500, overlap=50):
    '''Chunk text into fixed size chunks with overlap'''
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        if end < len(text):
            last_period = chunk.rfind('.')
            if last_period > chunk_size * 0.7:
                chunk = chunk[:last_period + 1]
                end = start + last_period + 1
        chunk.append(chunk.strip)
        start = end - overlap
    return chunks
# chunking data
#fixed strategy = 500 char parts + 50 char overlap
# sentence based strategy = 1 sentence per chunk
# paragraph based strategy = 1 paragraph per chunk
# semantic based strategy = 1 semantic unit per chunk
# agentic strategy = 1 agentic unit per chunk

long_text = data[0] + " " + data[1] + " " + data[2]
chunked_text = chunk_text_data(long_text)


for i,d in enumerate(chunked_text):
    collection.add(
        documents=[d],
        metadatas=[{"source": "web"}],
        ids=[f'doc_{i+1}']
    )

# cached function

# graceful degradation
# if pipeline