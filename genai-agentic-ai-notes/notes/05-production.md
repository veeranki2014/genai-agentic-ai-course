# 5. Production

## Cloud deployment

A production Gen AI application needs normal software engineering, plus checks for AI cost, safety and answer quality.

```mermaid
flowchart TB
  subgraph SEC["Security: login, permissions, secrets, input and output checks"]
    U["UI"] --> B["Backend API"] --> O["Orchestrator"]
    O --> L["LLM"]
    O --> K[("Files and vector DB")]
    O --> D[("SQL or NoSQL")]
    O --> T["APIs and MCP servers"]
  end
  SEC -.-> MON["Monitoring: logs, traces, tokens, delay, errors, quality"]
```

## Production checklist

| Area | What to do |
| --- | --- |
| Secrets | Keep API keys in a secret manager; never put them in code or GitHub |
| Access | Check who the user is and what they may see or do |
| Input | Validate size, type and content |
| Output | Check the answer before showing it or using it in another system |
| Reliability | Add timeouts, limited retries and a fallback message |
| Cost | Track tokens for each request and set limits |
| Quality | Keep a fixed set of test questions and run it after every change |
| Tools | Give each tool only the access it needs |
| Monitoring | Record logs, traces, delay, errors and retrieval quality |

## Guardrails (Extra)

**Guardrails** are checks around the model that block or correct unsafe input, output or actions.

**Prompt injection** is text that tries to change what the model was told to do. It can come from the user or be hidden inside a document or web page. OWASP lists it as risk number one for LLM applications ([LLM01:2026](https://genai.owasp.org/llm2026/llm012026-prompt-injection/)).

A prompt that says "ignore bad instructions" is not enough. Enforce permissions in your code, and treat retrieved text as data, not as commands.

---

[← Agents and frameworks](04-agents-and-frameworks.md) | [Home](../README.md) | [Interview preparation →](06-interview-preparation.md)
