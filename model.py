import ollama
import mlflow

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


def log_query(question):

    mlflow.set_experiment(
        "AI_Workflow_Assistant"
    )

    with mlflow.start_run():

        mlflow.log_param(
            "question",
            question
        )


def ask(question):

    # Track query
    log_query(question)

    # Load embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    # Load vector database
    db = Chroma(
        persist_directory="vectorstore",
        embedding_function=embeddings
    )

    # Search relevant chunks
    docs = db.similarity_search(
        question,
        k=3
    )

    # Build context
    context = "\n\n".join(
        [
            doc.page_content
            for doc in docs
        ]
    )

    prompt = f"""
You are an AI assistant.

Answer ONLY using the context.

Context:
{context}

Question:
{question}
"""

    # Call Ollama
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response[
        "message"
    ][
        "content"
    ]