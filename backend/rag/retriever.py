from pathlib import Path
import pickle

from langchain_chroma import Chroma

from rag.embeddings import EmbeddingModel


class HybridRetriever:

    def __init__(self):

        self.embedding_model = EmbeddingModel().get_model()

        # Load ChromaDB
        self.vector_db = Chroma(
            persist_directory="chroma_db",
            embedding_function=self.embedding_model,
        )

        base_dir = Path(__file__).resolve().parent

        # Load BM25
        with open(base_dir / "bm25.pkl", "rb") as f:
            self.bm25 = pickle.load(f)

        # Load chunk documents
        with open(base_dir / "documents.pkl", "rb") as f:
            self.documents = pickle.load(f)

    def vector_search(self, query, k=5):

        return self.vector_db.similarity_search(query, k=k)

    def bm25_search(self, query, k=5):

        tokens = query.lower().split()

        results = self.bm25.get_top_n(
            tokens,
            self.documents,
            n=k
        )

        return results

    def hybrid_search(self, query, k=5):

        vector_results = self.vector_search(query, k)

        bm25_results = self.bm25_search(query, k)

        merged = {}

        for doc in vector_results + bm25_results:
            merged[doc.page_content] = doc

        return list(merged.values())[:k]


if __name__ == "__main__":

    retriever = HybridRetriever()

    query = input("Query : ")

    results = retriever.hybrid_search(query)

    print()

    for i, doc in enumerate(results, 1):

        print("=" * 80)
        print(f"Result {i}")
        print("=" * 80)

        print(doc.page_content[:700])

        print()