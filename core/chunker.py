from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_docs(documents):
    try:
        splitter=RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks=[]
        for doc in documents:
            if len(doc.page_content)<=1000:
                chunks.append(doc)
            else:
                split_docs=splitter.split_documents([doc])
                chunks.extend(split_docs)
        print("Chunks processed successfully")
        print("Length of chunks:",len(chunks))
        return chunks
    except Exception as e:
        print("Error",e)
        raise e
            
        