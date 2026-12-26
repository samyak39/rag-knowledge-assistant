# Ask your Markdown notes

Rank Markdown passages with sparse TF-IDF vectors and generate answers with numbered sources using local Ollama.

```mermaid
flowchart LR
  A["Markdown files"] --> B["TF-IDF cosine search"] --> C["Cited passages"]
```

## Run the example

Use Python 3.11 or 3.12 from the repository root.

```bash
python3 ask.py "When does a patch pass regression tests?"
```

The sample ranks `patches.md#1.1` first. The numbers identify the paragraph and chunk. With no matching terms, retrieval abstains.

## Add your own notes

Run `python3 ask.py "How do I inspect a trajectory?" --folder notes --model llama3.2` with Ollama running and that model already installed. Omit the model to print ranked evidence only. The optional generator receives the question and top three matching passages on localhost.

Only regular Markdown files directly inside the folder are indexed. Each paragraph is split into chunks of up to 900 characters. The index is rebuilt in memory per query. This is lexical search, so synonyms can be missed. The generator checks citation ranges only. Inspect the returned evidence to verify claims.

## Example output

```text
[1] patches.md#1.1 (0.68591)
A candidate patch resolves a task when the target tests begin passing and the previously passing regression tests remain green. A new regression invalidates the patch.
```

## Run tests

```bash
python3 -m unittest discover -v
```
