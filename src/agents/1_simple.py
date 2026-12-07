from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class MyState(TypedDict, total=False):
    customer_name: str | None
    my_age: int | None


state: MyState = MyState(customer_name="John Doe", my_age=30)

print(state.get("customer_name"))


def node_1(state: MyState) -> MyState:
    if state.get("customer_name") is None:
        print(f"Customer name is {state.get('customer_name')}")
        return {"customer_name": "Jose", **state}
    else:
        print("Customer name is not set")
        return {"my_age": 15, **state}


builder = StateGraph(MyState)
builder.add_node("node_1", node_1)

builder.add_edge(START, "node_1")
builder.add_edge("node_1", END)

agent = builder.compile()
