from pathlib import Path
import pickle

from langchain_chroma import Chroma

from rag.embeddings import EmbeddingModel


class HybridRetriever:

    def __init__(self):

        self.embedding_model = EmbeddingModel().get_model()

        # ChromaDB
        self.vector_db = Chroma(
            persist_directory="chroma_db",
            embedding_function=self.embedding_model,
        )

        base_dir = Path(__file__).resolve().parent

        # BM25
        with open(base_dir / "bm25.pkl", "rb") as f:
            self.bm25 = pickle.load(f)

        # BM25 documents
        with open(base_dir / "documents.pkl", "rb") as f:
            self.documents = pickle.load(f)

    # --------------------------------
    # Vector Search
    # --------------------------------
    def vector_search(self, query, k=5, source_type=None):

        if source_type:

            results = self.vector_db.similarity_search(
                query,
                k=k,
                filter={
                    "source_type": source_type
                }
            )

        else:

            results = self.vector_db.similarity_search(
                query,
                k=k
            )

        return results

    # --------------------------------
    # BM25 Search
    # --------------------------------
    def bm25_search(self, query, k=5, source_type=None):

        tokens = query.lower().split()

        # Get more results initially so we can filter
        search_k = k * 3

        results = self.bm25.get_top_n(
            tokens,
            self.documents,
            n=search_k
        )

        if source_type:

            results = [
                doc
                for doc in results
                if doc.metadata.get("source_type") == source_type
            ]

        return results[:k]

    # --------------------------------
    # Hybrid Search
    # --------------------------------
    def hybrid_search(
        self,
        query,
        k=5,
        source_type=None
    ):

        vector_results = self.vector_search(
            query,
            k,
            source_type
        )

        bm25_results = self.bm25_search(
            query,
            k,
            source_type
        )

        merged = {}

        for doc in vector_results + bm25_results:

            # Use content + source as unique key
            key = (
                doc.metadata.get("source_type", "unknown"),
                doc.page_content
            )

            merged[key] = doc

        return list(merged.values())[:k]


# --------------------------------
# Test
# --------------------------------

if __name__ == "__main__":

    retriever = HybridRetriever()

    query = input("Query : ")

    results = retriever.hybrid_search(
        query,
        source_type="github"
    )

    print()

    for i, doc in enumerate(results, 1):

        print("=" * 80)
        print(f"Result {i}")
        print("=" * 80)

        print(
            "Source:",
            doc.metadata.get("source_type")
        )

        print(
            "File:",
            doc.metadata.get("source")
        )

        print()

        print(doc.page_content[:700])

        print()