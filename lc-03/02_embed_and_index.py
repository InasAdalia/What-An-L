# LC-03 Script 02 — Chunks → embeddings → FAISS index on disk
#
# The output (faiss_index/) is the consumable product of this offline job —
# in a real system it's a managed index synced from a chunks table or
# a vector DB collection. Another process (Day 5-6 retriever) will load it
# without ever re-embedding — that's why it must persist.
#
# Prereq: `ollama serve` running, `ollama pull nomic-embed-text` done.
# Run:  python lc-03/02_embed_and_index.py   (from the What-An-L root)

import importlib.util

from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

# Reuse yesterday's functions instead of copy-pasting — same as AIRFD
# pipelines importing shared modules.
spec = importlib.util.spec_from_file_location("step01", "lc-03/01_load_and_split.py")
step01 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(step01)

INDEX_DIR = "lc-03/faiss_index"
EMBED_MODEL = "nomic-embed-text"


def main() -> None:
    docs = step01.load_records()
    chunks = step01.split_documents(docs)
    print(f"{len(chunks)} chunks to embed")

    # TODO: create the embedding model:
    #   embeddings = OllamaEmbeddings(model=EMBED_MODEL)
    embeddings = ...

    # Sanity check — embed ONE text and look at the vector.
    # TODO: call embeddings.embed_query("laptop won't charge") and print len(vec).
    # Exercise 3 Q1 asks what this number means.

    # TODO: build the FAISS index from all chunks:
    #   index = FAISS.from_documents(chunks, embeddings)
    index = ...

    # TODO: persist it — index.save_local(INDEX_DIR)
    # Why persist? Exercise 3 Q2: a pipeline produces an artifact for consumers.

    print(f"index saved to {INDEX_DIR}")


if __name__ == "__main__":
    main()
