import pickle
from pathlib import Path

from rank_bm25 import BM25Okapi

from rag.loader import DocumentLoader
from rag.splitter import DocumentSplitter


class BM25Indexer:

    def __init__(self):

        self.loader = DocumentLoader()
        self.splitter = DocumentSplitter()

        self.base_path = Path(__file__).resolve().parent

    def build(self):

        documents = self.loader.load_documents()

        if not documents:
            print("No documents found.")
            return

        chunks = self.splitter.split(documents)

        corpus = [
            chunk.page_content.split()
            for chunk in chunks
        ]

        bm25 = BM25Okapi(corpus)

        with open(self.base_path / "bm25.pkl", "wb") as f:
            pickle.dump(bm25, f)

        with open(self.base_path / "documents.pkl", "wb") as f:
            pickle.dump(chunks, f)

        print(f"Indexed {len(chunks)} chunks.")


def rebuild_bm25():
    """
    Rebuild the BM25 index after new documents are uploaded.
    """
    BM25Indexer().build()


if __name__ == "__main__":
    rebuild_bm25()