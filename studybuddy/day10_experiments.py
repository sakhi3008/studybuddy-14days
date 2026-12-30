import numpy as np

from itertools import combinations

from time import perf_counter

from studybuddy.kb import (
    build_index,
    get_retriever,
    COLLECTION_NAME,
    PERSIST_DIRECTORY
)


def experiment_vector_store():

    print("=" * 65)
    print("EXPERIMENT 1 - PERSISTENT VECTOR DATABASE")
    print("=" * 65)

    start_time = perf_counter()

    # Create or reuse the vector store
    store = build_index()

    elapsed_time = perf_counter() - start_time

    # Retrieve stored record IDs
    records = store.get(include=[])

    total_records = len(records["ids"])

    print("\n" + "=" * 65)
    print("VECTOR DATABASE DETAILS")
    print("=" * 65)

    print(f"Collection Name: {COLLECTION_NAME}")
    print(f"Storage Directory: {PERSIST_DIRECTORY}")
    print(f"Total Stored Records: {total_records}")
    print(f"Index Setup Time: {elapsed_time:.2f} seconds")

    if total_records == 0:
        raise ValueError("Vector database is empty.")

    # Inspect one stored record
    sample = store.get(
        limit=1,
        include=[
            "documents",
            "metadatas",
            "embeddings"
        ]
    )

    metadata = sample["metadatas"][0]
    document = sample["documents"][0]
    vector = sample["embeddings"][0]

    print("\n" + "=" * 65)
    print("SAMPLE STORED RECORD")
    print("=" * 65)

    print(f"Record ID: {sample['ids'][0]}")
    print(f"Source: {metadata.get('source')}")

    if "page" in metadata:
        print(f"Page: {metadata['page'] + 1}")

    print(f"Start Index: {metadata.get('start_index')}")
    print(f"Embedding Dimensions: {len(vector)}")

    print("\nDocument Preview:")
    print("-" * 65)

    print(document[:250])

    print("\n" + "=" * 65)
    print("Vector database verification completed successfully.")
    print("=" * 65)


# Questions for retrieval evaluation

QUESTIONS = {
    "Q1": "How does a computer learn from labelled examples?",

    "Q2": "Why does a model perform well on training data but poorly on unseen data?",

    "Q3": "How can we discover hidden groups in unlabelled data?",

    "Q4": "How did Edmund Halley use historical population data to make predictions?",

    "Q5": "How does a perceptron learn from its mistakes?"
}


def experiment_semantic_search():

    print("=" * 70)
    print("EXPERIMENT 3 - SEMANTIC SEARCH")
    print("=" * 70)

    # Open the existing vector database
    store = build_index()

    # Create a similarity-based retriever
    retriever = get_retriever(
        k=3,
        search_type="similarity",
        store=store
    )

    print("\nSearch Type: Similarity")
    print("Top K: 3")
    print(f"Total Questions: {len(QUESTIONS)}")

    search_times = []

    for question_id, question in QUESTIONS.items():

        print("\n" + "=" * 70)
        print(f"{question_id}: {question}")
        print("=" * 70)

        # Measure retrieval time
        start_time = perf_counter()

        results = retriever.invoke(question)

        elapsed_time = perf_counter() - start_time

        search_times.append(elapsed_time)

        print(f"Retrieved Chunks: {len(results)}")
        print(f"Search Time: {elapsed_time:.4f} seconds")

        # Display all retrieved passages
        for rank, doc in enumerate(results, start=1):

            metadata = doc.metadata

            print("\n" + "-" * 70)
            print(f"RESULT {rank}")
            print("-" * 70)

            print(f"Source: {metadata.get('source')}")

            if "page" in metadata:
                print(f"Page: {metadata['page'] + 1}")
            else:
                print("Page: N/A (Text File)")

            print(
                f"Start Index: "
                f"{metadata.get('start_index')}"
            )

            print(
                f"Characters: {len(doc.page_content)}"
            )

            print("\nRetrieved Passage:")
            print(doc.page_content)

    print("\n" + "=" * 70)
    print("RETRIEVAL PERFORMANCE SUMMARY")
    print("=" * 70)

    for question_id, duration in zip(
        QUESTIONS.keys(), search_times
    ):

        print(f"{question_id}: {duration:.4f} seconds")

    average_time = sum(search_times) / len(search_times)

    print(f"\nTotal Questions: {len(QUESTIONS)}")
    print(f"Average Search Time: {average_time:.4f} seconds")

    print("\nSemantic search completed successfully.")


