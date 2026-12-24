# 1. Foundations

## Where Gen AI fits

**Generative AI** is a type of AI that creates new content, such as text, code, images, audio or video. It does this using patterns it learned from training data.

```mermaid
flowchart TB
  subgraph AI["Artificial intelligence"]
    subgraph ML["Machine learning"]
      subgraph DL["Deep learning"]
        subgraph GEN["Generative AI"]
          LLM["LLMs: work mainly with language"]
        end
      end
    end
  end
```

Each box is a smaller, more specialised part of the box around it.

## Traditional AI and Gen AI

Traditional (predictive) AI gives you a label or a number. Gen AI gives you new content.

| Point | Traditional AI | Generative AI |
| --- | --- | --- |
| Main job | Predict a label, score or value | Create new content |
| Example | Student data → ML model → Pass or Fail | Prompt → LLM → explanation, code or summary |
| Good result means | The prediction is accurate | The answer is useful, clear and correct |
| Everyday use | Loan approval, spam filter | Chatbot, code helper, document summary |

## What Agentic AI adds

**Agentic AI** is a system where an AI model works towards a goal. It chooses the next step, uses tools, checks the result, and continues until the work is done.

Think of Gen AI as a writer: you ask, it writes. Think of an agent as an assistant: you give a goal, and it does the steps.

```mermaid
flowchart LR
  G([User goal]) --> D["Decide: LLM picks next step"]
  D --> Q{"Need a tool?"}
  Q -- no --> F([Final answer])
  Q -- yes --> A["Act: app runs the tool"]
  A --> O["Observe: read the result"]
  O -- "repeat, up to a step limit" --> D
```

The model only *asks* for a tool. Your application runs it, so your code stays in control.

| Part of an agent | Simple meaning |
| --- | --- |
| Goal | The result you want |
| Decision-making | Choosing the next step |
| Tools | APIs, databases, search or code the agent can use |
| State | What the agent remembers between steps |
| Execution | Act → observe → decide → continue or stop |

| Gen AI | Agentic AI |
| --- | --- |
| Prompt → model → response | Goal → decide → act → observe → repeat → result |
| Creates content | Completes a task |
| Often one main step | Often many steps in a loop |

## Gen AI application architecture

A real application is more than an LLM. The backend prepares the prompt, calls the model, and connects it to data and tools.

```mermaid
flowchart TB
  U["User and UI"] -- request --> B["AI application (backend)"]
  B -- response --> U
  B -- prompt --> L["LLM"]
  L -- tokens --> B
  B <--> O["Orchestration: LangChain or LangGraph"]
  O --> P["Prompt templates"]
  O --> V[("Vector DB (RAG)")]
  O --> DB[("Database")]
  O --> API["APIs"]
  O --> MCP["MCP tools"]
  DOC["Documents"] --> V
```

1. The user sends a request from the screen (UI).
2. The backend checks the request and builds a prompt.
3. The orchestration layer adds what is needed, such as document text or an API result.
4. The LLM creates the answer, token by token.
5. The backend checks the answer and sends it to the user.

---

[Home](../README.md) | [LLMs and prompting →](02-llms-and-prompting.md)
