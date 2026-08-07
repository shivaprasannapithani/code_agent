from pathlib import Path
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredMarkdownLoader,
)


class DocumentLoader:

    def __init__(self):
        self.docs_path = Path(__file__).resolve().parent.parent / "docs"

    def load_documents(self):
        documents = []

        if not self.docs_path.exists():
            print(f"Docs folder not found: {self.docs_path}")
            return documents

        for file in self.docs_path.rglob("*"):
            try:
                suffix = file.suffix.lower()

                if suffix == ".pdf":
                    loader = PyPDFLoader(str(file))

                elif suffix in [
                    ".txt",
                    ".py",
                    ".java",
                    ".js",
                    ".ts",
                    ".cpp",
                    ".c",
                    ".cs",
                    ".go",
                    ".rs",
                ]:
                    loader = TextLoader(str(file), encoding="utf-8")

                elif suffix == ".md":
                    loader = UnstructuredMarkdownLoader(str(file))

                else:
                    continue

                documents.extend(loader.load())

            except Exception as e:
                print(f"Failed to load {file}: {e}")

        print(f"Loaded {len(documents)} documents")
        return documents

    def load_single_document(self, file_path: str):
        file = Path(file_path)

        if not file.exists():
            return []

        suffix = file.suffix.lower()

        if suffix == ".pdf":
            loader = PyPDFLoader(str(file))

        elif suffix in [
            ".txt",
            ".py",
            ".java",
            ".js",
            ".ts",
            ".cpp",
            ".c",
            ".cs",
            ".go",
            ".rs",
        ]:
            loader = TextLoader(str(file), encoding="utf-8")

        elif suffix == ".md":
            loader = UnstructuredMarkdownLoader(str(file))

        else:
            return []

        return loader.load()