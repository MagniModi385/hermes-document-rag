from langchain_chroma import Chroma
from . import embed
def get_retriever():
    embeddings=embed.get_embedding_model()
    vector_store=Chroma(
        persist_directory="chroma_db",
        embedding_function=embeddings
    )
    retriever = vector_store.as_retriever(
        search_kwargs={
            "k": 3
        }
    )
    return retriever