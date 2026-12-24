"""Prompt template and few-shot prompt. No API key needed."""
from langchain_core.prompts import ChatPromptTemplate

template = ChatPromptTemplate.from_messages([
    ("system", "You are a {role}. Use simple English."),
    ("human", "Explain {topic} to a beginner in under {limit} words."),
])

few_shot = ChatPromptTemplate.from_messages([
    ("system", "Label each review as Positive, Negative or Neutral."),
    ("human", "The delivery was fast."), ("ai", "Positive"),
    ("human", "The box arrived broken."), ("ai", "Negative"),
    ("human", "{review}"),
])

if __name__ == "__main__":
    print(template.invoke(
        {"role": "Python trainer", "topic": "RAG", "limit": 80}).to_string())
    print("---")
    print(few_shot.invoke({"review": "The colour is fine, I guess."}).to_string())
