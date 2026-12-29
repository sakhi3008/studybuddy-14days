from functools import lru_cache

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


# Knowledge base configuration

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# Split documents into smaller chunks

def split_docs(
    docs: list[Document]
) -> list[Document]:

    """
    Split documents into smaller chunks while
    preserving their original metadata.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        add_start_index=True
    )

    chunks = splitter.split_documents(docs)

    return chunks


# Initialise the embedding model

@lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:

    """
    Load and reuse the local Hugging Face
    embedding model.
    """

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )


# Test the knowledge base module

if __name__ == "__main__":

    from studybuddy.loaders import load_all

    print("=" * 65)
    print("STUDYBUDDY - KNOWLEDGE BASE VERIFICATION")
    print("=" * 65)

    # Load documents
    documents = load_all("data")

    print(f"\nTotal Documents: {len(documents)}")

    # Split documents
    chunks = split_docs(documents)

    if not chunks:
        raise ValueError("No readable chunks found.")

    print(f"Chunk Size: {CHUNK_SIZE}")
    print(f"Chunk Overlap: {CHUNK_OVERLAP}")
    print(f"Total Chunks: {len(chunks)}")

    # Inspect metadata
    print("\nFIRST CHUNK DETAILS")
    print("-" * 65)

    first_chunk = chunks[0]

    print(
        f"Source: {first_chunk.metadata.get('source')}"
    )

    if "page" in first_chunk.metadata:
        print(f"Page: {first_chunk.metadata['page'] + 1}")

    print(
        f"Start Index: "
        f"{first_chunk.metadata.get('start_index')}"
    )

    print(
        f"Characters: {len(first_chunk.page_content)}"
    )

    # Initialise embeddings
    print("\nEMBEDDING GENERATION")
    print("-" * 65)

    embeddings = get_embeddings()

    print(f"Model: {EMBEDDING_MODEL}")

    # Extract text from all chunks
    texts = [
        chunk.page_content
        for chunk in chunks
    ]

    # Generate embeddings
    vectors = embeddings.embed_documents(texts)

    print(f"Total Embeddings: {len(vectors)}")
    print(f"Embedding Dimensions: {len(vectors[0])}")

    print(
        f"Embedding Matrix Shape: "
        f"({len(vectors)}, {len(vectors[0])})"
    )

    # Validate generated embeddings
    if len(vectors) != len(chunks):
        raise ValueError("Embedding count mismatch.")

    if not all(len(vector) == 384 for vector in vectors):
        raise ValueError("Unexpected embedding dimensions.")

    print("\nVERIFICATION RESULTS")
    print("-" * 65)

    print("Document loading: Successful")
    print("Document splitting: Successful")
    print("Embedding generation: Successful")
    print("Embedding count validation: Passed")
    print("Embedding dimension validation: Passed")

    print("\n" + "=" * 65)
    print("Knowledge base verification completed successfully.")
    print("=" * 65)