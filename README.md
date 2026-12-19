# Study Notes Assistant

A CLI assistant that answers questions from your own study notes and can save cheat-sheets as Markdown. The models run locally through [Ollama](https://ollama.com), so no API key is needed.

## Features

- Searches your notes by meaning, not just by exact words
- Looks up study topics in your notes before answering
- Is instructed to say "Your notes don't cover this." when a topic is missing
- Saves summaries to `summaries/` when you ask
- Remembers the conversation until you exit

## How it works

```mermaid
flowchart LR
    U[You] --> A[Agent<br/>qwen2.5:7b]
    A -->|study topic| S[search_notes]
    A -->|save request| W[save_summary]
    S --> A
    W --> A
    S -.-> N[(notes/)]
    W -.-> M[(summaries/)]
    A --> R[Reply]
```

1. At startup, LlamaIndex reads every file in `notes/` and builds an in-memory index using `nomic-embed-text` embeddings.
2. Your message goes to a LangGraph agent, which either replies or calls a tool.
3. `search_notes` returns the three closest passages, and the agent answers from them.

## Requirements

- Python 3 (developed on 3.14)
- [Ollama](https://ollama.com/download), installed and running
- About 5 GB of disk space for the models
- About 6 GB of free memory for the chat model

A GPU is optional, but replies can take several minutes without one.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Darshik924/notes-assistant.git
   cd notes-assistant
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, activate it with `.venv\Scripts\activate`.

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Download the models:

   ```bash
   ollama pull qwen2.5:7b
   ollama pull nomic-embed-text
   ```

## Usage

1. Put at least one readable file, such as a PDF, `.txt` or `.md`, in `notes/`. Create the folder if it doesn't exist.

2. Start the assistant from the project folder:

   ```bash
   python main.py
   ```

3. Ask a question at the `You$` prompt:

   ```text
   You$ How to check if a relation is a Transitive Relation ?
   You$ Search my notes on Transitive relation and save a cheat-sheet as transitive_relation.md
   ```

4. Type `exit` or `quit` to stop.

Restart the assistant after changing your notes, because the index is built only at startup. Saving to an existing filename overwrites that file.

## Configuration

| Setting             | Location                            | Default            |
| ------------------- | ----------------------------------- | ------------------ |
| Chat model          | `MODEL_NAME` in `tool.py`           | `qwen2.5:7b`       |
| Embedding model     | `Settings.embed_model` in `tool.py` | `nomic-embed-text` |
| Notes folder        | `NOTES_DIR` in `tool.py`            | `./notes`          |
| Summaries folder    | `SUMMARY_DIR` in `tool.py`          | `./summaries`      |
| Passages per search | `similarity_top_k` in `tool.py`     | `3`                |
| Context window      | `num_ctx` in `agent.py`             | `8192`             |
| Assistant rules     | `SYSTEM_PROMPT` in `agent.py`       |                    |

`main.py` has the same the folder and model settings. Keep its folder values in sync with `tool.py`.

Any replacement chat model must support tool calling.

## Project structure

```text
.
├── main.py            # Command-line chat loop
├── agent.py           # LangGraph agent and system prompt
├── tool.py            # Notes index, search_notes and save_summary
├── requirements.txt   # Python dependencies
├── notes/             # Your study notes
└── summaries/         # Saved cheat-sheets
```

## Troubleshooting

**`model '...' not found (status code: 404)`**
Run `ollama list` and make sure `MODEL_NAME` matches the installed name, including the tag. Ollama treats `qwen2.5` as `qwen2.5:latest`, which is different from `qwen2.5:7b`.

**Connection refused**
Ollama isn't running. Open the Ollama app or run `ollama serve`.

**Error about no files found in `notes`**
Add at least one readable file to `notes/`, then start again.

**Slow replies**
Run `ollama ps` while the assistant is replying to see whether the model is using the CPU or GPU. On a CPU, try a smaller model that supports tool calling.

**"Sorry, I couldn't complete that", or no file after a save request**
The model's tool call was probably invalid, so nothing was saved. Ask again with the topic and a filename.

## Note

Notes are processed by your local Ollama server. The `notes/` and `summaries/` folders are not ignored by Git, so add them to `.gitignore` if you don't want to commit their contents.

The sample notes and summaries in the repository are AI-generated (made using NoteFuse AI) and purely for testing purposes only, I do not own them. In the sample test we have asked it to save a cheat-sheet.
