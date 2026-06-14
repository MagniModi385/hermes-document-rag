from fastapi import FastAPI,Response
from pydantic import BaseModel
from core import injest as injestor

app=FastAPI()

@app.get("/health")
def health():
    return Response("Server is healthy")
@app.post("/upload/{path:path}")
def upload(path: str):
    try:
        documents=injestor.unstructured_loader(path)
        print(type(documents))
        for doc in documents:
            if doc.metadata["category"]=="Table":
                print("----Page content----")
                print(doc.page_content[:500])
                # print("----MetaData----")
                # print(documents.metadata[:10])
        return Response("OK")
    except Exception as e:
        return Response(e)
    
    



    