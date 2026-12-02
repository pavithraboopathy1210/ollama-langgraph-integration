from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
from typing import TypedDict


# Initialize the local LLM
llm = ChatOllama(model="llama2:latest",
                 think=False
                 )
llm = ChatOllama(
    model="llama2:latest",
    think=False,
    num_predict=50,
    temperature=0
)


# Define the state
class State(TypedDict):
    messages: list
    response: str


# Define the node
def generate(state: State) -> dict:
    messages = state["messages"]

    response = llm.invoke(messages)

    return {"response": response.content}


# Build the graph
graph = StateGraph(State)

# Add node
graph.add_node("generate", generate)

# Define execution flow
graph.set_entry_point("generate")
graph.add_edge("generate", END)

# Compile the graph
app = graph.compile()


# Initial state
initial_state = {
    "messages": [("user", "Why is AI the future?")],
    "response": ""
}


# Execute the graph
result = app.invoke(initial_state)

# Print the response
print(result["response"])