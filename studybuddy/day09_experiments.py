import numpy as np

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from studybuddy.loaders import load_all
from itertools import combinations
from sentence_transformers import SentenceTransformer


def experiment_text_splitting():

    print("=" * 60)
    print("EXPERIMENT 1 - TEXT SPLITTING")
    print("=" * 60)

    # Load documents from Day 08
    documents = load_all("data")

    print(f"Total Documents: {len(documents)}")

    # Calculate total characters
    total_characters = sum(
        len(doc.page_content) for doc in documents
    )

    print(f"Original Characters: {total_characters}")

    # Configure the text splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    # Split documents into chunks
    chunks = splitter.split_documents(documents)

    print(f"Total Chunks: {len(chunks)}")

    # Display the first two chunks
    for index, chunk in enumerate(chunks[:2], start=1):

        print("\n" + "=" * 60)
        print(f"CHUNK {index}")
        print("=" * 60)

        print(f"Characters: {len(chunk.page_content)}")
        print(f"Source: {chunk.metadata.get('source')}")

        if "page" in chunk.metadata:
            print(f"Page: {chunk.metadata['page'] + 1}")

        print("\nContent:")
        print("-" * 60)
        print(chunk.page_content)

    print("\n" + "=" * 60)
    print("Text splitting completed successfully.")


def experiment_chunk_sizes():

    print("=" * 70)
    print("EXPERIMENT 2 - CHUNK SIZE COMPARISON")
    print("=" * 70)

    documents = load_all("data")

    chunk_sizes = [300, 1000, 2000]
    overlap = 200

    results = []

    for size in chunk_sizes:

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=size,
            chunk_overlap=overlap
        )

        chunks = splitter.split_documents(documents)

        lengths = [
            len(chunk.page_content)
            for chunk in chunks
        ]

        average_length = sum(lengths) / len(lengths)

        results.append({
            "size": size,
            "overlap": overlap,
            "total": len(chunks),
            "minimum": min(lengths),
            "maximum": max(lengths),
            "average": average_length
        })

        print("\n" + "=" * 70)
        print(f"CHUNK SIZE: {size}")
        print("=" * 70)

        print(f"Chunk Overlap: {overlap}")
        print(f"Total Chunks: {len(chunks)}")
        print(f"Minimum Length: {min(lengths)}")
        print(f"Maximum Length: {max(lengths)}")
        print(f"Average Length: {average_length:.2f}")

        print("\nSENTENCE BOUNDARY INSPECTION")

        for index, chunk in enumerate(chunks[:3], start=1):

            content = chunk.page_content.strip()

            print("\n" + "-" * 50)
            print(f"Chunk {index}")
            print("-" * 50)

            print(f"Characters: {len(content)}")
            print(f"Source: {chunk.metadata.get('source')}")

            if "page" in chunk.metadata:
                print(f"Page: {chunk.metadata['page'] + 1}")

            print("\nBeginning:")
            print(content[:120])

            print("\nEnding:")
            print(content[-120:])

            if content.endswith((".", "?", "!")):
                print("\nEnds with sentence punctuation: Yes")
            else:
                print("\nEnds with sentence punctuation: No")

    print("\n" + "=" * 70)
    print("FINAL CHUNK SIZE COMPARISON")
    print("=" * 70)

    print(
        f"{'Size':<10}"
        f"{'Overlap':<10}"
        f"{'Chunks':<10}"
        f"{'Min':<10}"
        f"{'Max':<10}"
        f"{'Average':<10}"
    )

    print("-" * 70)

    for result in results:

        print(
            f"{result['size']:<10}"
            f"{result['overlap']:<10}"
            f"{result['total']:<10}"
            f"{result['minimum']:<10}"
            f"{result['maximum']:<10}"
            f"{result['average']:<10.2f}"
        )

    print("\nChunk size comparison completed successfully.")


