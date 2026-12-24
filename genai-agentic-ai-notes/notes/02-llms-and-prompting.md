# 2. LLMs and prompting

## What an LLM is

A **Large Language Model (LLM)** is a neural network trained on very large amounts of text and code. It works by predicting the next token, again and again, until the answer is complete. Examples are OpenAI GPT, Google Gemini, Meta Llama and Anthropic Claude.

An LLM is not a database of fixed answers. It can write a wrong answer that sounds right. This is called a **hallucination**, and it is why real applications add trusted data and checks.

| Term | Simple meaning |
| --- | --- |
| Token | A small piece of text: a word, part of a word, or a symbol |
| Prompt | The instructions and information you send to the model |
| Inference | Using a trained model to produce an answer |
| Context window | The most tokens a model can handle in one request |
| Temperature | Controls variety: low gives steadier answers, high gives more varied ones |
| Hallucination (Extra) | An answer that sounds correct but is false or has no support |

Low temperature makes answers steadier. It does not make them true.

## Hosted LLM or local LLM

Use a hosted model to start fast. Use a local model when data must stay on your own machines, or when you want to control the setup.

| Point | Hosted (paid API) | Local (self-hosted) |
| --- | --- | --- |
| Runs on | The provider's servers | Your computer or your servers |
| You connect with | API key and SDK or HTTP | Local runtime, such as Ollama |
| Cost | Usually pay per use | No fee per call, but you pay for hardware, power and upkeep |
| Setup | Quick | Install the runtime and download a model |
| Privacy | Depends on the provider and plan | Data can stay inside your network |
| Examples | OpenAI GPT, Gemini, Claude APIs | Llama and other open-weight models |

- **Hosted flow:** User → UI → backend → prompt template → LLM API → response
- **Ollama flow:** User → UI → backend → prompt → Ollama → local LLM → response

## Prompt engineering

**Prompt engineering** means writing clear instructions so the model gives useful and consistent answers. A strong prompt has five parts.

| Part | Question it answers | Example |
| --- | --- | --- |
| Role | Who should the model act as? | You are a Python trainer. |
| Task | What should it do? | Explain list comprehension. |
| Context | What should it know? | The reader is a beginner. |
| Constraints | What are the limits? | Use simple English, under 100 words. |
| Output format | How should the answer look? | A definition, then one code example. |

## Prompting methods

| Method | Meaning | Use it when |
| --- | --- | --- |
| Prompt template | A reusable prompt with blanks, such as `{topic}` | The same prompt runs many times |
| Zero-shot | Ask with no examples | The task is simple and common |
| Few-shot | Give a few examples first | You need a fixed style or label set |
| Chain-of-thought | Ask the model to work through steps | The problem has several steps |

A few-shot prompt looks like this:

```text
Review: The delivery was fast.      Sentiment: Positive
Review: The box arrived broken.     Sentiment: Negative
Review: The colour is fine, I guess. Sentiment:
```

In production, ask for a short plan or results you can check, not the model's full private reasoning.

## Try the code

Run [`01_prompt_template.py`](../examples/01_prompt_template.py). It needs no API key.

---

[← Foundations](01-foundations.md) | [Home](../README.md) | [RAG and vector databases →](03-rag-and-vector-databases.md)
