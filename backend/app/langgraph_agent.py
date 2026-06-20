import os
from typing import Annotated, TypedDict

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, AnyMessage, HumanMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

load_dotenv()

try:
    from langchain_groq import ChatGroq
except Exception:  # pragma: no cover
    ChatGroq = None


class AgentState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


def _build_llm():
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
    if not api_key or ChatGroq is None:
        return None
    return ChatGroq(model=model)


def build_graph():
    llm = _build_llm()

    def chatbot_node(state: AgentState):
        if llm is None:
            latest = ""
            for msg in reversed(state.get("messages", [])):
                if isinstance(msg, HumanMessage):
                    latest = msg.content
                    break
            return {"messages": [AIMessage(content=f"Echo mode: {latest}")]}

        response = llm.invoke(state["messages"])
        return {"messages": [response]}

    builder = StateGraph(AgentState)
    builder.add_node("chatbot", chatbot_node)
    builder.add_edge(START, "chatbot")
    builder.add_edge("chatbot", END)
    return builder.compile()


_GRAPH = build_graph()
_SESSION_STORE: dict[str, list[AnyMessage]] = {}


def invoke_graph(session_id: str, user_message: str) -> str:
    history = _SESSION_STORE.get(session_id, [])
    input_messages = [*history, HumanMessage(content=user_message)]
    result = _GRAPH.invoke({"messages": input_messages})

    updated_history = result["messages"]
    _SESSION_STORE[session_id] = updated_history

    for msg in reversed(updated_history):
        if isinstance(msg, AIMessage):
            return str(msg.content)

    return "No response generated."
