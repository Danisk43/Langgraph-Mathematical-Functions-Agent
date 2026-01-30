# ============================================================
# Project: LangGraph + Gemini AI Agent
# Description: An intelligent agent using LangGraph and Gemini API
#              to handle both general and mathematical queries.
# ============================================================

# ======================
# 1. Import dependencies
# ======================
import os
from dotenv import load_dotenv
import google.generativeai as genai
from typing import TypedDict
from langgraph.graph import StateGraph, END

# ======================
# 2. Load environment variables
# ======================
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ======================================
# 3. Define the State Schema
# ======================================
class AgentState(TypedDict):
    query: str
    response: str | None

# ======================================
# 4. Define Custom Mathematical Functions
# ======================================
def plus(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero"

# ======================================
# 5. Define LLM Function (Gemini)
# ======================================
def ask_gemini(prompt: str) -> str:
    """Query the Gemini LLM for general questions."""
    try:
        model = genai.GenerativeModel("gemini-2.5-flash-lite")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error from Gemini API: {str(e)}"

# ======================================
# 6. Define Node Functions
# ======================================
def router_node(state: AgentState) -> AgentState:
    """Router decides whether query is math or general."""
    query = state["query"].lower()
    math_keywords = ["plus", "add", "minus", "subtract", "times", "multiply", "divide", "divided", "by"]
    if any(word in query for word in math_keywords):
        state["next"] = "Math_Agent"
    else:
        state["next"] = "LLM_Agent"
    return state


def math_agent(state: AgentState) -> AgentState:
    """Handles mathematical queries."""
    query = state["query"].lower()
    words = query.split()
    numbers = [float(w) for w in words if w.replace('.', '', 1).isdigit()]

    if len(numbers) < 2:
        state["response"] = "Please provide two numbers."
        return state

    if "plus" in query or "add" in query:
        result = plus(numbers[0], numbers[1])
    elif "minus" in query or "subtract" in query:
        result = subtract(numbers[0], numbers[1])
    elif "times" in query or "multiply" in query:
        result = multiply(numbers[0], numbers[1])
    elif "divide" in query or "divided" in query or "by" in query:
        result = divide(numbers[0], numbers[1])
    else:
        result = "Unknown mathematical operation."

    state["response"] = f"The result is: {result}"
    return state


def llm_agent(state: AgentState) -> AgentState:
    """Handles general conversational queries using Gemini."""
    response = ask_gemini(state["query"])
    state["response"] = response
    return state

# ======================================
# 7. Build the LangGraph
# ======================================
graph = StateGraph(AgentState)

# Add nodes
graph.add_node("Router", router_node)
graph.add_node("Math_Agent", math_agent)
graph.add_node("LLM_Agent", llm_agent)

# Set entry point
graph.set_entry_point("Router")

# Define routing edges
graph.add_conditional_edges(
    "Router",
    lambda state: state["next"],
    {
        "Math_Agent": "Math_Agent",
        "LLM_Agent": "LLM_Agent",
    },
)

# Define terminal edges
graph.add_edge("Math_Agent", END)
graph.add_edge("LLM_Agent", END)

# Compile graph
agent_app = graph.compile()

# ======================================
# 8. Run the Agent
# ======================================
if __name__ == "__main__":
    print("🤖 LangGraph + Gemini Agent Ready!")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit"]:
            print("👋 Goodbye!")
            break

        inputs = {"query": user_input}
        result = agent_app.invoke(inputs)
        print("Agent:", result["response"])
