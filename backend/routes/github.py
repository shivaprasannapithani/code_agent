from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from pathlib import Path
import shutil
import subprocess

from rag.loader import DocumentLoader
from rag.vectordb import VectorDatabase
from rag.bm25_index import BM25Indexer


router = APIRouter()


REPOS_DIR = Path("repos")
REPOS_DIR.mkdir(exist_ok=True)


class GitHubRequest(BaseModel):
    repo_url: str


@router.post("/github")
def clone_repository(request: GitHubRequest):

    # --------------------------------
    # Get repository name
    # --------------------------------

    repo_name = (
        request.repo_url
        .rstrip("/")
        .split("/")[-1]
    )

    if repo_name.endswith(".git"):
        repo_name = repo_name[:-4]

    repo_path = REPOS_DIR / repo_name

    # --------------------------------
    # Remove existing repository
    # --------------------------------

    if repo_path.exists():
        shutil.rmtree(repo_path)

    # --------------------------------
    # Clone repository
    # --------------------------------

    try:

        subprocess.run(
            [
                "git",
                "clone",
                request.repo_url,
                str(repo_path)
            ],
            check=True,
            capture_output=True,
            text=True
        )

    except subprocess.CalledProcessError as e:

        raise HTTPException(
            status_code=400,
            detail=e.stderr
        )

    # --------------------------------
    # Load repository files
    # --------------------------------

    loader = DocumentLoader()

    documents = loader.load_directory(
        str(repo_path)
    )

    if not documents:

        return {
            "message": (
                "Repository cloned but "
                "no supported files found."
            ),
            "repository": repo_name,
            "files_indexed": 0,
            "chunks_added": 0
        }

    # --------------------------------
    # Add GitHub metadata
    # --------------------------------

    for document in documents:

        document.metadata["source_type"] = "github"

        document.metadata["repository"] = repo_name

        document.metadata["source"] = str(
            document.metadata.get(
                "source",
                ""
            )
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
        documents,
        repository=repo_name
    )

    # --------------------------------
    # Response
    # --------------------------------

    return {
        "message": (
            "Repository cloned and "
            "indexed successfully."
        ),
        "repository": repo_name,
        "files_indexed": len(documents),
        "chunks_added": chunks_added
    }