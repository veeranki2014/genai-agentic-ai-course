# 3. RAG and vector databases

## What RAG is

**Retrieval-Augmented Generation (RAG)** finds useful information in your own documents and gives it to the LLM along with the question. The LLM then answers from that information.

Think of an open-book exam: the student looks up the right page first, then writes the answer. Use RAG when answers need private, specialised or often-changing information.

```mermaid
flowchart TB
  subgraph ING["Ingestion: run again when documents change"]
    direction LR
    A["Documents"] --> B["Read and clean"] --> C["Split into chunks"] --> D["Embed chunks"]
  end
  D --> V[("Vector DB: vectors + metadata")]
  subgraph QRY["Query: run for every question"]
    direction LR
    Q["User question"] --> E["Embed question"] --> S["Search top matches"] --> P["Build prompt: question + chunks"] --> L["LLM"] --> R["Grounded answer"]
  end
  V --> S
```

## Words to know

| Term | Simple meaning |
| --- | --- |
| Chunk | A small, meaningful piece of a document |
| Embedding | A list of numbers that represents the meaning of text |
| Vector database | A system that stores embeddings and searches them quickly |
| Similarity search | Finding the vectors closest to the question's vector |
| Metadata | Details about a chunk, such as source, page, category or date |
| Retriever | The part that finds the right chunks |
| Top-k | How many chunks to bring back, for example 4 |
| Grounding | Making the answer rely on the retrieved text |

Vector search looks for meaning, not only matching words. A search for "leave policy" can find a page titled "holiday rules".

## How to improve a RAG application

| Problem | What to try |
| --- | --- |
| The right text is not found | Change chunk size and overlap, or raise top-k |
| Too much unrelated text comes back | Filter by metadata, lower top-k, or re-rank results (Extra) |
| The answer is not in the documents | Tell the model to say "I don't know" |
| Users cannot check the answer | Show the source and page number |
| Answers are out of date | Run ingestion again when documents change |

Test retrieval and the final answer separately. If the right chunk was never found, a better prompt will not fix the answer.

## Try the code

Run [`02_mini_rag.py`](../examples/02_mini_rag.py). It needs no API key.

---

[← LLMs and prompting](02-llms-and-prompting.md) | [Home](../README.md) | [Agents and frameworks →](04-agents-and-frameworks.md)
