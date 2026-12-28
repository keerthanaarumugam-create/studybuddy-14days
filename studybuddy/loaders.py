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


def load_all(folder_path: str = "data"):
    documents = []
    if not os.path.exists(folder_path):
        print(f"Folder '{folder_path}' not found.")
        return documents

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if not os.path.isfile(file_path):
            continue

        lower_name = filename.lower()
        if lower_name.endswith(".pdf"):
            documents.extend(load_pdf(file_path))
        elif lower_name.endswith(".txt"):
            documents.extend(load_txt(file_path))

    return documents
