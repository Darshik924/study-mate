import os
from pathlib import Path

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from llama_index.embeddings.ollama import OllamaEmbedding

from agent import graph

# Note: if you want to change configs then change in both ./main.py and ./tool.py
NOTES_DIR = "./notes"
SUMMARY_DIR = Path("./summaries")
SUMMARY_DIR.mkdir(exist_ok=True)
MODEL_NAME = "qwen2.5"
os.makedirs(NOTES_DIR, exist_ok=True)

def main():
    print("Smart study notes assistant Ready! Type 'exit' to quit\n")

    conversation = []

    while True:
        user_input = input("You$ ").strip()
        if user_input.lower() in ("exit", "quit"):
            break
        if not user_input:
            continue            

        conversation.append(HumanMessage(content=user_input))
        result = graph.invoke(
            {"messages":conversation},
            {"recursion_limit":12},
        )
        conversation = result["messages"]
        print(f"\nAssistant$ {conversation[-1].content}\n")

if __name__ == "__main__":
    main()