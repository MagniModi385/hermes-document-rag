from langchain_community.document_loaders import PyMuPDFLoader
from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_core.documents import Document
import pdfplumber
def loader(path: str) -> list:
    try:
        loader=PyMuPdfLoader(path)
        documents=loader.load()
        print("Documents loaded successfully ")
        print("Length of document",len(documents))
        return documents
    except Exception as e:
        print(e)
def unstructured_loader(path:str):
    try:
        loader = UnstructuredPDFLoader(
        path,
        mode="elements",
        strategy="hi_res",
        infer_table_structure=True,
        languages=["eng"]
        )
        documents=loader.load()
        print("Documents loaded successfully ")
        print("Length of document",len(documents))
        return documents
    except Exception as e:
        print("Error",e)
        raise e
def table_loader(path):
    def create_document_text(row):
        text=""
        for key, value in row.items():
            if value:
                text += f"{key}: {value}\n"
        return text
    try:
        documents=[]
        with pdfplumber.open(path) as pdf:
            for page_number, page in enumerate(pdf.pages,start=1):
                tables=page.extract_tables()
                for table in tables:
                    if not table:
                        continue
                    headers=table[0]
                    rows=table[1:]
                    for row in rows:
                        if row is None:
                            continue
                        if all(cell is None for cell in row):
                            continue
                        row_data={}
                        for header, value in zip(headers, row):
                            if header:
                                row_data[header] = value
                        content=create_document_text(row_data)
                        document = Document(
                        page_content=content,
                        metadata={
                            "source": path,
                            "page": page_number
                        }
                    )
                    documents.append(document)
        return documents
    except Exception as e:
        print("Error",e)
        raise e

    