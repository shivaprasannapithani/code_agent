from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredMarkdownLoader,
)


class DocumentLoader:

    SUPPORTED_EXTENSIONS = [
        ".pdf",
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
        ".md",
    ]

    def __init__(self):

        self.docs_path = (
            Path(__file__).resolve().parent.parent / "docs"
        )

    # --------------------------------
    # Create loader
    # --------------------------------
    def _get_loader(self, file: Path):

        suffix = file.suffix.lower()

        if suffix == ".pdf":
            return PyPDFLoader(str(file))

        elif suffix == ".md":
            return UnstructuredMarkdownLoader(str(file))

        elif suffix in self.SUPPORTED_EXTENSIONS:
            return TextLoader(
                str(file),
                encoding="utf-8"
            )

        return None

    # --------------------------------
    # Load normal documents
    # --------------------------------
    def load_documents(self):

        documents = []

        if not self.docs_path.exists():

            print(
                f"Docs folder not found: {self.docs_path}"
            )

            return documents

        for file in self.docs_path.rglob("*"):

            if not file.is_file():
                continue

            try:

                loader = self._get_loader(file)

                if loader is None:
                    continue

                docs = loader.load()

                # Add document metadata
                for doc in docs:

                    doc.metadata["source_type"] = "document"

                    doc.metadata["source"] = str(file)

                documents.extend(docs)

            except Exception as e:

                print(
                    f"Failed to load {file}: {e}"
                )

        print(
            f"Loaded {len(documents)} documents"
        )

        return documents

    # --------------------------------
    # Load single document
    # --------------------------------
    def load_single_document(
        self,
        file_path: str
    ):

        file = Path(file_path)

        if not file.exists():
            return []

        try:

            loader = self._get_loader(file)

            if loader is None:
                return []

            documents = loader.load()

            for doc in documents:

                doc.metadata["source_type"] = "document"

                doc.metadata["source"] = str(file)

            return documents

        except Exception as e:

            print(
                f"Failed to load {file}: {e}"
            )

            return []

    # --------------------------------
    # Load GitHub repository directory
    # --------------------------------
    def load_directory(
        self,
        directory_path: str
    ):

        directory = Path(directory_path)

        documents = []

        if not directory.exists():

            print(
                f"Directory not found: {directory}"
            )

            return documents

        if not directory.is_dir():

            print(
                f"Not a directory: {directory}"
            )

            return documents

        # Folders we don't want to index
        ignored_directories = {
            ".git",
            "node_modules",
            "__pycache__",
            ".venv",
            "venv",
            "env",
            "dist",
            "build",
            ".idea",
            ".vscode",
        }

        for file in directory.rglob("*"):

            if not file.is_file():
                continue

            # Ignore unwanted directories
            if any(
                part in ignored_directories
                for part in file.parts
            ):
                continue

            try:

                loader = self._get_loader(file)

                if loader is None:
                    continue

                docs = loader.load()

                for doc in docs:

                    # GitHub metadata
                    doc.metadata["source_type"] = "github"

                    # Actual file path
                    doc.metadata["source"] = str(file)

                    # Relative path inside repository
                    doc.metadata["file_path"] = str(
                        file.relative_to(directory)
                    )

                    doc.metadata["language"] = (
                        file.suffix.lower().replace(".", "")
                    )

                documents.extend(docs)

            except Exception as e:

                print(
                    f"Failed to load {file}: {e}"
                )

        print(
            f"Loaded {len(documents)} repository documents"
        )

        return documents