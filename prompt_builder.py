"""Build a prompt that requests the response format checked by checker.py."""


def build_prompt(question: str) -> str:
    """Return a clear request, or reject an empty question."""
    question = question.strip()
    if not question:
        raise ValueError("Question cannot be empty.")

    return (
        f"Question: {question}\n"
        "Return only a JSON object with two fields:\n"
        '- "answer": nonempty text.\n'
        '- "sources": a list of nonempty source names.\n'
        "Use an empty sources list if no sources are available."
    )


if __name__ == "__main__":
    user_question = input("Enter your question: ")
    try:
        print(build_prompt(user_question))
    except ValueError as error:
        print(f"Error: {error}")