def experiment_embeddings():

    print("=" * 60)
    print("EXPERIMENT 3 - GENERATING EMBEDDINGS")
    print("=" * 60)

    model_name = "sentence-transformers/all-MiniLM-L6-v2"

    print(f"\nEmbedding Model: {model_name}")
    print("Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    print("Embedding model loaded successfully!")

    text = (
        "Supervised learning uses labelled data "
        "to train machine learning models."
    )

    print("\nOriginal Text:")
    print(text)

    # Convert text into an embedding
    vector = embeddings.embed_query(text)

    print("\n" + "=" * 60)
    print("EMBEDDING DETAILS")
    print("=" * 60)

    print(f"Vector Type: {type(vector)}")
    print(f"Vector Dimensions: {len(vector)}")
    print(f"Vector Shape: {np.array(vector).shape}")

    print("\nFirst 10 embedding values:")

    for index, value in enumerate(vector[:10], start=1):
        print(f"Dimension {index}: {value:.6f}")

    print("\nVector Statistics:")

    print(f"Minimum Value: {np.min(vector):.6f}")
    print(f"Maximum Value: {np.max(vector):.6f}")
    print(f"Mean Value: {np.mean(vector):.6f}")
    print(f"Vector Norm: {np.linalg.norm(vector):.6f}")

    print("\n" + "=" * 60)
    print("Embedding generation completed successfully.")


def cosine_similarity(vector_a, vector_b):

    a = np.array(vector_a)
    b = np.array(vector_b)

    return float(
        np.dot(a, b) /
        (np.linalg.norm(a) * np.linalg.norm(b))
    )


def experiment_cosine_similarity():

    print("=" * 70)
    print("EXPERIMENT 4 - COSINE SIMILARITY")
    print("=" * 70)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    sentences = {
        "S1": "Supervised learning uses labelled data to train machine learning models.",

        "S2": "A model learns from input examples paired with correct answers.",

        "S3": "Overfitting occurs when a model performs well on training data but poorly on unseen data.",

        "S4": "A chef prepares delicious pasta using fresh tomatoes.",

        "S5": "The cricket team won the final match by six wickets.",

        "S6": "Regular exercise improves cardiovascular health."
    }

    print("\nINPUT SENTENCES")
    print("-" * 70)

    for key, sentence in sentences.items():
        print(f"{key}: {sentence}")

    # Generate embeddings for all six sentences
    vectors = embeddings.embed_documents(
        list(sentences.values())
    )

    vector_map = dict(zip(sentences.keys(), vectors))

    print("\nTotal Sentences:", len(sentences))
    print("Total Embeddings:", len(vectors))
    print("Embedding Dimensions:", len(vectors[0]))

    results = []

    # Generate every unique sentence pair
    for id_a, id_b in combinations(sentences.keys(), 2):

        score = cosine_similarity(
            vector_map[id_a],
            vector_map[id_b]
        )

        results.append((id_a, id_b, score))

    # Sort from highest to lowest similarity
    results.sort(key=lambda item: item[2], reverse=True)

    print("\n" + "=" * 70)
    print("COSINE SIMILARITY RESULTS")
    print("=" * 70)

    print(f"{'Rank':<10}{'Sentence Pair':<25}{'Similarity Score'}")
    print("-" * 70)

    for rank, (id_a, id_b, score) in enumerate(results, start=1):

        pair = f"{id_a} vs {id_b}"

        print(f"{rank:<10}{pair:<25}{score:.4f}")

    print("\n" + "=" * 70)
    print("RESULT SUMMARY")
    print("=" * 70)

    highest = results[0]
    lowest = results[-1]

    print(f"Total Comparisons: {len(results)}")

    print(
        f"Highest Similarity: "
        f"{highest[0]} vs {highest[1]} = {highest[2]:.4f}"
    )

    print(
        f"Lowest Similarity: "
        f"{lowest[0]} vs {lowest[1]} = {lowest[2]:.4f}"
    )

    print("\nCosine similarity experiment completed successfully.")


def experiment_token_limits():

    print("=" * 75)
    print("EXPERIMENT 5 - EMBEDDING INPUT LIMIT VERIFICATION")
    print("=" * 75)

    model_name = "sentence-transformers/all-MiniLM-L6-v2"

    # Load the embedding model
    model = SentenceTransformer(
        model_name,
        device="cpu"
    )

    tokenizer = model.tokenizer
    token_limit = model.max_seq_length

    print(f"\nModel: {model_name}")
    print(f"Maximum Input Tokens: {token_limit}")

    # Load Day 08 documents
    documents = load_all("data")

    print(f"Total Documents: {len(documents)}")

    chunk_sizes = [300, 1000, 2000]
    overlap = 200

    results = []

    for size in chunk_sizes:

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=size,
            chunk_overlap=overlap
        )

        chunks = splitter.split_documents(documents)

        token_counts = []

        for chunk in chunks:

            # Count tokens without truncating the input
            tokens = tokenizer.encode(
                chunk.page_content,
                add_special_tokens=True,
                truncation=False
            )

            token_counts.append(len(tokens))

        # Calculate statistics
        total_chunks = len(chunks)

        exceeded = sum(
            count > token_limit
            for count in token_counts
        )

        within_limit = total_chunks - exceeded

        percentage = (
            exceeded / total_chunks
        ) * 100

        maximum_tokens = max(token_counts)
        minimum_tokens = min(token_counts)
        average_tokens = np.mean(token_counts)

        results.append({
            "size": size,
            "total": total_chunks,
            "maximum": maximum_tokens,
            "average": average_tokens,
            "exceeded": exceeded,
            "percentage": percentage
        })

        print("\n" + "=" * 75)
        print(f"CHUNK SIZE: {size}")
        print("=" * 75)

        print(f"Total Chunks: {total_chunks}")
        print(f"Minimum Tokens: {minimum_tokens}")
        print(f"Maximum Tokens: {maximum_tokens}")
        print(f"Average Tokens: {average_tokens:.2f}")
        print(f"Chunks Within Limit: {within_limit}")
        print(f"Chunks Exceeding Limit: {exceeded}")
        print(f"Truncation Risk: {percentage:.2f}%")

        if exceeded == 0:
            print("Status: All chunks fit the model input limit.")
        else:
            print("Status: Some chunks may be truncated.")

    print("\n" + "=" * 75)
    print("FINAL TOKEN LIMIT COMPARISON")
    print("=" * 75)

    print(
        f"{'Size':<10}"
        f"{'Chunks':<10}"
        f"{'Max Tokens':<14}"
        f"{'Avg Tokens':<14}"
        f"{'Exceeded':<12}"
        f"{'Risk %':<10}"
    )

    print("-" * 75)

    for result in results:

        print(
            f"{result['size']:<10}"
            f"{result['total']:<10}"
            f"{result['maximum']:<14}"
            f"{result['average']:<14.2f}"
            f"{result['exceeded']:<12}"
            f"{result['percentage']:<10.2f}"
        )

    print("\nToken limit verification completed successfully.")


if __name__ == "__main__":
    experiment_token_limits()