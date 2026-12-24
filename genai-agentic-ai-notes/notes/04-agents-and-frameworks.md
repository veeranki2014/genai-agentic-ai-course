# 4. Agents and frameworks

## Choose the simplest design that works

```mermaid
flowchart TB
  S(["LLM with a good prompt"]) --> Q1{"Needs your documents?"}
  Q1 -- yes --> R["Add RAG"] --> Q2
  Q1 -- no --> Q2{"Needs to take actions?"}
  Q2 -- yes --> T["Add tools and an agent"] --> Q3
  Q2 -- no --> Q3{"Complex branches or saved state?"}
  Q3 -- yes --> G["Use LangGraph"] --> Q4
  Q3 -- no --> Q4{"Needs specialist roles?"}
  Q4 -- yes --> M["Use multiple agents"] --> Z(["Build, test, measure"])
  Q4 -- no --> Z
```

You can combine these. For example, an agent can use RAG as one of its tools.

## LangChain

**LangChain** is an open-source framework for building applications and agents with LLMs. It connects your code to models, prompts, documents and tools.

| Building block | What it does |
| --- | --- |
| Prompt template | Reuses instructions with changing values |
| Chat model | Gives one common way to call different LLM providers |
| Document loader and text splitter | Reads documents and cuts them into chunks |
| Retriever | Finds relevant chunks |
| Tool | Lets the model ask for an API call or function |
| Runnable or chain | Joins steps together |
| Agent | Chooses tools and repeats until the task is done |

**Update for current versions (Extra):** build new LangChain agents with `create_agent`, which runs on LangGraph. The older LangGraph helper `create_react_agent` is deprecated ([migration guide](https://docs.langchain.com/oss/python/migrate/langgraph-v1)).

## Tool calling, step by step

Example request: "Check my order and tell me the delivery date."

1. Your code registers a tool with a clear name, description and input fields.
2. The model reads the request and asks for the order-status tool.
3. Your code checks the input and the user's permission, then calls the API.
4. The result goes back to the model.
5. The model writes the final answer, or asks for another tool.

Set permissions, input checks, timeouts, limited retries and logs. Ask a person to approve high-impact actions, such as payments or deletions.

## LangGraph

**LangGraph** is a framework for building long-running agent workflows that keep state. You draw the work as a graph, so you decide exactly what can happen next ([overview](https://docs.langchain.com/oss/python/langgraph/overview)).

| Term | Simple meaning |
| --- | --- |
| State | Shared data that moves through the workflow |
| Node | One unit of work, such as an LLM call or a tool call |
| Edge | The path to the next node |
| Conditional edge | A path chosen by checking the state or a result |
| Checkpoint | Saved state, so work can pause and continue later |

```mermaid
flowchart LR
  S([START]) --> U["Understand"] --> R["Retrieve"] --> D{"Tool needed?"}
  D -- yes --> T["Run tool"] --> V["Validate"] --> G{"Good enough?"}
  D -- no --> F["Final response"]
  G -- yes --> F
  G -- "no, try again" --> R
  F --> E([END])
```

Set a maximum number of retries, so the loop always ends.

## LangChain or LangGraph

| Need | Better choice |
| --- | --- |
| Start quickly with a normal tool-using agent | LangChain |
| Control every branch, loop and saved state | LangGraph |
| Mix fixed steps and AI steps in one workflow | LangGraph |

## CrewAI and multi-agent systems

A **multi-agent system** splits a large job between agents with different roles. **CrewAI** is a framework for building such teams.

| Agent | Job in a course-content example |
| --- | --- |
| Researcher | Finds topics, skills and project ideas |
| Writer | Turns the research into clear lessons |
| Reviewer (optional) | Checks correctness, tone and format |

The main CrewAI words are:

- **Agent:** a worker with a role, a goal and tools
- **Task:** one assignment with an expected output
- **Crew:** the team of agents and their tasks
- **Process:** the working order, either sequential or hierarchical ([docs](https://docs.crewai.com/en/concepts/processes))
- **Flow (Extra):** a controlled workflow that can start crews and keep state

Each added agent brings more cost, delay and points of failure. Use several agents only when separate roles clearly improve the result.

## MCP: Model Context Protocol

**MCP** is an open standard for connecting AI applications to outside tools and data. You can reuse one server in many applications instead of writing a new connection each time.

```mermaid
flowchart LR
  subgraph HOST["Host: your AI application"]
    A["LLM or agent"] --> C1["MCP client 1"]
    A --> C2["MCP client 2"]
  end
  C1 <-- MCP --> S1["MCP server 1"]
  C2 <-- MCP --> S2["MCP server 2"]
  S1 <--> DB[("Database")]
  S2 <--> API["Business API"]
```

| Term | Simple meaning |
| --- | --- |
| Host | The AI application that the user works with |
| Client | The connector inside the host; it talks to one server |
| Server | The program that offers tools and data |
| Tool | An action the model can ask for |
| Resource | Read-only data given as context |
| Prompt (Extra) | A ready-made instruction template from the server |

The class PDF describes the client as the AI application itself. The [official specification](https://modelcontextprotocol.io/specification/2026-07-28/architecture) separates them: the application is the **host**, and the client is a connector inside it.

## Try the code

- [`03_langgraph_retry.py`](../examples/03_langgraph_retry.py): a branch with a retry limit, no API key needed
- [`04_langchain_agent.py`](../examples/04_langchain_agent.py): an agent with one tool, needs Ollama

---

[← RAG and vector databases](03-rag-and-vector-databases.md) | [Home](../README.md) | [Production →](05-production.md)
