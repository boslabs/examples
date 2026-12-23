"""Convert PDFs (including scanned ones) into RAG-ready Markdown chunks.

pip install "apify-client>=3"
export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
"""
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run = client.actor("bos_labs/document-to-markdown-rag").call(
    run_input={
        "urls": [
            "https://arxiv.org/pdf/1706.03762",       # text PDF
            "https://www.irs.gov/pub/irs-pdf/p1.pdf",  # government PDF
        ],
        "chunking": True,
        "chunkSizeTokens": 800,
        "chunkOverlapTokens": 80,
        "ocr": True,  # turn on for scanned PDFs and images; charged per OCR page
    }
)

for doc in client.dataset(run.default_dataset_id).iterate_items():
    if doc["status"] != "ok":
        print("failed:", doc["url"], doc.get("error"))
        continue
    print(doc["title"], "-", doc["chunkCount"], "chunks")
    for chunk in doc["chunks"]:
        # Send chunk["text"] to your embedding model; keep headingPath as metadata.
        pass
