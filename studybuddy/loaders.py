from pathlib import Path
from bs4 import SoupStrainer
from dotenv import load_dotenv

# Load environment variables before importing document loaders
load_dotenv()

from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)

from langchain_core.documents import Document


# --------------------------------------------------
# 1. Load PDF documents
# --------------------------------------------------

def load_pdf(file_path: str) -> list[Document]:
    """Load a PDF as individual page documents."""

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    return documents


# --------------------------------------------------
# 2. Load webpage content
# --------------------------------------------------

def load_web(url: str) -> list[Document]:
    """Load the main article content from a webpage."""

    loader = WebBaseLoader(
        web_paths=(url,),
        requests_kwargs={"timeout": 30},
        raise_for_status=True,
        bs_kwargs={
            "parse_only": SoupStrainer("article")
        },
        bs_get_text_kwargs={
            "separator": "\n",
            "strip": True
        }
    )

    documents = loader.load()

    for doc in documents:

        if not doc.page_content.strip():
            raise ValueError(
                "No article content found. "
                "Check the webpage structure."
            )

        doc.metadata["source"] = url

    return documents


# --------------------------------------------------
# 3. Load text files
# --------------------------------------------------

def load_text(file_path: str) -> list[Document]:
    """Load a UTF-8 text file."""

    loader = TextLoader(
        file_path,
        encoding="utf-8"
    )

    documents = loader.load()

    return documents


# --------------------------------------------------
# 4. Load all PDF and text files from a folder
# --------------------------------------------------

def load_all(folder: str) -> list[Document]:
    """Load every PDF and TXT file from a folder."""

    folder_path = Path(folder)

    if not folder_path.is_dir():
        raise NotADirectoryError(
            f"Folder not found: {folder}"
        )

    all_documents = []

    for file in sorted(folder_path.iterdir()):

        if not file.is_file():
            continue

        if file.suffix.lower() == ".pdf":

            documents = load_pdf(str(file))

            all_documents.extend(documents)

        elif file.suffix.lower() == ".txt":

            documents = load_text(str(file))

            all_documents.extend(documents)

    return all_documents