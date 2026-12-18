import os
from pathlib import Path
from typing import Literal
from dotenv import load_dotenv

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from langchain_core.tools import tool

load_dotenv()

NOTES_DIR = "./notes"
API_KEY = os.getenv("OPENAI_API_KEY")
os.makedirs(NOTES_DIR, exist_ok=True)

documents = SimpleDirectoryReader(NOTES_DIR).load_data()
index = VectorStoreIndex.from_documents(documents)
retriever = index.as_retriever(similarity_top_k=3)

@tool
def search_notes(query: str) -> str:
    """ Search Personal study notes for relevant context within the notes (definitions, concepts, or past notes.
    If the returned snippets lack detail, call this tool again with different keywords. """

    nodes = retriever.retrieve(query)
    if not nodes:
        return "No relevant context in the Notes"

    results = []
    for i,n in enumerate(nodes, start=1):
        source = n.node.metadata.get("file_name", "Unknown")
        score = f"{n.score:.2f}" if n.score is not None else "n/a"
        results.append(
            f"[{i}] Source: {source} (score: {score})\n{n.node.get_content()}"
        )

    return "\n\n---\n\n".join(results)


@tool 
def save_summary(filename: str, content: str):
    """ Save a study cheat-sheet or a Markdown summary to a local file """
    