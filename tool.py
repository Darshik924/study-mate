import os
from pathlib import Path

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from llama_index.embeddings.ollama import OllamaEmbedding

NOTES_DIR = "./notes"
SUMMARY_DIR = Path("./summaries")
SUMMARY_DIR.mkdir(exist_ok=True)
MODEL_NAME = "qwen2.5"
os.makedirs(NOTES_DIR, exist_ok=True)

Settings.embed_model = OllamaEmbedding(model_name="nomic-embed-text")

documents = SimpleDirectoryReader(NOTES_DIR).load_data()
index = VectorStoreIndex.from_documents(documents)
retriever = index.as_retriever(similarity_top_k=3)

# A @tool function is called with .invoke and a dict:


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
    """ Save a study cheat-sheet or a Markdown summary to a local file 
    Use this Only when the user asks to save or export something """
    if not content.strip():
        return "error: content is empty. Call search_notes first, then save the full Markdown text."

    name = Path(filename).name
    if not name:
        return "error: please provide a valid filename\n"
    if not name.endswith(".md"):
        name += ".md"

    pathh = SUMMARY_DIR / name # '/' operator joins two paths automatically handles separating them
    try:
        pathh.write_text(content, encoding="utf-8")
    except OSError as err:
        return f"error saving file: {err}"

    return f"Saved summary to {pathh}"