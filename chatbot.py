import time

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from retriever import create_retriever
load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0
)

retriever = create_retriever()


def ask_question(question):

    start = time.time()

    docs = retriever.invoke(question)

    retrieval_time = round(
        time.time() - start,
        2
    )

    context = ""

    sources = []

    for doc in docs:

        context += doc.page_content + "\n"

        source = doc.metadata.get(
            "source",
            "Unknown"
        )

        page = doc.metadata.get(
            "page",
            "NA"
        )

        sources.append(
            f"{source} | Page {page}"
        )

    prompt = f"""
You are an enterprise policy assistant.

Rules:
1. Only answer from context.
2. Never hallucinate.
3. If answer missing say:
"I could not find that information."

Question:
{question}

Context:
{context}
"""

    llm_start = time.time()

    response = llm.invoke(
        [HumanMessage(content=prompt)]
    )

    llm_time = round(
        time.time() - llm_start,
        2
    )

    answer = response.content

    answer += "\n\n---\n"

    answer += (
        f"Retrieval Time: {retrieval_time}s\n\n"
    )

    answer += (
        f"LLM Time: {llm_time}s\n\n"
    )

    answer += "Sources:\n"

    for src in set(sources):
        answer += f"- {src}\n"

    return answer