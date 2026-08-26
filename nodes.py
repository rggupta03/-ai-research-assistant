from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from tools import web_search

load_dotenv()


llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    temperature=0
)


def research_node(state):
    """Research the user's question using the web search tool."""

    question = state["question"]

    research = web_search(question)

    return {
        "research": research
    }


def summarize_node(state):
    """Summarize the retrieved research."""

    question = state["question"]
    research = state["research"]

    prompt = f"""
You are an AI Research Assistant.

User's question:
{question}

Research gathered from the web:
{research}

Create a clear and concise answer based only on the research.

Requirements:
- Give the main answer first.
- Include important facts.
- Organize the response clearly.
- Do not invent information.
- If the research is insufficient, say so.
"""

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }