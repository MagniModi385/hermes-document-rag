from langchain_community.document_loaders import PyMuPDFLoader
from langchain_community.document_loaders import UnstructuredPDFLoader
from langchain_core.documents import Document
import pdfplumber


def _clean_cell(value):
    if value is None:
        return ""
    return value.replace("\n", " ").strip()

def loader(path: str) -> list:
    try:
        loader=PyMuPDFLoader(path)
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
def table_loader(path: str):
    try:
        documents = []
        headers = None
        current_unit = None
        current_topic = None
        last_question_no = None

        with pdfplumber.open(path) as pdf:
            for page_no, page in enumerate(pdf.pages, start=1):
                tables = page.extract_tables()
                for table in tables:
                    # find header row
                    start_index = 0
                    for row in table:
                        if row and "Question_Text" in row:
                            headers = row
                            start_index = table.index(headers) + 1
                            break
                    if headers is None:
                        continue
                    rows = table[start_index:]
                    for row in rows:
                        if not row:
                            continue
                        normalized_row = [_clean_cell(value) for value in row]
                        first_cell = normalized_row[0]
                        # store unit
                        if first_cell and first_cell.startswith("UNIT"):
                            current_unit = first_cell
                            continue
                        # store topic
                        if first_cell and first_cell.startswith("TOPIC"):
                            current_topic = first_cell
                            continue
                        if (
                            not first_cell
                            and len(normalized_row) > 2
                            and normalized_row[1].isdigit()
                            and normalized_row[2]
                            and last_question_no is not None
                        ):
                            first_cell = str(last_question_no + 1)
                            normalized_row[0] = first_cell
                        # actual question rows start with Sr No
                        if not first_cell or not first_cell.isdigit():
                            continue
                        data = {}
                        for key, value in zip(headers, normalized_row):
                            data[_clean_cell(key)] = value
                        last_question_no = int(first_cell)

                        content = f"""
    Question:
    {data["Question_Text"]}

    Options:
    A) {data["Option A"]}
    B) {data["Option B"]}
    C) {data["Option C"]}
    D) {data["Option D"]}
    Correct Answer:
    {data["MCQ Answer"]}
    """
                        document = Document(
                            page_content=content,
                            metadata={
                                "source": path,
                                "page": page_no,
                                "question_no": data["Sr No"],
                                "unit_number": data["Unit Number"],
                                "marks": data["Marks"],
                                "unit": current_unit,
                                "topic": current_topic,
                            },
                        )
                        documents.append(document)
        print("Documents loaded successfully")
        return documents
    except Exception as e:
        print("Error",e)
        raise e