def experiment_k_comparison():

    print("=" * 70)
    print("EXPERIMENT 4 - TOP K COMPARISON")
    print("=" * 70)

    # Reuse the existing database
    store = build_index()

    k_values = [2, 6]

    summary = []

    for k in k_values:

        print("\n" + "=" * 70)
        print(f"SIMILARITY SEARCH WITH K = {k}")
        print("=" * 70)

        retriever = get_retriever(
            k=k,
            search_type="similarity",
            store=store
        )

        total_chunks = 0
        total_characters = 0
        search_times = []

        for question_id, question in QUESTIONS.items():

            print("\n" + "-" * 70)
            print(f"{question_id}: {question}")
            print("-" * 70)

            start_time = perf_counter()

            results = retriever.invoke(question)

            elapsed_time = perf_counter() - start_time

            search_times.append(elapsed_time)

            total_chunks += len(results)

            print(f"Retrieved Chunks: {len(results)}")
            print(f"Search Time: {elapsed_time:.4f} seconds")

            for rank, doc in enumerate(results, start=1):

                metadata = doc.metadata
                content = doc.page_content

                total_characters += len(content)

                print(f"\nResult {rank}")

                print(f"Source: {metadata.get('source')}")

                if "page" in metadata:
                    print(f"Page: {metadata['page'] + 1}")
                else:
                    print("Page: N/A (Text File)")

                print(
                    f"Start Index: "
                    f"{metadata.get('start_index')}"
                )

                print(f"Characters: {len(content)}")

                print("\nRetrieved Passage:")
                print(content)

        average_time = sum(search_times) / len(search_times)

        summary.append({
            "k": k,
            "chunks": total_chunks,
            "characters": total_characters,
            "average_time": average_time
        })

    print("\n" + "=" * 75)
    print("FINAL TOP K COMPARISON")
    print("=" * 75)

    print(
        f"{'K':<8}"
        f"{'Questions':<15}"
        f"{'Chunks':<12}"
        f"{'Characters':<18}"
        f"{'Avg Time (s)':<15}"
    )

    print("-" * 75)

    for result in summary:

        print(
            f"{result['k']:<8}"
            f"{len(QUESTIONS):<15}"
            f"{result['chunks']:<12}"
            f"{result['characters']:<18}"
            f"{result['average_time']:<15.4f}"
        )

    print("\nTop K comparison completed successfully.")


def calculate_redundancy(results, embeddings):

    """
    Calculate average pairwise cosine similarity
    between retrieved passages.
    """

    if len(results) < 2:
        return 0.0

    texts = [doc.page_content for doc in results]

    vectors = np.array(
        embeddings.embed_documents(texts)
    )

    scores = []

    for i, j in combinations(range(len(vectors)), 2):

        similarity = np.dot(
            vectors[i], vectors[j]
        ) / (
            np.linalg.norm(vectors[i]) *
            np.linalg.norm(vectors[j])
        )

        scores.append(float(similarity))

    return float(np.mean(scores))


def experiment_similarity_vs_mmr():

    from studybuddy.kb import get_embeddings

    print("=" * 75)
    print("EXPERIMENT 5 - SIMILARITY SEARCH VS MMR")
    print("=" * 75)

    store = build_index()

    embeddings = get_embeddings()

    # Keep the number of retrieved chunks constant
    k = 4

    search_methods = ["similarity", "mmr"]

    summary = []

    for method in search_methods:

        print("\n" + "=" * 75)
        print(f"SEARCH METHOD: {method.upper()}")
        print("=" * 75)

        retriever = get_retriever(
            k=k,
            search_type=method,
            store=store
        )

        search_times = []
        redundancy_scores = []

        total_characters = 0
        total_chunks = 0

        for question_id, question in QUESTIONS.items():

            print("\n" + "-" * 75)
            print(f"{question_id}: {question}")
            print("-" * 75)

            start_time = perf_counter()

            results = retriever.invoke(question)

            elapsed_time = perf_counter() - start_time

            search_times.append(elapsed_time)

            total_chunks += len(results)

            redundancy = calculate_redundancy(
                results,
                embeddings
            )

            redundancy_scores.append(redundancy)

            print(f"Retrieved Chunks: {len(results)}")
            print(f"Search Time: {elapsed_time:.4f} seconds")
            print(f"Average Pairwise Similarity: {redundancy:.4f}")

            for rank, doc in enumerate(results, start=1):

                metadata = doc.metadata
                content = doc.page_content

                total_characters += len(content)

                print(f"\nResult {rank}")

                print(f"Source: {metadata.get('source')}")

                if "page" in metadata:
                    print(f"Page: {metadata['page'] + 1}")
                else:
                    print("Page: N/A (Text File)")

                print(
                    f"Start Index: "
                    f"{metadata.get('start_index')}"
                )

                print(f"Characters: {len(content)}")

                print("\nRetrieved Passage:")
                print(content)

        summary.append({
            "method": method,
            "chunks": total_chunks,
            "characters": total_characters,
            "average_time": np.mean(search_times),
            "redundancy": np.mean(redundancy_scores)
        })

    print("\n" + "=" * 80)
    print("FINAL SIMILARITY VS MMR COMPARISON")
    print("=" * 80)

    print(
        f"{'Method':<16}"
        f"{'K':<6}"
        f"{'Chunks':<10}"
        f"{'Characters':<15}"
        f"{'Avg Time':<14}"
        f"{'Redundancy':<12}"
    )

    print("-" * 80)

    for result in summary:

        print(
            f"{result['method']:<16}"
            f"{k:<6}"
            f"{result['chunks']:<10}"
            f"{result['characters']:<15}"
            f"{result['average_time']:<14.4f}"
            f"{result['redundancy']:<12.4f}"
        )

    print("\nSimilarity vs MMR experiment completed successfully.")


if __name__ == "__main__":
    experiment_similarity_vs_mmr()