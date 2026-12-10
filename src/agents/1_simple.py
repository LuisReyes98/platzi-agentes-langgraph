from langchain_core.messages import AIMessage
from langgraph.graph import END, START, MessagesState, StateGraph


class MyState(MessagesState):
    customer_name: str | None
    my_age: int | None


state: MyState = MyState(customer_name="John Doe", my_age=30, messages=[])

print(state.get("customer_name"))


def node_1(state: MyState):
    # Leer el historial de mensajes
    history = state.get("messages")
    if state.get("customer_name") is None:
        print(f"Customer name is {state.get('customer_name')}")
        return {"customer_name": "Jose"}
    else:
        ai_message = AIMessage(content="Hello, I am an AI message.", role="assistant")
        # Agregar mensaje al historial
        state["messages"].append(ai_message)
        print("Customer name is not set")
        return {
            "messages": [ai_message],
        }


builder = StateGraph(MyState)
builder.add_node("node_1", node_1)

builder.add_edge(START, "node_1")
builder.add_edge("node_1", END)

agent = builder.compile()
