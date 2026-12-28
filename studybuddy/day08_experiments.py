import time

from studybuddy.chains import summarise_chain

from studybuddy.loaders import (
    load_pdf,
    load_web,
    load_text,
    load_all
)


PDF_PATH = "data/ml_introduction.pdf"

TEXT_PATH = "data/ml_notes.txt"

WEB_URL = (
    "https://developers.google.com/"
    "machine-learning/intro-to-ml/what-is-ml"
)


def display_documents(source_name, documents):

    print("\n" + "=" * 60)
    print(source_name)
    print("=" * 60)

    print(f"Total Documents: {len(documents)}")

    if not documents:
        print("No documents found.")
        return

    first_document = documents[0]

    print("\nDocument Type:")
    print(type(first_document).__name__)

    print("\nMetadata of First Document:")

    for key, value in first_document.metadata.items():
        print(f"{key}: {value}")

    print("\nContent Preview:")

    preview = " ".join(
        first_document.page_content.split()
    )

    print(preview[:400])

    print("\nTotal Characters:")

    total_characters = sum(
        len(doc.page_content)
        for doc in documents
    )

    print(total_characters)


if __name__ == "__main__":

    # Experiment 1 - PDF Loader

    pdf_documents = load_pdf(PDF_PATH)

    display_documents(
        "EXPERIMENT 1 - PDF LOADER",
        pdf_documents
    )

    # Experiment 2 - Webpage Loader

    web_documents = load_web(WEB_URL)

    display_documents(
        "EXPERIMENT 2 - WEBPAGE LOADER",
        web_documents
    )

    # Experiment 3 - Text Loader

    text_documents = load_text(TEXT_PATH)

    display_documents(
        "EXPERIMENT 3 - TEXT LOADER",
        text_documents
    )

    # Experiment 4 - Load All Local Documents

    all_documents = load_all("data")

    print("\n" + "=" * 60)
    print("EXPERIMENT 4 - LOAD ALL DOCUMENTS")
    print("=" * 60)

    print(f"Total Documents: {len(all_documents)}")

    print("\nDocument loading completed successfully.")

        # --------------------------------------------------
    # Experiment 5 - Stuff Summarisation
    # --------------------------------------------------

    print("\n" + "=" * 60)
    print("EXPERIMENT 5 - STUFF SUMMARISATION")
    print("=" * 60)

    # Extract complete webpage content
    web_text = "\n\n".join(
        doc.page_content for doc in web_documents
    )

    if not web_text.strip():
        raise ValueError("No webpage content available.")

    print("\nSource: Google - What is Machine Learning?")
    print("Method: Stuff Summarisation")
    print("LLM Requests: 1")

    print("\nGenerating summary...")

    # Start execution timer
    start_time = time.perf_counter()

    # Generate summary using a single LLM request
    stuff_summary = summarise_chain.invoke({
        "text": web_text
    })

    # Stop execution timer
    end_time = time.perf_counter()

    # Calculate execution time
    stuff_time = end_time - start_time

    # Calculate character counts
    original_length = len(web_text)
    summary_length = len(stuff_summary)

    # Calculate content reduction percentage
    reduction = (
        (original_length - summary_length)
        / original_length
    ) * 100

    # Display generated summary
    print("\nGENERATED SUMMARY")
    print("-" * 60)

    print(stuff_summary)

    # Display performance metrics
    print("\n" + "-" * 60)
    print("PERFORMANCE METRICS")
    print("-" * 60)

    print(f"Original Characters : {original_length}")
    print(f"Summary Characters  : {summary_length}")
    print(f"Content Reduction   : {reduction:.2f}%")
    print(f"Execution Time      : {stuff_time:.2f} seconds")

    print("\nStuff summarisation completed successfully.")