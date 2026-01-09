from pinecone import Pinecone,ServerlessSpec
from dotenv import load_dotenv
load_dotenv()
import os

pc = Pinecone(api_key=os.getenv("PINECONE_KEY"))

index_name = "palm-mind-task"
dimension = 768
def get_index()->str:
    if index_name not in pc.list_indexes().names():
        pc.create_index(
            name = index_name,
            dimension= dimension,
            metric= 'cosine',
            spec= ServerlessSpec(
                cloud="aws",
                region='us-east-1'
            )
        )
        print(f"Index '{index_name}' created!")
        return pc.Index(index_name)
        
    else:
        print(f"Index '{index_name}' already exists.")
        return pc.Index(index_name)
    
print(f"Connected to index '{index_name}'")
