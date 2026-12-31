# LC-03 Script 03 — Prove the artifact works: load index + query
#
# This script is the CONSUMER. Notice: it never touches the raw JSON,
# never splits anything — it only loads the saved index. That's the
# whole point of an indexing pipeline: heavy work offline, cheap query online.
#
# Run:  python lc-03/03_query_index.py   (from the What-An-L root)

from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

INDEX_DIR = "lc-03/faiss_index"
EMBED_MODEL = "nomic-embed-text"


def main() -> None:
    embeddings = OllamaEmbeddings(model=EMBED_MODEL)

    # TODO: load the saved index:
    #   FAISS.load_local(INDEX_DIR, embeddings, allow_dangerous_deserialization=True)
    # (the flag exists because FAISS uses pickle — only load indexes you built)
    index = ...

    queries = [
        "my laptop won't charge",
        "can't log into my email after vacation",
        "office internet keeps dropping",   # note: not a literal phrase in the data
        "paswrod resett",                    # note: deliberate typos — Exercise 4 Q2
    ]

    for q in queries:
        print(f"\n=== query: {q} ===")
        # TODO: results = index.similarity_search(q, k=3)
        results = ...
        for doc in results:
            print(f"  {doc.metadata['article_id']} ({doc.metadata['category']}): {doc.page_content[:80]}...")


if __name__ == "__main__":
    main()
