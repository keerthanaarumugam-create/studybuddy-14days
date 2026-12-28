import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_pdf(file_path: str):
    try:
        loader = PyPDFLoader(file_path)
        return loader.load()
    except Exception as e:
        print(f"Skipping invalid PDF '{file_path}': {e}")
        return []


def load_txt(file_path: str):
    try:
        loader = TextLoader(file_path, encoding="utf-8")
        return loader.load()
    except Exception as e:
        print(f"Skipping invalid text file '{file_path}': {e}")
        return []


def load_all(path: str = "data"):
    documents = []
    if not os.path.exists(path):
        print(f"Path '{path}' not found.")
        return documents

    # Handle single file path directly
    if os.path.isfile(path):
        lower_name = path.lower()
        if lower_name.endswith(".pdf"):
            return load_pdf(path)
        elif lower_name.endswith(".txt"):
            return load_txt(path)
        return documents

    # Handle directory path
    for filename in os.listdir(path):
        file_path = os.path.join(path, filename)
        if not os.path.isfile(file_path):
            continue

        lower_name = filename.lower()
        if lower_name.endswith(".pdf"):
            documents.extend(load_pdf(file_path))
        elif lower_name.endswith(".txt"):
            documents.extend(load_txt(file_path))

    return documents
