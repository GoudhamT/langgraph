
from langgraph.graph import StateGraph, MessagesState, START, END

def mock_llm(state: MessagesState):
    return {"messages": [{"role": "ai", "content": "hello world"}]}

mygraph = StateGraph(MessagesState)
mygraph.add_node(mock_llm)
mygraph.add_edge(START,'mock_llm')
mygraph.add_edge('mock_llm',END)
mygraph = mygraph.compile()

mygraph.invoke({"messages": [{"role": "human", "content": "hello"}]})

