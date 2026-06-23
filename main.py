from fastapi import FastAPI,Response
from pydantic import BaseModel
from core import injest,chunker,vector_store,document_registry,retriever

app=FastAPI()

@app.get("/health")
def health():
    return Response("Server is healthy")
@app.post("/upload/{path:path}")
def upload(path: str):
    try:
        if document_registry.is_document_processed(path):
            return {
                "message":"Already indexed"
            }
        documents=injest.table_loader(path)
        print("Length of Documents",len(documents)) 
        chunks=chunker.chunk_docs(documents)
        vectorstore=vector_store.create_vector_store(chunks)
        document_registry.add_document(path)
        return Response("OK")
    except Exception as e:
        return Response(e)
@app.get("/query")
def query(q:str):
    retrieve_r=retriever.get_retriever()
    docs=retrieve_r.invoke(q)
    return {
        "results":[

            {
              "content":doc.page_content,
              "metadata":doc.metadata
            }

            for doc in docs
        ]
    }
    



    
