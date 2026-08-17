from fastapi import APIRouter, UploadFile, File
import shutil
from pathlib import Path

from rag.loader import DocumentLoader
from rag.vectordb import VectorDatabase
from rag.bm25_index import BM25Indexer


router = APIRouter()


DOCS_DIR = Path("docs")
DOCS_DIR.mkdir(exist_ok=True)


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    # --------------------------------
    # Save uploaded file
    # --------------------------------

    file_path = DOCS_DIR / file.filename

    with open(file_path, "wb") as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    # --------------------------------
    # Load uploaded document
    # --------------------------------

    loader = DocumentLoader()

    documents = loader.load_single_document(
        str(file_path)
    )

    if not documents:

        return {
            "message": (
                "Unsupported file type "
                "or empty document."
            ),
            "filename": file.filename,
            "chunks_added": 0
        }

    # --------------------------------
    # Add document metadata
    # --------------------------------

    for document in documents:

        document.metadata["source_type"] = "document"

        document.metadata["source"] = str(
            file_path
        )

    # --------------------------------
    # Add to ChromaDB
    # --------------------------------

    vector_db = VectorDatabase()

    chunks_added = vector_db.add_documents(
        documents
    )

    # --------------------------------
    # Update BM25
    # --------------------------------

    bm25_indexer = BM25Indexer()

    bm25_indexer.add_documents(
        documents
    )

    # --------------------------------
    # Response
    # --------------------------------

    return {
        "message": (
            "File uploaded and "
            "indexed successfully."
        ),
        "filename": file.filename,
        "chunks_added": chunks_added
    }