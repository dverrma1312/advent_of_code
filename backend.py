from typing import Annotated, TypedDict
from dotenv import load_dotenv
from langchain import BaseMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

load_dotenv()

model = ChatOpenAI(model="gpt-4", temperature=0)


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]


def chat_bot(state: State):
    user_input = input("Enter your input: ")
    state["messages"].append(user_input)
    messages = state["messages"]
    result = model.invoke(messages)
    return {"messages": [result]}


graph = StateGraph(State)

graph.add_node("chat_node", chat_bot)
graph.add_edge(START, "chat_node")
graph.add_edge("chat_node", END)

checkpointer = InMemorySaver()

chatbot = graph.compile(checkpointer=checkpointer)
