from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_ollama import ChatOllama

from langgraph.graph import  START, MessagesState, StateGraph, END
from langgraph.prebuilt import ToolNode

from typing import Literal

from tool import search_notes, save_summary
from tool import MODEL_NAME

tools = [search_notes, save_summary]
llm = ChatOllama(model=MODEL_NAME, temperature=0, num_ctx=8192)
llm_with_tools = llm.bind_tools(tools)

SYSTEM_PROMPT = SystemMessage(
    content="""
        You are a study assistant that answers from the user's notes.

        Tools:
        - search_notes: look up a topic in the notes. Query with 2 to 5 keywords.
        - save_summary: write a Markdown file. Use it only if the user asks to save.

        Rules:
        1. For greetings and everyday facts, reply directly without tools.
        2. For study topics, call search_notes first.
        3. If the results do not mention the topic, call search_notes once more with different keywords.
        4. If the topic is still missing, reply: "Your notes don't cover this." Do not explain the topic.
        5. To save a cheat-sheet, call search_notes first, then call save_summary with what you found.
        6. Copy definitions, formulas and examples from the search results. Never make up examples.
        7. Write math in plain text, like O(log n) or a mod b. Never use LaTeX or backslashes.
    """
)

# Ollama returns an empty message when it can't parse a tool call, e.g. when the
# arguments contain LaTeX like \(O(\log n)\), which is not valid JSON.
RETRY_PROMPT = HumanMessage(
    content="Your last reply was empty because the tool call was not valid JSON. "
    "Do my last request again. Write math in plain text, with no LaTeX and no backslashes."
)

def is_empty(response) -> bool:
    return not response.tool_calls and not response.text.strip()


def should_continue(state: MessagesState) -> Literal["tools", "__end__"]: # string "__end__" is basically END that we import only
    """ Decide whether if we should continue the loop or stop based on whether the LLM has done anything or not """
    messages = state["messages"]
    lst_message = messages[-1]

    if lst_message.tool_calls:
        return "tools"
    # Otherwise we stop and reply to the user
    return END


def agent_node(state: MessagesState):
    messages = [SYSTEM_PROMPT] + state["messages"]
    response = llm_with_tools.invoke(messages)
    if is_empty(response):
        response = llm_with_tools.invoke(messages + [RETRY_PROMPT])
    if is_empty(response):
        response = AIMessage(content="Sorry, I couldn't complete that. Please try rephrasing your request.")
    return {"messages" : [response]}


builder = StateGraph(MessagesState)
builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", should_continue) # Goes to "tools" or END
builder.add_edge("tools", "agent")
graph = builder.compile()

