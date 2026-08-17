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

        self.bm25_path = self.base_path / "bm25.pkl"
        self.documents_path = self.base_path / "documents.pkl"

    # --------------------------------
    # Build complete BM25 index
    # --------------------------------
    def build(self):

        documents = self.loader.load_documents()

        if not documents:
            print("No documents found.")
            return 0

        chunks = self.splitter.split(documents)

        if not chunks:
            print("No chunks created.")
            return 0

        self._save_index(chunks)

        return len(chunks)

    # --------------------------------
    # Add GitHub documents
    # --------------------------------
    def add_documents(
        self,
        documents,
        repository=None
    ):

        if not documents:
            return 0

        new_chunks = self.splitter.split(documents)

        if not new_chunks:
            return 0

        # Load existing chunks
        existing_chunks = []

        if self.documents_path.exists():

            with open(
                self.documents_path,
                "rb"
            ) as f:

                existing_chunks = pickle.load(f)

        # Remove old version of same repository
        if repository:

            existing_chunks = [
                doc
                for doc in existing_chunks
                if doc.metadata.get("repository") != repository
            ]

        # Add new chunks
        all_chunks = existing_chunks + new_chunks

        # Rebuild BM25
        self._save_index(all_chunks)

        print(
            f"BM25 updated: {len(new_chunks)} new chunks."
        )

        print(
            f"Total BM25 chunks: {len(all_chunks)}"
        )

        return len(new_chunks)

    # --------------------------------
    # Save BM25 index
    # --------------------------------
    def _save_index(self, chunks):

        corpus = [
            chunk.page_content.lower().split()
            for chunk in chunks
        ]

        if not corpus:
            return

        bm25 = BM25Okapi(corpus)

        with open(
            self.bm25_path,
            "wb"
        ) as f:

            pickle.dump(
                bm25,
                f
            )

        with open(
            self.documents_path,
            "wb"
        ) as f:

            pickle.dump(
                chunks,
                f
            )

        print(
            f"Indexed {len(chunks)} chunks."
        )

    # --------------------------------
    # Rebuild
    # --------------------------------
    def rebuild_bm25(self):

        return self.build()


if __name__ == "__main__":

    indexer = BM25Indexer()

    indexer.rebuild_bm25()