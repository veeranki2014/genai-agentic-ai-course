# Generative AI and Agentic AI notes

Simple-English notes with flowcharts, runnable Python examples and interview answers.

## Learning path

```mermaid
flowchart LR
  A["1. Foundations"] --> B["2. LLMs and prompting"] --> C["3. RAG"] --> D["4. Agents"] --> E["5. Production"] --> F["6. Interview"]
```

## Notes

| # | Topic | What you will learn |
| --- | --- | --- |
| 1 | [Foundations](notes/01-foundations.md) | Gen AI, Agentic AI, application architecture |
| 2 | [LLMs and prompting](notes/02-llms-and-prompting.md) | Tokens, hosted and local models, prompt methods |
| 3 | [RAG and vector databases](notes/03-rag-and-vector-databases.md) | Chunks, embeddings, search, better answers |
| 4 | [Agents and frameworks](notes/04-agents-and-frameworks.md) | LangChain, LangGraph, CrewAI, MCP |
| 5 | [Production](notes/05-production.md) | Deployment, checklist, guardrails |
| 6 | [Interview preparation](notes/06-interview-preparation.md) | 12 answers, project template, quick revision |

Parts marked **Extra** go beyond the class PDF.

## Run the examples

Use Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python examples/01_prompt_template.py
```

| File | Shows | Needs |
| --- | --- | --- |
| [01_prompt_template.py](examples/01_prompt_template.py) | Prompt template and few-shot prompt | Nothing extra |
| [02_mini_rag.py](examples/02_mini_rag.py) | The RAG steps in plain Python | Nothing extra |
| [03_langgraph_retry.py](examples/03_langgraph_retry.py) | State, nodes, a branch and a retry limit | Nothing extra |
| [04_langchain_agent.py](examples/04_langchain_agent.py) | An agent that calls a tool | Ollama and a model that supports tools |

Never commit API keys. The `.gitignore` file already excludes `.env`.

## Sources

- Ashok IT, "Generative AI & Agentic AI" student study notes, 16 pages
- [MCP specification: architecture](https://modelcontextprotocol.io/specification/2026-07-28/architecture)
- [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) and [LangGraph v1 migration guide](https://docs.langchain.com/oss/python/migrate/langgraph-v1)
- [CrewAI processes](https://docs.crewai.com/en/concepts/processes)
- [OWASP LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)
