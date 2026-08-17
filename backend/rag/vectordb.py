from langchain_chroma import Chroma

from rag.loader import DocumentLoader
from rag.splitter import DocumentSplitter
from rag.embeddings import EmbeddingModel


class VectorDatabase:

    def __init__(self):

        self.embedding_model = EmbeddingModel().get_model()

        self.vector_db = Chroma(
            persist_directory="chroma_db",
            embedding_function=self.embedding_model,
        )

    # --------------------------------
    # Build initial vector database
    # --------------------------------
    def build(self):

        loader = DocumentLoader()

        documents = loader.load_documents()

        if not documents:
            print("No documents found in docs folder.")
            return 0

        splitter = DocumentSplitter()

        chunks = splitter.split(documents)

        if not chunks:
            print("No chunks were created.")
            return 0

        self.vector_db.add_documents(chunks)

        print(
            f"Successfully stored {len(chunks)} chunks."
        )

        return len(chunks)

    # --------------------------------
    # Add new documents
    # --------------------------------
    def add_documents(self, documents):

        if not documents:
            print("No documents to add.")
            return 0

        splitter = DocumentSplitter()

        chunks = splitter.split(documents)

        if not chunks:
            print("No chunks were created.")
            return 0

        # Metadata from DocumentLoader
        # is preserved here.
        self.vector_db.add_documents(chunks)

        print(
            f"Added {len(chunks)} new chunks."
        )

        return len(chunks)

    # --------------------------------
    # Get Vector Database
    # --------------------------------
    def get_vector_db(self):

        return self.vector_db


# --------------------------------
# Run directly
# --------------------------------

if __name__ == "__main__":

    db = VectorDatabase()

    db.build()