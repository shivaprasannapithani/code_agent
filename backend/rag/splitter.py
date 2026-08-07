from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentSplitter:

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
        )

    def split(self, documents):
        if not documents:
            print("No documents found to split.")
            return []

        chunks = self.splitter.split_documents(documents)

        print(f"Created {len(chunks)} chunks")

        return chunks