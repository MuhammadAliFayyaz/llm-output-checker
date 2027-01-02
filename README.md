# LLM Output Checker

> Beginner AI engineering practice · Python · AI-assisted learning project

A small offline utility that checks if a pasted JSON response has the format expected by an application. It does not call an LLM, create responses, or validate factual claims.

## Why this matters

An AI model may return malformed JSON or omit important fields. A backend must validate the response before using it.

```text
Pasted response -> Parse JSON -> Check field types -> Report valid / invalid
```

## What this project teaches

- Functions, dictionaries, lists, strings, loops, conditions and return values.
- Parsing JSON with Python's standard library.
- Handling a parsing error with try/except.
- Checking types and validating a response contract.
- Testing code before publishing it.

## Run locally

Use Python 3. From VS Code's terminal:

```bash
git clone https://github.com/MuhammadAliFayyaz/llm-output-checker.git
cd llm-output-checker
python checker.py
```

On Windows use `py checker.py` if needed. No API key or dependencies are required.

## Example input/output

These are illustrative test inputs, not outputs from a real LLM.

Valid format:

```text
Paste a one-line JSON response: {"answer":"Example answer","sources":[]}
Valid: response has the expected format.
```

Invalid format:

```text
Paste a one-line JSON response: {"answer":"Example answer","sources":"file.pdf"}
Invalid: sources must be a list.
```

## Test

```bash
python -m unittest discover -s tests -v
```

Eight tests cover valid content, malformed JSON, wrong container, missing or blank answer, and invalid sources.

## Limitations

This is format validation only. It does not verify factual accuracy, whether a source is real, whether an answer is supported by that source, or whether the data is safe. It accepts additional fields and permits an empty list of sources. Do not paste private information.

## Future improvements

- Add richer validation with Pydantic.
- Connect an LLM API and validate its structured output.
- Add citation verification and a FastAPI endpoint.

## Practice

Paste a response with a missing answer and predict the result. Then try adding a field such as `needs_follow_up` and checking that it is a Boolean. Explain each check before changing it.

**Learning note:** Code and tests are AI-assisted study examples, not professional work experience.

## Day 02 — Prompt Request Builder

Build the request before checking the response. Run `python prompt_builder.py`
to create a JSON-format prompt locally, without an LLM or API key.
See the [Day 02 beginner guide](docs/day-02-prompt-request-builder.md) for
examples, limitations, testing, and practice. The full test suite now includes
both Day 01 and Day 02 tests.
