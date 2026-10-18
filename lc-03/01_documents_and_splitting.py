# Script 01 — Documents + Text Splitting (RAG indexing, step 1 of 3)
#
# Indexing pipeline:  raw data → [Document] → [chunks] → embeddings → vector store
#                                 ^^^^^^^^^^^^^^^^^^^^^
#                                 this script covers this part
#
# [LC] Document Loaders:  https://python.langchain.com/docs/concepts/document_loaders/
# [LC] Text Splitters:    https://python.langchain.com/docs/concepts/text_splitters/
# [LC] Document API ref:  https://python.langchain.com/api_reference/core/documents/langchain_core.documents.base.Document.html

import json
from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

# ── 1. A Document ────────────────────────────────────────────
# [LC] Document is THE unit of data in RAG. It has two fields:
#        page_content: str  → the text that will be embedded and searched
#        metadata: dict     → extra info (ids, source, dates) — NOT embedded,
#                             but returned with results and usable for filtering
#
# [JS] Think of it as:  { pageContent: "...", metadata: { ... } }
doc = Document(
    page_content="Engine overheating in city traffic. Coolant fan suspected faulty.",
    metadata={"car_id": "CAR-002", "source": "manual-example"},
)
print("Single document:", doc, "\n")

# ── 2. "Loading" our JSON into Documents ─────────────────────
# [LC] LangChain has a JSONLoader, but it needs the extra `jq` package.
#      For a small JSON file, building Documents yourself is simple and very
#      common in real projects (you control exactly what text gets embedded).
#
# [PY] Path(__file__).parent → folder of this script (like __dirname in Node)
#      `with open(...) as f:`  → auto-closes the file (like try/finally)
data_path = Path(__file__).parent / "data" / "telemetry.json"
with open(data_path) as f:
    records = json.load(f)  # [JS] JSON.parse(fs.readFileSync(...))

print(f"Loaded {len(records)} records. First one:\n{records[0]}\n")

# ── 3. A Text Splitter ───────────────────────────────────────
# [LC] Why split? Embedding models and LLM context windows have limits, and
#      smaller focused chunks give more precise search results.
#
#      chunk_size    → max characters per chunk
#      chunk_overlap → characters repeated between neighbouring chunks, so a
#                      sentence cut at the boundary isn't lost
#
#      "Recursive" = tries to split on "\n\n", then "\n", then " ", then "" —
#      keeping paragraphs/sentences together when possible.
splitter = RecursiveCharacterTextSplitter(chunk_size=60, chunk_overlap=15)

long_doc = Document(
    page_content=(
        "Engine overheating in city traffic. Coolant fan suspected faulty. "
        "Driver reported steam from the bonnet after 20 minutes of idling. "
        "Temperature gauge reached the red zone twice."
    ),
    metadata={"car_id": "CAR-002"},
)

chunks = splitter.split_documents([long_doc])
for i, c in enumerate(chunks):  # [JS] chunks.forEach((c, i) => ...)
    print(f"chunk {i} ({len(c.page_content)} chars): {c.page_content!r}  meta={c.metadata}")

# ─────────────────────────────────────────────────────────────
# Try it yourself (Exercise 1) — see LC-03.md
# ─────────────────────────────────────────────────────────────

def record_to_document(rec: dict) -> Document:
    mydoc = Document(
        page_content = "Car CAR-002 at 45 km/h, engine 118°C, battery 12.4V, tires 32/32/32/31 psi. Errors: P0217. Notes: Engine overheating...",
        metadata={}
    )

    
