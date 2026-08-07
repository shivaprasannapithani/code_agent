from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from pathlib import Path
import shutil
import subprocess

from langchain_community.document_loaders import TextLoader

from rag.vectordb import VectorDatabase
from rag.bm25_index import rebuild_bm25

router = APIRouter()


class GitHubRequest(BaseModel):
    repo_url: str


REPOS_DIR = Path("repos")
REPOS_DIR.mkdir(exist_ok=True)

SUPPORTED_FILES = {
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
    ".txt",
}


@router.post("/github")
def clone_repository(request: GitHubRequest):

    repo_name = request.repo_url.rstrip("/").split("/")[-1]
    repo_path = REPOS_DIR / repo_name

    # Remove existing repository
    if repo_path.exists():
        shutil.rmtree(repo_path)

    # Clone repository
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

    # Load repository files
    documents = []

    for file in repo_path.rglob("*"):

        if file.is_file() and file.suffix.lower() in SUPPORTED_FILES:

            try:
                loader = TextLoader(
                    str(file),
                    encoding="utf-8"
                )

                documents.extend(loader.load())

            except Exception as e:
                print(f"Skipping {file}: {e}")

    # Index repository
    vector_db = VectorDatabase()
    chunks_added = vector_db.add_documents(documents)

    # Update BM25
    rebuild_bm25()

    return {
        "message": "Repository cloned and indexed successfully.",
        "repository": repo_name,
        "documents": len(documents),
        "chunks_added": chunks_added
    }