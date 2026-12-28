from studybuddy.loaders import load_pdf
from studybuddy.llm import get_llm
from studybuddy.chains import summarise_prompt


# Load PDF
documents = load_pdf("data/ml_introduction.pdf")

# Select Page 6
page = documents[5]

print("=" * 60)
print("PAGE 6 - DIAGNOSTIC TEST")
print("=" * 60)

print(f"Total Characters: {len(page.page_content)}")

print("\nContent Preview:")
print(page.page_content[:500])


# Initialize existing LLM
llm = get_llm(
    temperature=0,
    max_tokens=4096
)


# Create prompt
prompt = summarise_prompt.invoke({
    "text": page.page_content
})


# Generate raw response
response = llm.invoke(prompt)


# Display generated content
print("\n" + "=" * 60)
print("GENERATED RESPONSE")
print("=" * 60)

print(response.content)


# Inspect response metadata
print("\n" + "=" * 60)
print("RESPONSE METADATA")
print("=" * 60)

print(
    "Finish Reason:",
    response.response_metadata.get("finish_reason")
)

print(
    "Token Usage:",
    response.response_metadata.get("token_usage")
)

print(
    "Usage Metadata:",
    response.usage_metadata
)