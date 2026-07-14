import os
from datetime import datetime

from dotenv import load_dotenv

from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

from metadata_manager import (
    file_hash,
    file_exists,
    register_file
)

# =====================================
# ENVIRONMENT
# =====================================

load_dotenv()

# =====================================
# CONFIG
# =====================================

PERSIST_DIRECTORY = "db/chroma_db"

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

# =====================================
# VECTOR STORE
# =====================================

def get_vector_store():

    return Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=embeddings
    )


def vector_db_empty():

    try:
        db = get_vector_store()
        return db._collection.count() == 0

    except Exception:
        return True


# =====================================
# DOCUMENT LOADING
# =====================================

def load_file(path):

    extension = os.path.splitext(path)[1].lower()

    if extension == ".pdf":

        loader = PyPDFLoader(path)

    elif extension == ".docx":

        loader = Docx2txtLoader(path)

    elif extension == ".txt":

        loader = TextLoader(
            path,
            encoding="utf-8"
        )

    else:

        raise ValueError(
            f"Unsupported file type: {extension}"
        )

    return loader.load()


# =====================================
# CHUNKING
# =====================================

def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    return splitter.split_documents(
        documents
    )


# =====================================
# METADATA
# =====================================

def enrich_metadata(chunks, file_path):

    filename = os.path.basename(
        file_path
    )

    file_type = (
        os.path.splitext(filename)[1]
        .replace(".", "")
    )

    upload_time = str(
        datetime.now()
    )

    for i, chunk in enumerate(chunks):

        chunk.metadata["chunk_id"] = (
            f"{filename}_{i}"
        )

        chunk.metadata["document_name"] = (
            filename
        )

        chunk.metadata["file_type"] = (
            file_type
        )

        chunk.metadata["upload_time"] = (
            upload_time
        )

    return chunks


# =====================================
# PROCESS FILE
# =====================================

def process_file(file_path):

    if not os.path.exists(file_path):

        return (
            f"File not found: {file_path}"
        )

    hash_value = file_hash(
        file_path
    )

    if file_exists(hash_value):

        return (
            f"Duplicate file skipped: "
            f"{os.path.basename(file_path)}"
        )

    documents = load_file(
        file_path
    )

    chunks = split_documents(
        documents
    )

    chunks = enrich_metadata(
        chunks,
        file_path
    )

    db = get_vector_store()

    db.add_documents(chunks)

    register_file(
        hash_value,
        os.path.basename(file_path)
    )

    return (
        f"{os.path.basename(file_path)} "
        f"indexed successfully "
        f"({len(chunks)} chunks)"
    )


# =====================================
# DEFAULT DOCUMENT
# =====================================

def load_default_document():

    default_doc = os.path.join(
        "docs",
        "HDFC-Surgicare-Plan-101N043V01.pdf"
    )

    if not os.path.exists(default_doc):

        return (
            "Default document not found."
        )

    if vector_db_empty():

        return process_file(
            default_doc
        )

    return (
        "Default document already indexed."
    )


# =====================================
# MAIN
# =====================================

if __name__ == "__main__":

    result = load_default_document()

    print(result)