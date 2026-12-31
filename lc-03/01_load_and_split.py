# LC-03 Script 01 — Load raw KB articles → Documents → split into chunks
#
# This is the offline "ingest" step of an indexing job. In a real system
# the input could be a CMS export, Confluence dump, or a documents table;
# here it's a JSON file of helpdesk articles.
#
# Run:  python lc-03/01_load_and_split.py   (from the What-An-L root)

import json
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

DATA_PATH = Path("lc-03/data/kb_articles.json")


def load_records() -> list[Document]:
    """Turn each raw JSON article into a LangChain Document.

    A Document = page_content (the text that gets embedded) + metadata
    (facts that travel alongside, e.g. for citations/filtering later).
    """
    records = json.loads(DATA_PATH.read_text())

    docs = []
    for r in records:
        # TODO: create a Document for each article.
        #   page_content: combine "title" + "body" (title carries meaning too!)
        #   metadata: carry "article_id", "category", "title"
        # Hint: Document(page_content=..., metadata={...})
        # Why metadata at all? Think about Exercise 1 question 1 in LC-03.md.
        docs.append(...)  # <-- your code here

    return docs


def split_documents(docs: list[Document]) -> list[Document]:
    """Split Documents into smaller chunks.

    TODO: create a RecursiveCharacterTextSplitter with
      chunk_size=200, chunk_overlap=40
    then call its method that splits a list of documents.
    Hint: the method name is split_documents().
    """
    splitter = ...  # TODO
    return splitter.split_documents(docs)


if __name__ == "__main__":
    docs = load_records()
    print(f"loaded {len(docs)} documents")
    print("--- example doc ---")
    print(docs[0])

    chunks = split_documents(docs)
    print(f"\nsplit into {len(chunks)} chunks")
    print("--- first 3 chunks ---")
    for c in chunks[:3]:
        print(repr(c.page_content))
        print("metadata:", c.metadata)
        print()
