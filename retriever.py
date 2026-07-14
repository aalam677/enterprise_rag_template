from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_openai import (
    OpenAIEmbeddings,
    ChatOpenAI
)

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-large"
)

db = Chroma(
    persist_directory="db/chroma_db",
    embedding_function=embeddings
)

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0
)

def create_retriever():

    retriever = db.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 6,
            "fetch_k": 20
        }
    )

    return retriever