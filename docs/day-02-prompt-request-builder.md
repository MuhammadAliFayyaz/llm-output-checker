# Day 02 — Prompt Request Builder

Beginner AI engineering practice · Python standard library · Offline

## Goal

Turn a question into a clear prompt asking a language model for JSON. Day 01 checked the response; Day 02 prepares the request.

```text
Question -> Prompt Builder -> [LLM would go here] -> Output Checker
```

The LLM step is intentionally absent. The program does not generate answers, send requests, or require an API key.

## What I can learn

- A function takes an input and returns a result.
- `.strip()` removes leading and trailing whitespace.
- `if not question` detects an empty string.
- `raise ValueError` reports invalid input.
- An f-string inserts a variable into text.
- Adjacent string literals inside parentheses form one string.
- `\n` starts a new line.
- A JSON contract defines the expected output structure, not factual truth.

## Files

```text
llm-output-checker/
  checker.py
  prompt_builder.py
  tests/
    test_checker.py
    test_prompt_builder.py
  docs/day-02-prompt-request-builder.md
  README.md
  requirements.txt
  .gitignore
```

## Install and run

Python 3 and Git are enough. No packages to install.

```powershell
git clone https://github.com/MuhammadAliFayyaz/llm-output-checker.git
cd llm-output-checker
py prompt_builder.py
```

If you already cloned the repository, run `git pull` from it instead.

Example input and output:

```text
Enter your question: What is Python?
Question: What is Python?
Return only a JSON object with two fields:
- "answer": nonempty text.
- "sources": a list of nonempty source names.
Use an empty sources list if no sources are available.
```

A blank question produces `Error: Question cannot be empty.`

Test the response checker separately using a hand-written example:

```text
py checker.py
Paste a one-line JSON response: {"answer":"Python is a programming language.","sources":[]}
Valid: response has the expected format.
```

## Test

```powershell
py -m unittest discover -s tests -v
```

Tests exercise trimming, blank input, requested fields and example response validation, alongside Day 01 tests.

## Limitations and next improvements

- This builds text, not an actual API request. It has no model, network connection or AI inference.
- A prompt cannot guarantee valid JSON, accurate facts or trustworthy sources.
- Never include passwords, secrets or private data. A future API must treat user input as untrusted; this example does not prevent prompt injection.
- Future: use an actual API only when ready, enforce a structured schema and validate model output.

## Practice

Change the hand-written response's sources from `[]` to `"notes"`. Predict the checker result before running. Explain why an array and a string are different.

This is an AI-assisted learning exercise, not evidence of production engineering experience.
