import json


def check_response(text):
    """Check the structure of a simple JSON response."""
    try:
        response = json.loads(text)
    except json.JSONDecodeError:
        return "Invalid: input is not valid JSON."

    if not isinstance(response, dict):
        return "Invalid: response must be a JSON object."

    answer = response.get("answer")
    if not isinstance(answer, str) or not answer.strip():
        return "Invalid: answer must be nonempty text."

    sources = response.get("sources")
    if not isinstance(sources, list):
        return "Invalid: sources must be a list."

    for source in sources:
        if not isinstance(source, str) or not source.strip():
            return "Invalid: each source must be nonempty text."

    return "Valid: response has the expected format."


if __name__ == "__main__":
    text = input("Paste a one-line JSON response: ")
    print(check_response(text))
