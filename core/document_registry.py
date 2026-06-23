import json
import os
import hashlib
REGISTRY_PATH = "processed_files.json"
VECTOR_STORE_PATH = "chroma_db"
VECTOR_STORE_INDEX_FILE = os.path.join(
    VECTOR_STORE_PATH,
    "chroma.sqlite3"
)

def calculate_file_hash(path):
    with open(path, "rb") as f:
        return hashlib.md5(
            f.read()
        ).hexdigest()
        
def load_registry():
    if not os.path.exists(REGISTRY_PATH):
        return {}
    with open(REGISTRY_PATH, "r") as f:
        return json.load(f)

def save_registry(registry):
    with open(REGISTRY_PATH, "w") as f:
        json.dump(
            registry,
            f,
            indent=4
        )

def is_vector_store_available():
    if not os.path.isdir(VECTOR_STORE_PATH):
        return False
    if not os.path.exists(VECTOR_STORE_INDEX_FILE):
        return False
    return any(
        entry != "chroma.sqlite3"
        for entry in os.listdir(VECTOR_STORE_PATH)
    )

def is_document_processed(path):
    registry = load_registry()
    file_hash = calculate_file_hash(path)
    if file_hash not in registry:
        return False
    if not is_vector_store_available():
        registry.pop(file_hash, None)
        save_registry(registry)
        return False
    return True

def add_document(path):
    registry = load_registry()
    file_hash = calculate_file_hash(path)
    registry[file_hash] = {
        "path": path
    }
    save_registry(registry)
