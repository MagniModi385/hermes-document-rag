from langchain_chroma import Chroma
from . import embed 
import hashlib
#Why do we use hashlib? We create unique id's for our document so that chroma db does not store duplicates
# even in case of path change, the content is encoded and made into page id's
def generate_id(doc):
    raw = (
        doc.metadata.get("source","")
        +
        str(doc.metadata.get("page",""))
        +
        doc.metadata.get("question_no","")
        +
        doc.page_content
    )
    # Why raw contains metadata and page content? It is to cover the fact that the questions can be same across
    # different pdf's so we uniquely hash them.
    return hashlib.md5(
        raw.encode("utf-8")
    ).hexdigest()

def create_vector_store(chunks):
    
    embeddings=embed.get_embedding_model()
    ids = [
    generate_id(doc)
    for doc in chunks
]
    vector_store=Chroma.from_documents(
        embedding=embeddings,
        documents=chunks,
        ids=ids,
        persist_directory="chroma_db"
    )
    print("Chroma db collection count",vector_store._collection.count())
    return vector_store
