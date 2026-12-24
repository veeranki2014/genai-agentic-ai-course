# 6. Interview preparation

The class PDF lists these questions without answers. The answers below are short enough to say aloud.

| Question | Short answer |
| --- | --- |
| What is Gen AI, and how is it different from traditional ML? | Gen AI creates new content. Traditional ML usually predicts a label or number. |
| What is an LLM, and what are tokens? | An LLM is a neural network trained on large text data to predict the next token. A token is a small piece of text. |
| Zero-shot or few-shot prompting? | Zero-shot gives no examples. Few-shot gives a few, so the model copies the pattern. |
| What is RAG, and why use it? | RAG finds relevant text and gives it to the LLM. It helps with private or changing information and can reduce hallucinations. |
| Explain chunking, embeddings, vector databases and similarity search. | Split documents into chunks, turn each into a vector, store the vectors, then find those closest to the question. |
| How do you reduce hallucinations in RAG? | Improve retrieval, answer only from the sources, allow "I don't know", show citations and test regularly. |
| LangChain or LangGraph? | LangChain gives a fast start with a standard agent. LangGraph gives full control over state, branches and loops. |
| What makes an application agentic? | The model chooses steps and tools to reach a goal, checks results and repeats until done. |
| How do tools and APIs fit in? | The model asks for a tool with inputs. The application checks and runs it, then returns the result. |
| When is a multi-agent system useful? | When a job has clearly different roles, such as research, writing and review. Otherwise use one agent. |
| What are an MCP client and server? | The server offers tools and data. The client is the connector inside the host application that talks to it. |
| How do you secure and monitor a Gen AI application? | Use secret storage, permissions, input and output checks, and approval for risky actions. Track logs, tokens, delay, errors and quality. |

## Explain your project

Use this order: **problem → architecture → technology choice → implementation → challenges → trade-offs → result**.

| Area | Be ready to say |
| --- | --- |
| Problem | Who had the problem, and what was it? |
| Architecture | How do the UI, backend, orchestrator, LLM, RAG and tools connect? |
| Data | Which documents, databases or APIs did you use? |
| Model | Why did you choose this model or runtime? |
| Prompt | How did you design the instructions and output format? |
| Retrieval | How did you chunk, embed and search? |
| Evaluation | How did you measure answer quality? |
| Security | How did you protect keys, access and private data? |
| Deployment | Where and how does it run? |

## One-minute revision

| Concept | Remember |
| --- | --- |
| Gen AI | Creates new content |
| LLM | Predicts and generates tokens |
| Prompt | Role + task + context + constraints + format |
| RAG | Search first, then answer |
| Embedding | Meaning stored as numbers |
| Vector DB | Stores and searches embeddings |
| Agent | Goal + decisions + tools + state |
| LangChain | Fast start for LLM applications and agents |
| LangGraph | Workflow graph with state and full control |
| CrewAI | A team of agents with roles |
| MCP | A standard connection to tools and data |
| Ollama | Runs open-weight models locally |

---

[← Production](05-production.md) | [Home](../README.md)
